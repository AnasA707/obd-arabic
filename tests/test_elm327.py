"""ELM327 raw-response parsing: known vectors from SAE J1979/J2012."""

import io
import json

from obd_arabic.cli import main
from obd_arabic.elm327 import analyse_log, decode_dtc_bytes, decode_dtc_pair, decode_pid, parse_elm327


def test_dtc_pair_decoding_all_letters():
    assert decode_dtc_pair(0x03, 0x00) == "P0300"
    assert decode_dtc_pair(0x01, 0x71) == "P0171"
    assert decode_dtc_pair(0x04, 0x20) == "P0420"
    assert decode_dtc_pair(0x40, 0x35) == "C0035"  # 01 = chassis
    assert decode_dtc_pair(0x80, 0x01) == "B0001"  # 10 = body
    assert decode_dtc_pair(0xC1, 0x00) == "U0100"  # 11 = network
    assert decode_dtc_pair(0x00, 0x00) is None  # frame padding


def test_dtc_bytes_skip_padding_and_dedupe():
    assert decode_dtc_bytes([0x03, 0x00, 0x01, 0x71, 0x00, 0x00, 0x03, 0x00]) == [
        "P0300",
        "P0171",
    ]


def test_mode03_stored_codes():
    result = parse_elm327("43 03 00 01 71 00 00")
    assert result["dtcs"] == [
        {"code": "P0300", "kind": "stored"},
        {"code": "P0171", "kind": "stored"},
    ]


def test_mode03_spaceless_and_can_count_byte():
    assert parse_elm327("4303000171")["dtcs"][0]["code"] == "P0300"
    # CAN style: 43 <count> <pairs...>
    result = parse_elm327("43 02 03 00 04 20")
    assert [d["code"] for d in result["dtcs"]] == ["P0300", "P0420"]


def test_pending_and_permanent_modes():
    result = parse_elm327("47 01 71\n4A 04 20")
    assert result["dtcs"] == [
        {"code": "P0171", "kind": "pending"},
        {"code": "P0420", "kind": "permanent"},
    ]


def test_can_header_and_length_byte():
    result = parse_elm327("7E8 06 43 03 00 01 71 00")
    assert [d["code"] for d in result["dtcs"]] == ["P0300", "P0171"]


def test_iso_tp_multi_frame():
    text = "7E8 10 0A 43 03 00 01 71 04\n7E8 21 20 00 00 00 00 00 00"
    result = parse_elm327(text)
    assert [d["code"] for d in result["dtcs"]] == ["P0300", "P0171", "P0420"]


def test_indexed_multiline_output():
    text = "014\n0: 43 03 00 01 71\n1: 04 20 00 00"
    result = parse_elm327(text)
    assert [d["code"] for d in result["dtcs"]] == ["P0300", "P0171", "P0420"]


def test_pid_known_vectors():
    assert decode_pid(0x0C, [0x1A, 0xF8])["value"] == 1726  # RPM
    assert decode_pid(0x0D, [0x3C])["value"] == 60  # km/h
    assert decode_pid(0x05, [0x7B])["value"] == 83  # coolant °C
    assert decode_pid(0x0F, [0x46])["value"] == 30  # intake °C
    assert decode_pid(0x10, [0x04, 0xD2])["value"] == 12.34  # MAF g/s
    assert decode_pid(0x11, [0x33])["value"] == 20  # throttle %
    assert decode_pid(0x04, [0x80])["value"] == 50.2  # load %
    assert decode_pid(0x06, [0x8A])["value"] == 7.8  # STFT %
    assert decode_pid(0x07, [0x76])["value"] == -7.8  # LTFT %
    assert decode_pid(0x0B, [0x65])["value"] == 101  # MAP kPa
    assert decode_pid(0x42, [0x37, 0x38])["value"] == 14.136  # module volts
    assert decode_pid(0x2F, [0x80])["value"] == 50.2  # fuel level %
    assert decode_pid(0x46, [0x5A])["value"] == 50  # ambient °C
    assert decode_pid(0x99, [0x00]) is None  # unknown PID
    assert decode_pid(0x0C, [0x1A]) is None  # too short


def test_o2_sensor_pid_with_and_without_trim():
    decoded = decode_pid(0x14, [0x5A, 0x80])
    assert decoded["value"] == 0.45
    assert decoded["fuel_trim_percent"] == 0
    assert "B1S1" in decoded["name_ar"]
    assert "fuel_trim_percent" not in decode_pid(0x15, [0x5A, 0xFF])


def test_mode01_lines_and_arabic_labels():
    result = parse_elm327("41 0C 1A F8\n41 05 7B\n410D3C")
    values = {pid["pid"]: pid["value"] for pid in result["pids"]}
    assert values == {"0C": 1726, "05": 83, "0D": 60}
    assert all(any("\u0600" <= ch <= "\u06ff" for ch in pid["name_ar"]) for pid in result["pids"])


def test_adapter_chatter_and_echoes():
    text = "ELM327 v1.5\n>03\nSEARCHING...\nNO DATA\n>\n010C\n?\nUNABLE TO CONNECT"
    result = parse_elm327(text)
    assert result["dtcs"] == [] and result["pids"] == []
    joined = " ".join(result["messages"])
    assert "لا بيانات" in joined
    assert "تعذر الاتصال" in joined
    assert result["unparsed"] == []


def test_adapter_voltage_and_negative_response():
    result = parse_elm327("12.6V\n7F 03 11")
    assert result["adapter_voltage"] == 12.6
    assert any("رفضت وحدة التحكم" in message for message in result["messages"])


def test_garbage_is_unparsed_not_fatal():
    result = parse_elm327("hello world\n41 0C 1A F8")
    assert result["unparsed"] == ["hello world"]
    assert result["pids"][0]["value"] == 1726


def test_cli_decode_links_dataset_and_hints(capsys):
    assert main(["decode", "43 03 00 01 71", "41 0C 1A F8"]) == 0
    out = capsys.readouterr().out
    assert "P0300" in out and "اختلال احتراق" in out  # linked Arabic record
    assert "1726" in out and "سرعة دوران المحرك" in out
    assert "تلميحات سبب مشترك" in out  # P0300 + P0171 co-occurrence
    assert "لا تغني عن دليل" in out


def test_cli_decode_json_and_stdin(capsys, monkeypatch):
    monkeypatch.setattr("sys.stdin", io.StringIO("43 04 20\n41 0D 3C\n"))
    assert main(["decode", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["dtcs"][0]["code"] == "P0420"
    assert payload["dtcs"][0]["record"]["code"] == "P0420"
    assert payload["pids"][0]["value"] == 60


def test_cli_decode_no_data_returns_1_and_empty_returns_2(capsys, monkeypatch):
    assert main(["decode", "NO DATA"]) == 1
    assert "لا بيانات" in capsys.readouterr().out
    monkeypatch.setattr("sys.stdin", io.StringIO(""))
    assert main(["decode"]) == 2


def test_freeze_frame_mode02_with_associated_dtc():
    result = parse_elm327("42 02 00 03 00\n42 0C 00 1A F8\n42 05 00 7B\n42 06 00 8A")
    freeze = result["freeze_frame"]
    assert freeze["frame"] == 0
    assert freeze["dtc"] == "P0300"
    values = {pid["pid"]: pid["value"] for pid in freeze["pids"]}
    assert values == {"0C": 1726, "05": 83, "06": 7.8}


def test_freeze_frame_no_dtc_and_can_header():
    result = parse_elm327("7E8 05 42 02 00 00 00")
    assert result["freeze_frame"]["dtc"] is None


def test_readiness_pid01_known_vector():
    from obd_arabic.elm327 import decode_readiness

    readiness = decode_readiness([0x82, 0x07, 0x65, 0x04])
    assert readiness["mil_on"] is True
    assert readiness["dtc_count"] == 2
    assert readiness["ignition_type"] == "spark"
    assert readiness["supported_count"] == 7
    assert readiness["complete_count"] == 6
    assert readiness["incomplete_count"] == 1
    evap = next(m for m in readiness["monitors"] if "EVAP" in m["name_ar"])
    assert evap["supported"] is True and evap["complete"] is False
    assert "غير مكتملة" in evap["status_ar"]
    assert decode_readiness([0x00, 0x07]) is None


def test_readiness_via_parse_and_compression_ignition():
    result = parse_elm327("41 01 00 0F FF 00")
    readiness = result["readiness"]
    assert readiness["mil_on"] is False and readiness["dtc_count"] == 0
    assert readiness["ignition_type"] == "compression"
    assert readiness["incomplete_count"] == 0
    assert result["pids"] == []  # PID 01 is readiness, not a live value


def test_vin_mode09_masked_by_default():
    from obd_arabic.elm327 import mask_vin

    vin_hex = " ".join(f"{ord(c):02X}" for c in "1HGCM82633A004352")
    result = parse_elm327(f"49 02 01 {vin_hex}")
    assert result["vin"] == "1HGCM82633A004352"
    assert result["vin_masked"] == "1HG**********4352"
    assert mask_vin(None) is None


def test_vin_split_fragments_and_cli_masking(capsys):
    vin = "1HGCM82633A004352"
    first = " ".join(f"{ord(c):02X}" for c in vin[:8])
    second = " ".join(f"{ord(c):02X}" for c in vin[8:])
    result = parse_elm327(f"49 02 01 {first}\n49 02 02 {second}")
    assert result["vin"] == vin
    assert main(["decode", f"49 02 01 {' '.join(f'{ord(c):02X}' for c in vin)}"]) == 0
    out = capsys.readouterr().out
    assert "1HG**********4352" in out and vin not in out
    assert "لا تشاركه كاملا علنا" in out


def test_analyse_log_summary_ranges_and_errors():
    from obd_arabic.elm327 import analyse_log

    log = "\n".join([
        "ELM327 v1.5", ">03", "43 03 00 01 71", "41 0C 1A F8",
        "41 0C 0F A0", "41 05 7B", "42 02 00 03 00", "NO DATA",
        "UNABLE TO CONNECT", "12.6V", "garbage line",
    ])
    summary = analyse_log(log)
    assert [d["code"] for d in summary["dtcs"]] == ["P0300", "P0171"]
    assert summary["dtc_counts"] == {"stored": 2}
    rpm = next(r for r in summary["pid_ranges"] if r["pid"] == "0C")
    assert rpm["count"] == 2 and rpm["min"] == 1000 and rpm["max"] == 1726
    assert summary["freeze_frame_dtc"] == "P0300"
    assert summary["adapter_voltage"] == 12.6
    assert len(summary["adapter_errors"]) == 2
    assert summary["unparsed_count"] == 1
    assert "vin" not in summary  # summary never carries the full VIN


def test_cli_decode_file_and_json(capsys, tmp_path):
    log = tmp_path / "session.txt"
    log.write_text("43 04 20\n41 0D 3C\n41 0D 50\n41 01 81 07 65 04\n", encoding="utf-8")
    assert main(["decode", "--file", str(log)]) == 0
    out = capsys.readouterr().out
    assert "ملخص سجل ELM327" in out and "P0420" in out
    assert "60–80" in out  # speed range
    assert "غير مكتملة" in out  # EVAP readiness
    assert main(["decode", "--file", str(log), "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["readiness"]["dtc_count"] == 1
    assert main(["decode", "--file", str(tmp_path / "missing.txt")]) == 2
    assert main(["decode", "--file", str(log), "43 03 00"]) == 2


def test_mode06_can_catalyst_vector() -> None:
    result = parse_elm327("46 21 80 05 25 24 20 05 FF FF")
    (test,) = result["mode06"]
    assert test["format"] == "can"
    assert test["mid"] == "21" and test["tid"] == "80" and test["uasid"] == "05"
    assert "المحول الحفاز" in test["monitor_ar"]
    assert "الصانع" in test["test_ar"]  # TID >= 80 is manufacturer-defined
    assert abs(test["value"] - 0.29) < 0.001
    assert abs(test["minimum"] - 0.25) < 0.001
    assert test["passed"] is True
    assert test["margin_percent"] < 20  # close to the limit


def test_mode06_o2_scaled_and_failed_and_not_run() -> None:
    result = parse_elm327(
        "46 01 01 0A 0F A0 00 00 1F 40\n"  # 488 mV within 0..976
        "46 21 80 05 10 00 20 05 FF FF\n"  # below minimum: fail
        "46 31 80 05 00 00 00 00 00 00"  # all zero: not run
    )
    ok, failed, not_run = result["mode06"]
    assert ok["value"] == 488 and ok["unit"] == "mV" and ok["passed"] is True
    assert failed["passed"] is False
    assert not_run["passed"] is None
    assert "لم يكتمل" in not_run["status_ar"]


def test_mode06_multiple_records_one_reply() -> None:
    result = parse_elm327("46 01 01 0A 0F A0 00 00 1F 40 21 80 05 25 24 20 05 FF FF")
    assert [t["mid"] for t in result["mode06"]] == ["01", "21"]


def test_mode06_signed_and_unknown_uasid() -> None:
    signed = parse_elm327("46 35 80 9C FF 9C FF 38 00 C8")["mode06"][0]
    assert signed["value"] == -1.0 and signed["passed"] is True
    unknown = parse_elm327("46 21 80 7F 01 00 00 80 02 00")["mode06"][0]
    assert unknown["value"] is None and unknown["raw_value"] == 256
    assert unknown["passed"] is True  # verdict from raw comparison


def test_mode06_precan_layout() -> None:
    (test,) = parse_elm327("46 10 11 00 2D 00 30")["mode06"]
    assert test["format"] == "pre_can"
    assert test["raw_value"] == 45 and test["raw_maximum"] == 48
    assert test["passed"] is True
    (minimum,) = parse_elm327("46 10 91 00 2D 00 28")["mode06"]
    assert minimum["raw_minimum"] == 40 and minimum["passed"] is True


def test_mode06_supported_mids_and_echo_ignored() -> None:
    result = parse_elm327("06 00\n46 00 80 00 00 01")
    assert result["supported_mids"] == ["01", "20"]
    assert result["mode06"] == []


def test_mode09_calibration_id_and_cvn() -> None:
    result = parse_elm327(
        "49 03 01\n"
        "49 04 01 35 36 30 32 38 39 34 39 41 43 00 00 00 00 00 00\n"
        "49 05 01\n"
        "49 06 01 1A 2B 3C 4D"
    )
    assert result["calibration_ids"] == ["56028949AC"]
    assert result["cvns"] == ["1A2B3C4D"]


def test_mode06_and_cvn_in_log_summary() -> None:
    summary = analyse_log(
        "46 21 80 05 25 24 20 05 FF FF\n46 31 80 05 00 00 00 00 00 00\n"
        "49 06 01 1A 2B 3C 4D\n"
    )
    assert summary["mode06_counts"] == {
        "total": 2, "passed": 1, "failed": 0, "not_run": 1,
    }
    assert summary["cvns"] == ["1A2B3C4D"]
