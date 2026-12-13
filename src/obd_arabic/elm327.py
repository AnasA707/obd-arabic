"""Pure parsing of raw ELM327 text responses (no hardware access).

Many students and workshops own a cheap ELM327 Bluetooth/Wi-Fi adapter and a
phone app, but the raw hex the adapter prints (``43 03 00 01 71``,
``41 0C 1A F8``) is meaningless without decoding. This module turns pasted
ELM327 output into structured data:

- Mode 03 / 07 / 0A stored, pending and permanent DTCs, decoded from the
  two-byte SAE J2012 encoding into codes such as ``P0300``.
- Common Mode 01 live-data PIDs decoded with the SAE J1979 formulas
  (RPM, speed, temperatures, MAF, throttle, fuel trims, O2 voltage,
  control-module voltage, ...), including PID 01 monitor/readiness status.
- Mode 02 freeze-frame snapshots (``42 xx``), including the associated
  DTC from PID 02, and Mode 09 vehicle information: VIN (``49 02``),
  calibration IDs (``49 04``) and calibration verification numbers
  (``49 06``). VINs are personal vehicle identifiers: display code masks
  them by default and they should never be shared publicly in full.
- Mode 06 on-board monitor test results (``46`` replies): CAN records of
  MID/TID/UASID plus test value and min/max limits, supported-MID
  bitmasks, and the older pre-CAN TID/CID single-limit layout. Monitor
  ranges and common test IDs are standardised, but many test IDs and
  limits are manufacturer-defined; unknown scaling is reported as raw
  counts rather than guessed.
- The adapter's own chatter (``SEARCHING...``, ``NO DATA``, ``?``,
  ``UNABLE TO CONNECT``, banners, prompts, command echoes) reported as
  messages instead of crashing the parser.
- CAN formatting variants: headers on (``7E8 06 43 ...``), ISO-TP
  multi-frame lines (``10 0A ...`` / ``21 ...``), ELM327 indexed
  multi-line output (``0: ...`` / ``1: ...``) and spaceless hex.

This is deliberately *parsing only*: it never opens a serial port, never
claims to talk to a vehicle, and never clears codes. Paste text in, get
Arabic-labelled values out.
"""

from __future__ import annotations

import re
from typing import Any, Callable

# ---------------------------------------------------------------------------
# DTC decoding (SAE J2012 two-byte encoding)
# ---------------------------------------------------------------------------

_DTC_LETTERS = "PCBU"  # top two bits of the first byte: 00=P, 01=C, 10=B, 11=U


def decode_dtc_pair(first: int, second: int) -> str | None:
    """Decode one two-byte DTC, e.g. ``(0x03, 0x00)`` -> ``"P0300"``.

    ``00 00`` is padding used by adapters to fill a frame and returns
    ``None``. The first digit comes from bits 5-4 of the first byte, the
    remaining three digits are hex nibbles.
    """
    if first == 0 and second == 0:
        return None
    letter = _DTC_LETTERS[first >> 6]
    return f"{letter}{(first >> 4) & 0x3}{first & 0xF:X}{second >> 4:X}{second & 0xF:X}"


def decode_dtc_bytes(data: bytes | list[int]) -> list[str]:
    """Decode a run of DTC byte pairs, skipping ``00 00`` padding."""
    codes: list[str] = []
    for index in range(0, len(data) - 1, 2):
        code = decode_dtc_pair(data[index], data[index + 1])
        if code and code not in codes:
            codes.append(code)
    return codes


# ---------------------------------------------------------------------------
# Mode 01 PID decoding (SAE J1979 formulas)
# ---------------------------------------------------------------------------


def _pct(byte: int) -> float:
    return round(byte * 100 / 255, 1)


def _trim(byte: int) -> float:
    return round((byte - 128) * 100 / 128, 1)


def _temp(byte: int) -> int:
    return byte - 40


def _word(data: list[int]) -> int:
    return data[0] * 256 + data[1]


# pid -> (name_ar, name_en, unit, bytes_needed, decoder)
_PID_TABLE: dict[int, tuple[str, str, str, int, Callable[[list[int]], Any]]] = {
    0x04: ("حمل المحرك المحسوب", "Calculated engine load", "%", 1, lambda d: _pct(d[0])),
    0x05: ("حرارة سائل تبريد المحرك", "Engine coolant temperature", "°C", 1, lambda d: _temp(d[0])),
    0x06: ("تصحيح الوقود قصير المدى — ضفة 1 (STFT B1)", "Short-term fuel trim bank 1", "%", 1, lambda d: _trim(d[0])),
    0x07: ("تصحيح الوقود طويل المدى — ضفة 1 (LTFT B1)", "Long-term fuel trim bank 1", "%", 1, lambda d: _trim(d[0])),
    0x08: ("تصحيح الوقود قصير المدى — ضفة 2 (STFT B2)", "Short-term fuel trim bank 2", "%", 1, lambda d: _trim(d[0])),
    0x09: ("تصحيح الوقود طويل المدى — ضفة 2 (LTFT B2)", "Long-term fuel trim bank 2", "%", 1, lambda d: _trim(d[0])),
    0x0A: ("ضغط الوقود (قياس نسبي)", "Fuel pressure (gauge)", "kPa", 1, lambda d: d[0] * 3),
    0x0B: ("ضغط مجمع السحب المطلق (MAP)", "Intake manifold absolute pressure", "kPa", 1, lambda d: d[0]),
    0x0C: ("سرعة دوران المحرك", "Engine RPM", "rpm", 2, lambda d: _word(d) / 4),
    0x0D: ("سرعة المركبة", "Vehicle speed", "km/h", 1, lambda d: d[0]),
    0x0E: ("تقدم توقيت الإشعال", "Ignition timing advance", "°", 1, lambda d: d[0] / 2 - 64),
    0x0F: ("حرارة هواء السحب", "Intake air temperature", "°C", 1, lambda d: _temp(d[0])),
    0x10: ("تدفق كتلة الهواء (MAF)", "Mass air flow rate", "g/s", 2, lambda d: round(_word(d) / 100, 2)),
    0x11: ("وضع الخانق (الثروتل)", "Throttle position", "%", 1, lambda d: _pct(d[0])),
    0x1F: ("مدة تشغيل المحرك منذ الإقلاع", "Run time since engine start", "s", 2, lambda d: _word(d)),
    0x21: ("المسافة المقطوعة ولمبة فحص المحرك مضاءة", "Distance travelled with MIL on", "km", 2, lambda d: _word(d)),
    0x2F: ("مستوى الوقود في الخزان", "Fuel tank level", "%", 1, lambda d: _pct(d[0])),
    0x33: ("الضغط الجوي المطلق", "Absolute barometric pressure", "kPa", 1, lambda d: d[0]),
    0x42: ("جهد وحدة التحكم", "Control module voltage", "V", 2, lambda d: round(_word(d) / 1000, 3)),
    0x43: ("حمل المحرك المطلق", "Absolute load value", "%", 2, lambda d: round(_word(d) * 100 / 255, 1)),
    0x45: ("وضع الخانق النسبي", "Relative throttle position", "%", 1, lambda d: _pct(d[0])),
    0x46: ("حرارة الهواء المحيط", "Ambient air temperature", "°C", 1, lambda d: _temp(d[0])),
    0x5C: ("حرارة زيت المحرك", "Engine oil temperature", "°C", 1, lambda d: _temp(d[0])),
}

_O2_BANKS = {0x14: (1, 1), 0x15: (1, 2), 0x16: (2, 1), 0x17: (2, 2),
             0x18: (3, 1), 0x19: (3, 2), 0x1A: (4, 1), 0x1B: (4, 2)}


def decode_pid(pid: int, data: list[int]) -> dict[str, Any] | None:
    """Decode one Mode 01 PID payload, or ``None`` if unknown/too short."""
    if pid in _O2_BANKS:
        if not data:
            return None
        bank, sensor = _O2_BANKS[pid]
        result: dict[str, Any] = {
            "pid": f"{pid:02X}",
            "name_ar": f"جهد حساس الأكسجين — ضفة {bank} حساس {sensor} (B{bank}S{sensor})",
            "name_en": f"Oxygen sensor voltage bank {bank} sensor {sensor}",
            "value": round(data[0] / 200, 3),
            "unit": "V",
            "raw": " ".join(f"{b:02X}" for b in data),
        }
        # Second byte is the associated short-term trim; 0xFF means unused.
        if len(data) > 1 and data[1] != 0xFF:
            result["fuel_trim_percent"] = _trim(data[1])
        return result
    entry = _PID_TABLE.get(pid)
    if entry is None or len(data) < entry[3]:
        return None
    name_ar, name_en, unit, needed, decoder = entry
    value = decoder(data[:needed])
    if isinstance(value, float) and value.is_integer():
        value = int(value)
    return {
        "pid": f"{pid:02X}",
        "name_ar": name_ar,
        "name_en": name_en,
        "value": value,
        "unit": unit,
        "raw": " ".join(f"{b:02X}" for b in data[:needed]),
    }



# ---------------------------------------------------------------------------
# Monitor / readiness status (Mode 01 PID 01, SAE J1979)
# ---------------------------------------------------------------------------

_CONTINUOUS_MONITORS = [
    ("مراقبة اختلال الاحتراق", "Misfire monitor"),
    ("مراقبة نظام الوقود", "Fuel system monitor"),
    ("مراقبة المكونات الشاملة", "Comprehensive component monitor"),
]
_NONCONTINUOUS_MONITORS = [
    ("مراقبة المحول الحفاز", "Catalyst monitor"),
    ("مراقبة المحول الحفاز المسخن", "Heated catalyst monitor"),
    ("مراقبة نظام أبخرة الوقود (EVAP)", "Evaporative system monitor"),
    ("مراقبة نظام الهواء الثانوي", "Secondary air system monitor"),
    ("مراقبة مبرد مكيف الهواء", "A/C refrigerant monitor"),
    ("مراقبة حساسات الأكسجين", "Oxygen sensor monitor"),
    ("مراقبة سخانات حساسات الأكسجين", "Oxygen sensor heater monitor"),
    ("مراقبة نظام إعادة تدوير غاز العادم و/أو توقيت الصمامات (EGR/VVT)", "EGR/VVT system monitor"),
]


def _monitor_entry(name_ar: str, name_en: str, supported: bool, incomplete: bool) -> dict[str, Any]:
    complete = (not incomplete) if supported else None
    if not supported:
        status_ar = "غير مدعومة في هذه المركبة"
    elif complete:
        status_ar = "مكتملة"
    else:
        status_ar = "غير مكتملة بعد"
    return {
        "name_ar": name_ar,
        "name_en": name_en,
        "supported": supported,
        "complete": complete,
        "status_ar": status_ar,
    }


def decode_readiness(data: list[int]) -> dict[str, Any] | None:
    """Decode Mode 01 PID 01 monitor status (4 bytes A B C D).

    A: bit 7 = MIL on, bits 0-6 = stored DTC count. B: continuous-monitor
    support (bits 0-2), ignition type (bit 3: 0 spark, 1 compression) and
    continuous-monitor incompleteness (bits 4-6). C/D: support and
    incompleteness for the eight non-continuous monitors, in SAE order.
    Returns ``None`` when fewer than four bytes are supplied.
    """
    if len(data) < 4:
        return None
    a, b, c, d = data[:4]
    monitors = [
        _monitor_entry(ar, en, bool(b & (1 << i)), bool(b & (1 << (i + 4))))
        for i, (ar, en) in enumerate(_CONTINUOUS_MONITORS)
    ]
    monitors.extend(
        _monitor_entry(ar, en, bool(c & (1 << i)), bool(d & (1 << i)))
        for i, (ar, en) in enumerate(_NONCONTINUOUS_MONITORS)
    )
    supported = [m for m in monitors if m["supported"]]
    return {
        "mil_on": bool(a & 0x80),
        "mil_ar": "لمبة فحص المحرك مضاءة" if a & 0x80 else "لمبة فحص المحرك مطفأة",
        "dtc_count": a & 0x7F,
        "ignition_type": "compression" if b & 0x08 else "spark",
        "ignition_type_ar": "اشتعال بالضغط (ديزل)" if b & 0x08 else "اشتعال بالشرارة (بنزين)",
        "monitors": monitors,
        "supported_count": len(supported),
        "complete_count": sum(1 for m in supported if m["complete"]),
        "incomplete_count": sum(1 for m in supported if not m["complete"]),
        "raw": " ".join(f"{byte:02X}" for byte in data[:4]),
    }


def mask_vin(vin: str | None) -> str | None:
    """Mask a VIN for display, keeping only the first 3 and last 4 chars."""
    if not vin:
        return None
    if len(vin) <= 7:
        return "*" * len(vin)
    return vin[:3] + "*" * (len(vin) - 7) + vin[-4:]


# ---------------------------------------------------------------------------
# Mode 06 on-board monitor test results (SAE J1979 / ISO 15031-5)
# ---------------------------------------------------------------------------
#
# CAN layout, one 9-byte record per test after the 0x46 response byte:
#   MID TID UASID value(2) min(2) max(2)
# Several records may follow in one reply. The unit-and-scaling ID (UASID)
# says how to turn the 16-bit raw numbers into a physical value; IDs from
# 0x81 up are signed (two's complement). Monitor ID ranges and the oxygen
# sensor / misfire test IDs are standardised; test IDs from 0x80 up are
# manufacturer-defined, and limits always come from the maker's
# calibration, so values must never be compared between different vehicles.
#
# Pre-CAN layout (older protocols), one 6-byte record per test:
#   TID CID value(2) limit(2)
# CID bit 7 selects whether the single limit is a maximum (0) or a
# minimum (1). There is no standard scaling; numbers stay raw counts.

# UASID -> (per-bit factor, offset, unit). Only well-documented IDs are
# scaled; anything else is reported raw so we never invent a unit.
_UAS_TABLE: dict[int, tuple[float, float, str]] = {
    0x01: (1, 0, "counts"),
    0x05: (0.0000305, 0, ""),
    0x06: (0.000305, 0, ""),
    0x0A: (0.122, 0, "mV"),
    0x0B: (0.001, 0, "V"),
    0x10: (1, 0, "ms"),
    0x11: (100, 0, "ms"),
    0x16: (0.1, -40, "°C"),
    0x1E: (1 / 32768, 0, "λ"),
    0x20: (0.0039062, 0, "ratio"),
    0x24: (1, 0, "counts"),
    0x84: (0.001, 0, ""),
    0x9C: (0.01, 0, "°"),
    0xFD: (0.001, 0, "kPa"),
    0xFE: (0.25, 0, "Pa"),
}


def _mid_name(mid: int) -> tuple[str, str] | None:
    """Standardised monitor names by MID range; None when maker-defined."""
    if 0x01 <= mid <= 0x10:
        index = mid - 1
        bank, sensor = index // 4 + 1, index % 4 + 1
        return (
            f"مراقبة حساس الأكسجين — ضفة {bank} حساس {sensor} (B{bank}S{sensor})",
            f"Oxygen sensor monitor bank {bank} sensor {sensor}",
        )
    if 0x21 <= mid <= 0x24:
        bank = mid - 0x20
        return (f"مراقبة المحول الحفاز — ضفة {bank}", f"Catalyst monitor bank {bank}")
    if 0x31 <= mid <= 0x34:
        bank = mid - 0x30
        return (f"مراقبة إعادة تدوير غاز العادم (EGR) — ضفة {bank}", f"EGR monitor bank {bank}")
    if 0x35 <= mid <= 0x38:
        bank = mid - 0x34
        return (f"مراقبة توقيت الصمامات المتغير (VVT) — ضفة {bank}", f"VVT monitor bank {bank}")
    if 0x39 <= mid <= 0x3C:
        sizes = ["0.150", "0.090", "0.040", "0.020"]
        size = sizes[mid - 0x39]
        return (
            f"مراقبة تسرب أبخرة الوقود (EVAP) — تسرب {size} بوصة",
            f"EVAP leak monitor {size} inch",
        )
    if mid == 0x3D:
        return ("مراقبة تطهير أبخرة الوقود (EVAP purge)", "EVAP purge monitor")
    if 0x41 <= mid <= 0x50:
        index = mid - 0x41
        bank, sensor = index // 4 + 1, index % 4 + 1
        return (
            f"مراقبة سخان حساس الأكسجين — ضفة {bank} حساس {sensor} (B{bank}S{sensor})",
            f"Oxygen sensor heater monitor bank {bank} sensor {sensor}",
        )
    if mid == 0xA1:
        return ("مراقبة اختلال الاحتراق العامة", "Misfire monitor general")
    if 0xA2 <= mid <= 0xAD:
        cylinder = mid - 0xA1
        return (
            f"بيانات اختلال الاحتراق — أسطوانة {cylinder}",
            f"Misfire data cylinder {cylinder}",
        )
    return None


_O2_TEST_NAMES = {
    0x01: ("جهد عتبة الانتقال من غني إلى فقير", "Rich-to-lean sensor threshold voltage"),
    0x02: ("جهد عتبة الانتقال من فقير إلى غني", "Lean-to-rich sensor threshold voltage"),
    0x03: ("جهد الحساس المنخفض لحساب زمن التبديل", "Low sensor voltage for switch time"),
    0x04: ("جهد الحساس المرتفع لحساب زمن التبديل", "High sensor voltage for switch time"),
    0x05: ("زمن التبديل من غني إلى فقير", "Rich-to-lean switch time"),
    0x06: ("زمن التبديل من فقير إلى غني", "Lean-to-rich switch time"),
    0x07: ("أدنى جهد للحساس أثناء الاختبار", "Minimum sensor voltage for test"),
    0x08: ("أعلى جهد للحساس أثناء الاختبار", "Maximum sensor voltage for test"),
    0x09: ("الزمن بين انتقالات الجهد", "Time between voltage transitions"),
    0x0A: ("مدة دورة تبديل الحساس", "Sensor switching period"),
}

_MISFIRE_TEST_NAMES = {
    0x0B: ("متوسط اختلال الاحتراق عبر دورات القيادة الأخيرة (EWMA)", "Misfire counts EWMA, last 10 drive cycles"),
    0x0C: ("عداد اختلال الاحتراق في دورة القيادة الحالية/الأخيرة", "Misfire counts, current/last drive cycle"),
}


def _tid_name(mid: int, tid: int) -> tuple[str, str] | None:
    if tid >= 0x80:
        return None  # manufacturer-defined test
    if 0x01 <= mid <= 0x10:
        return _O2_TEST_NAMES.get(tid)
    if 0xA1 <= mid <= 0xAD:
        return _MISFIRE_TEST_NAMES.get(tid)
    return None


def _signed16(raw: int) -> int:
    return raw - 0x10000 if raw >= 0x8000 else raw


def _scale_mode06(raw: int, uasid: int) -> tuple[float | int | None, str]:
    entry = _UAS_TABLE.get(uasid)
    if entry is None:
        return None, ""
    factor, offset, unit = entry
    value = (_signed16(raw) if uasid >= 0x81 else raw) * factor + offset
    if isinstance(value, float):
        value = round(value, 6)
        if value.is_integer():
            value = int(value)
    return value, unit


def _mode06_verdict(
    value_raw: int, min_raw: int, max_raw: int, uasid: int
) -> tuple[bool | None, str, float | None]:
    """Pass/fail, Arabic status and margin-left percent for one CAN test.

    A value with both limits zero has not run since codes were cleared or
    the battery was disconnected; calling it a pass would hide an
    incomplete monitor, so it reports ``passed=None`` (not run). Limits at
    the very end of the scale mean "no real limit" on that side and are
    only used for the margin calculation, never to change the verdict.
    """
    if value_raw == 0 and min_raw == 0 and max_raw == 0:
        return None, "لم يكتمل الاختبار بعد (القيمة والحدان صفر)", None
    signed = uasid >= 0x81
    conv = _signed16 if signed else (lambda raw: raw)
    value, low, high = conv(value_raw), conv(min_raw), conv(max_raw)
    passed = low <= value <= high
    if not passed:
        return False, "راسب: القيمة خارج الحدود", None
    scale_low = -0x8000 if signed else 0
    scale_high = 0x7FFF if signed else 0xFFFF
    has_low = low > scale_low
    has_high = high < scale_high
    margin: float | None = None
    if has_low and has_high and high > low:
        margin = min(value - low, high - value) / ((high - low) / 2) * 100
    elif has_high and high != 0:
        margin = (high - value) / abs(high) * 100
    elif has_low and low != 0:
        margin = (value - low) / abs(low) * 100
    if margin is not None:
        margin = round(margin, 1)
    status = "ناجح لكنه قريب من الحد" if margin is not None and margin < 20 else "ناجح"
    return True, status, margin


def decode_mode06(data: list[int]) -> list[dict[str, Any]] | None:
    """Decode Mode 06 records from the bytes after the ``46`` response byte.

    CAN records are 9 bytes (MID TID UASID value min max); pre-CAN records
    are 6 bytes (TID CID value limit). When a payload divides both ways
    the CAN layout wins. Returns ``None`` when the length fits neither, so
    callers can report the line as unparsed instead of guessing.
    """
    if not data:
        return None
    if len(data) % 9 == 0:
        records = []
        for start in range(0, len(data), 9):
            mid, tid, uasid = data[start:start + 3]
            value_raw = _word(data[start + 3:start + 5])
            min_raw = _word(data[start + 5:start + 7])
            max_raw = _word(data[start + 7:start + 9])
            value, unit = _scale_mode06(value_raw, uasid)
            minimum, _ = _scale_mode06(min_raw, uasid)
            maximum, _ = _scale_mode06(max_raw, uasid)
            passed, status_ar, margin = _mode06_verdict(value_raw, min_raw, max_raw, uasid)
            mid_name = _mid_name(mid)
            tid_name = _tid_name(mid, tid)
            records.append({
                "format": "can",
                "mid": f"{mid:02X}",
                "tid": f"{tid:02X}",
                "uasid": f"{uasid:02X}",
                "monitor_ar": mid_name[0] if mid_name else f"مراقبة معرفة من الصانع (MID {mid:02X})",
                "monitor_en": mid_name[1] if mid_name else "Manufacturer-defined monitor",
                "test_ar": tid_name[0] if tid_name else (
                    f"اختبار معرف من الصانع (TID {tid:02X})" if tid >= 0x80
                    else f"اختبار {tid:02X}"
                ),
                "test_en": tid_name[1] if tid_name else (
                    "Manufacturer-defined test" if tid >= 0x80 else f"Test {tid:02X}"
                ),
                "value": value,
                "minimum": minimum,
                "maximum": maximum,
                "unit": unit,
                "raw_value": value_raw,
                "raw_minimum": min_raw,
                "raw_maximum": max_raw,
                "passed": passed,
                "status_ar": status_ar,
                "margin_percent": margin,
            })
        return records
    if len(data) % 6 == 0:
        records = []
        for start in range(0, len(data), 6):
            tid, cid = data[start], data[start + 1]
            value_raw = _word(data[start + 2:start + 4])
            limit_raw = _word(data[start + 4:start + 6])
            is_minimum = bool(cid & 0x80)
            if value_raw == 0 and limit_raw == 0:
                passed, status_ar = None, "لم يكتمل الاختبار بعد (القيمة والحد صفر)"
            elif is_minimum:
                passed = value_raw >= limit_raw
                status_ar = "ناجح" if passed else "راسب: القيمة دون الحد الأدنى"
            else:
                passed = value_raw <= limit_raw
                status_ar = "ناجح" if passed else "راسب: القيمة فوق الحد الأقصى"
            records.append({
                "format": "pre_can",
                "mid": None,
                "tid": f"{tid:02X}",
                "cid": f"{cid:02X}",
                "uasid": None,
                "monitor_ar": f"اختبار قبل CAN — TID {tid:02X} / CID {cid:02X}",
                "monitor_en": "Pre-CAN test (manufacturer-defined)",
                "test_ar": "قيم خام بلا وحدة قياسية؛ التحويل من جدول الصانع",
                "test_en": "Raw counts; scaling from manufacturer table",
                "value": None,
                "minimum": limit_raw if is_minimum else None,
                "maximum": None if is_minimum else limit_raw,
                "unit": "",
                "raw_value": value_raw,
                "raw_minimum": limit_raw if is_minimum else None,
                "raw_maximum": None if is_minimum else limit_raw,
                "passed": passed,
                "status_ar": status_ar,
                "margin_percent": None,
            })
        return records
    return None


def decode_supported_mids(mid_base: int, data: list[int]) -> list[str]:
    """Supported-MID bitmask reply: ``46 <base> <4 mask bytes>``.

    Bit 7 of the first mask byte is MID base+1, MSB-first like the Mode 01
    supported-PID bitmaps.
    """
    supported = []
    for index in range(32):
        byte = data[index // 8] if index // 8 < len(data) else 0
        if byte & (0x80 >> (index % 8)):
            supported.append(f"{mid_base + index + 1:02X}")
    return supported


# ---------------------------------------------------------------------------
# ELM327 text handling
# ---------------------------------------------------------------------------

# Adapter chatter mapped to a plain Arabic explanation.
_MESSAGES = {
    "NO DATA": "لا بيانات: الوحدة لم ترد على هذا الطلب (قد لا تدعم هذا الوضع أو البروتوكول).",
    "?": "علامة استفهام: المحول لم يفهم الأمر المرسل.",
    "SEARCHING...": "المحول يبحث عن بروتوكول المركبة...",
    "UNABLE TO CONNECT": "تعذر الاتصال: تحقق من إشعال المركبة وتوصيل المحول بمقبس OBD-II.",
    "BUS INIT: ...ERROR": "فشلت تهيئة ناقل الاتصال؛ تحقق من الإشعال والبروتوكول.",
    "BUS INIT: ERROR": "فشلت تهيئة ناقل الاتصال؛ تحقق من الإشعال والبروتوكول.",
    "CAN ERROR": "خطأ في ناقل CAN؛ تحقق من التوصيل والبروتوكول.",
    "BUFFER FULL": "امتلأت ذاكرة المحول المؤقتة؛ أعد المحاولة.",
    "DATA ERROR": "بيانات مشوهة وصلت من الناقل؛ أعد المحاولة.",
    "<DATA ERROR": "بيانات مشوهة وصلت من الناقل؛ أعد المحاولة.",
    "STOPPED": "أوقف المستخدم أو التطبيق العملية.",
    "OK": "قبل المحول الأمر (OK).",
    "LV RESET": "أعاد المحول التشغيل بسبب انخفاض الجهد.",
}

_HEX_LINE = re.compile(r"^[0-9A-Fa-f ]+$")
_INDEXED = re.compile(r"^\s*([0-9A-Fa-f])\s*:\s*(.*)$")
_VOLTAGE = re.compile(r"^(\d+(?:\.\d+)?)\s*V$", re.IGNORECASE)
_HEADER = re.compile(r"^(7[0-9A-F]{2}|18DA[0-9A-F]{4})\s+(.*)$", re.IGNORECASE)
_DTC_MODES = {0x43: "stored", 0x47: "pending", 0x4A: "permanent"}
_MODE_AR = {
    "stored": "أكواد مخزنة (Mode 03)",
    "pending": "أكواد معلقة لم تؤكد بعد (Mode 07)",
    "permanent": "أكواد دائمة لا تمسح يدويا (Mode 0A)",
}


def _hex_bytes(text: str) -> list[int] | None:
    """Parse a hex string with or without spaces into bytes, else None."""
    compact = text.replace(" ", "").strip()
    if not compact or len(compact) % 2 or not re.fullmatch(r"[0-9A-Fa-f]+", compact):
        return None
    return [int(compact[i:i + 2], 16) for i in range(0, len(compact), 2)]


def _strip_can_framing(data: list[int]) -> list[int]:
    """Remove a leading ISO-TP single-frame length byte when present.

    With headers on, a CAN reply looks like ``7E8 06 43 03 00 01 71 00``:
    after the header is stripped, ``06`` is the payload length. It is only
    treated as a length when it exactly matches the remaining byte count,
    so plain ``43 03 00`` replies are untouched.
    """
    if len(data) > 1 and data[0] == len(data) - 1 and data[1] in (*_DTC_MODES, 0x41, 0x42, 0x46, 0x49):
        return data[1:]
    return data


def _collect_payloads(lines: list[str], messages: list[str], unparsed: list[str]) -> list[list[int]]:
    """Turn raw lines into response payloads, handling ELM327 framing."""
    payloads: list[list[int]] = []
    multi: list[int] | None = None  # ISO-TP multi-frame being assembled
    indexed: list[int] | None = None  # ELM327 "0: ... 1: ..." assembly

    def flush_indexed() -> None:
        nonlocal indexed
        if indexed:
            payloads.append(_strip_can_framing(indexed))
        indexed = None

    for raw_line in lines:
        line = raw_line.strip().strip(">").strip()
        if not line:
            continue
        upper = line.upper()
        if upper in _MESSAGES or upper.startswith("ELM327"):
            flush_indexed()
            messages.append(_MESSAGES.get(upper, f"رسالة من المحول: {line}"))
            continue
        voltage = _VOLTAGE.match(line)
        if voltage:
            flush_indexed()
            payloads.append([0xFF, *voltage.group(1).encode()])  # marker, handled later
            continue
        indexed_match = _INDEXED.match(line)
        if indexed_match:
            chunk = _hex_bytes(indexed_match.group(2))
            if chunk is None:
                unparsed.append(raw_line.strip())
                continue
            if indexed_match.group(1) == "0":
                flush_indexed()
                indexed = chunk
            elif indexed is not None:
                indexed.extend(chunk)
            else:
                indexed = chunk
            continue
        if not _HEX_LINE.match(line):
            flush_indexed()
            unparsed.append(line)
            continue
        flush_indexed()
        header = _HEADER.match(line)
        if header:
            line = header.group(2)
        data = _hex_bytes(line)
        if data is None:
            # A lone byte-count line precedes indexed multi-line output.
            if re.fullmatch(r"[0-9A-Fa-f]{3}", line.replace(" ", "")):
                continue
            unparsed.append(raw_line.strip())
            continue
        # Command echo: the request itself (03, 010C, AT...) echoed back.
        if data[0] in (0x03, 0x07, 0x0A) and len(data) == 1:
            continue
        if data[0] == 0x01 and len(data) == 2:
            continue
        if data[0] == 0x02 and len(data) == 3:  # freeze-frame request echo
            continue
        if data[0] == 0x09 and len(data) == 2:  # vehicle-info request echo
            continue
        if data[0] == 0x06 and len(data) == 2:  # Mode 06 request echo
            continue
        # ISO-TP multi-frame: first frame 1x LL, then 2x consecutive frames.
        if data[0] >> 4 == 0x1 and len(data) > 2:
            multi = data[2:]
            continue
        if data[0] >> 4 == 0x2 and multi is not None:
            multi.extend(data[1:])
            # A short final frame (padding) ends the message for our purposes;
            # keep collecting until a non-consecutive line arrives.
            continue
        if multi is not None:
            payloads.append(multi)
            multi = None
        payloads.append(_strip_can_framing(data))
    flush_indexed()
    if multi is not None:
        payloads.append(multi)
    return payloads


def _vin_from_fragments(fragments: list[tuple[int, bytes]]) -> str | None:
    """Assemble a VIN from Mode 09 PID 02 payload fragments.

    A single CAN reply carries ``49 02 01`` plus all 17 ASCII characters;
    older protocols split the VIN over several replies, each prefixed by a
    sequence/count byte. Leading NUL padding (seen on some CAN replies) is
    stripped. Only printable ASCII letters/digits are kept.
    """
    if not fragments:
        return None
    for _seq, chunk in fragments:
        text = "".join(chr(b) for b in chunk if 32 < b < 127).strip()
        if len(text) >= 17:
            return text[:17]
    ordered = b"".join(chunk for _seq, chunk in sorted(fragments))
    text = "".join(chr(b) for b in ordered if 32 < b < 127).strip()
    return text[:17] if len(text) >= 11 else (text or None)


def parse_elm327(text: str) -> dict[str, Any]:
    """Parse pasted ELM327 output into structured, Arabic-labelled data.

    Returns a dict with ``dtcs`` (``{code, kind}``), ``pids`` (decoded
    Mode 01 values), ``readiness`` (PID 01 monitor status or ``None``),
    ``freeze_frame`` (Mode 02 snapshot: ``{frame, dtc, pids}`` or
    ``None``), ``mode06`` (monitor test results) and ``supported_mids``,
    ``vin`` / ``vin_masked`` / ``calibration_ids`` / ``cvns`` (Mode 09;
    mask the VIN before sharing),
    ``adapter_voltage`` (ATRV), ``messages`` and ``unparsed``.
    """
    messages: list[str] = []
    unparsed: list[str] = []
    dtcs: list[dict[str, str]] = []
    pids: list[dict[str, Any]] = []
    readiness: dict[str, Any] | None = None
    freeze_frames: dict[int, dict[str, Any]] = {}
    vin_fragments: list[tuple[int, bytes]] = []
    mode06: list[dict[str, Any]] = []
    supported_mids: list[str] = []
    calibration_ids: list[str] = []
    cvns: list[str] = []
    adapter_voltage: float | None = None

    for payload in _collect_payloads(text.splitlines(), messages, unparsed):
        if not payload:
            continue
        if payload[0] == 0xFF:  # ATRV voltage marker from _collect_payloads
            adapter_voltage = float(bytes(payload[1:]).decode())
            continue
        mode = payload[0]
        if mode in _DTC_MODES:
            body = payload[1:]
            if len(body) % 2 == 1:
                if body[0] == (len(body) - 1) // 2:
                    body = body[1:]
                else:
                    body = body[:-1]
            for code in decode_dtc_bytes(body):
                entry = {"code": code, "kind": _DTC_MODES[mode]}
                if entry not in dtcs:
                    dtcs.append(entry)
        elif mode == 0x41 and len(payload) >= 2:
            if payload[1] == 0x01:
                decoded_readiness = decode_readiness(payload[2:])
                if decoded_readiness is not None:
                    readiness = decoded_readiness
                else:
                    unparsed.append(" ".join(f"{b:02X}" for b in payload))
                continue
            decoded = decode_pid(payload[1], payload[2:])
            if decoded is not None:
                pids.append(decoded)
            else:
                unparsed.append(" ".join(f"{b:02X}" for b in payload))
        elif mode == 0x42 and len(payload) >= 3:
            pid, frame, data = payload[1], payload[2], payload[3:]
            snapshot = freeze_frames.setdefault(
                frame, {"frame": frame, "dtc": None, "pids": [], "readiness": None}
            )
            if pid == 0x02:  # DTC that caused the freeze frame to be stored
                snapshot["dtc"] = (
                    decode_dtc_pair(data[0], data[1]) if len(data) >= 2 else None
                )
            elif pid == 0x01:
                snapshot["readiness"] = decode_readiness(data)
                if snapshot["readiness"] is None:
                    unparsed.append(" ".join(f"{b:02X}" for b in payload))
            else:
                decoded = decode_pid(pid, data)
                if decoded is not None:
                    snapshot["pids"].append(decoded)
                else:
                    unparsed.append(" ".join(f"{b:02X}" for b in payload))
        elif mode == 0x46 and len(payload) >= 2:
            # Supported-MID bitmask: 46 <base 00/20/40...> <4 mask bytes>.
            if payload[1] in (0x00, 0x20, 0x40, 0x60, 0x80, 0xA0, 0xC0, 0xE0) and len(payload) == 6:
                for mid in decode_supported_mids(payload[1], payload[2:]):
                    if mid not in supported_mids:
                        supported_mids.append(mid)
                continue
            records = decode_mode06(payload[1:])
            if records is None:
                unparsed.append(" ".join(f"{b:02X}" for b in payload))
            else:
                mode06.extend(records)
        elif mode == 0x49 and len(payload) >= 3:
            info_type, count, body = payload[1], payload[2], bytes(payload[3:])
            if info_type == 0x02:
                # 49 02 <count/sequence> <ASCII VIN bytes...>
                vin_fragments.append((count, body))
            elif info_type == 0x04:
                # Calibration IDs: ASCII, up to 16 chars each, NUL-padded.
                # One reply may carry several IDs, or one ID per reply.
                for start in range(0, len(body), 16):
                    cal_id = "".join(
                        chr(b) for b in body[start:start + 16] if 32 <= b < 127
                    ).strip()
                    if cal_id and cal_id not in calibration_ids:
                        calibration_ids.append(cal_id)
            elif info_type == 0x06:
                # CVNs: 4 bytes each, shown as 8 hex digits. The value is
                # computed from the calibration by the maker; there is no
                # universal pass/fail number to compare it against here.
                for start in range(0, len(body) - 3, 4):
                    cvn = body[start:start + 4].hex().upper()
                    if cvn not in cvns:
                        cvns.append(cvn)
            elif info_type in (0x03, 0x05):
                continue  # CAL ID / CVN message-count replies; data follows
            else:
                unparsed.append(" ".join(f"{b:02X}" for b in payload))
        elif mode == 0x7F:
            messages.append("رفضت وحدة التحكم الطلب (Negative Response 7F)؛ غالبا الوضع أو المعرف غير مدعوم.")
        else:
            unparsed.append(" ".join(f"{b:02X}" for b in payload))

    vin = _vin_from_fragments(vin_fragments)
    freeze_frame = None
    if freeze_frames:
        # Frame 0 is the standard stored snapshot; prefer it when present.
        freeze_frame = freeze_frames.get(0) or next(iter(freeze_frames.values()))
    return {
        "dtcs": dtcs,
        "pids": pids,
        "readiness": readiness,
        "freeze_frame": freeze_frame,
        "freeze_frames": [freeze_frames[k] for k in sorted(freeze_frames)],
        "mode06": mode06,
        "supported_mids": supported_mids,
        "vin": vin,
        "vin_masked": mask_vin(vin),
        "calibration_ids": calibration_ids,
        "cvns": cvns,
        "adapter_voltage": adapter_voltage,
        "messages": messages,
        "unparsed": unparsed,
    }


def analyse_log(text: str) -> dict[str, Any]:
    """Summarise a whole ELM327 session log.

    Aggregates everything :func:`parse_elm327` finds: unique DTCs by kind,
    per-PID sample count and min/max range, adapter errors, readiness,
    freeze-frame DTC, and a masked VIN. The full VIN is deliberately not
    included in the summary; use :func:`parse_elm327` locally if needed.
    """
    result = parse_elm327(text)
    ranges: dict[str, dict[str, Any]] = {}
    for pid in result["pids"]:
        value = pid.get("value")
        if not isinstance(value, (int, float)):
            continue
        entry = ranges.setdefault(
            pid["pid"],
            {
                "pid": pid["pid"],
                "name_ar": pid["name_ar"],
                "name_en": pid["name_en"],
                "unit": pid["unit"],
                "count": 0,
                "min": value,
                "max": value,
            },
        )
        entry["count"] += 1
        entry["min"] = min(entry["min"], value)
        entry["max"] = max(entry["max"], value)
    dtc_counts: dict[str, int] = {}
    for entry in result["dtcs"]:
        dtc_counts[entry["kind"]] = dtc_counts.get(entry["kind"], 0) + 1
    benign = ("قبل المحول الأمر", "المحول يبحث", "رسالة من المحول: ELM327")
    errors = [m for m in result["messages"] if not m.startswith(benign)]
    freeze = result["freeze_frame"] or {}
    return {
        "lines": sum(1 for line in text.splitlines() if line.strip()),
        "dtcs": result["dtcs"],
        "dtc_counts": dtc_counts,
        "pid_ranges": [ranges[key] for key in sorted(ranges)],
        "pid_samples": len(result["pids"]),
        "adapter_voltage": result["adapter_voltage"],
        "adapter_errors": errors,
        "messages": result["messages"],
        "readiness": result["readiness"],
        "mode06": result["mode06"],
        "mode06_counts": {
            "total": len(result["mode06"]),
            "passed": sum(1 for r in result["mode06"] if r["passed"] is True),
            "failed": sum(1 for r in result["mode06"] if r["passed"] is False),
            "not_run": sum(1 for r in result["mode06"] if r["passed"] is None),
        },
        "supported_mids": result["supported_mids"],
        "calibration_ids": result["calibration_ids"],
        "cvns": result["cvns"],
        "freeze_frame_dtc": freeze.get("dtc"),
        "freeze_frame_pids": freeze.get("pids", []),
        "vin_masked": result["vin_masked"],
        "unparsed": result["unparsed"],
        "unparsed_count": len(result["unparsed"]),
    }


# US-spelling alias for convenience.
summarize_log = analyse_log
