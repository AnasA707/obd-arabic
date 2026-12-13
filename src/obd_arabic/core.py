"""Core lookup logic, independent of the command-line interface."""

from __future__ import annotations

import json
import re
from functools import lru_cache
from importlib import resources
from typing import Any

CodeRecord = dict[str, Any]

_CODE_RE = re.compile(r"^[PBCU][0-9]{4}$")

SYSTEMS_AR = {
    "air_intake": "سحب الهواء",
    "chassis": "الهيكل والمكابح",
    "cooling": "التبريد",
    "electrical": "الكهرباء",
    "emissions": "الانبعاثات",
    "engine": "المحرك",
    "fuel_system": "نظام الوقود",
    "ignition": "الإشعال",
    "network": "شبكة الاتصال",
    "transmission": "ناقل الحركة",
}

SEVERITY_AR = {
    "low": "منخفضة",
    "medium": "متوسطة",
    "high": "عالية",
    "critical": "حرجة",
}


def normalise_code(code: str) -> str:
    """Return the canonical form of a code, e.g. ``p0300`` -> ``P0300``."""
    return code.strip().upper().replace("-", "").replace(" ", "")


def is_valid_code(code: str) -> bool:
    return bool(_CODE_RE.match(normalise_code(code)))


@lru_cache(maxsize=1)
def load_codes() -> tuple[CodeRecord, ...]:
    """Load the bundled dataset (cached after first read)."""
    resource = resources.files("obd_arabic").joinpath("data/codes.json")
    with resource.open(encoding="utf-8") as handle:
        records = json.load(handle)
    return tuple(records)


def lookup_code(code: str, records: tuple[CodeRecord, ...] | None = None) -> CodeRecord | None:
    """Return the record for an exact code, or ``None`` if not in the dataset."""
    wanted = normalise_code(code)
    for record in records if records is not None else load_codes():
        if record["code"] == wanted:
            return record
    return None


def search_codes(
    query: str, records: tuple[CodeRecord, ...] | None = None
) -> list[CodeRecord]:
    """Search code, English title, Arabic title, causes and checks for a keyword."""
    needle = query.strip().lower()
    if not needle:
        return []
    results = []
    for record in records if records is not None else load_codes():
        haystack = " ".join(
            [
                record["code"],
                record["title_en"],
                record["title_ar"],
                record["system"],
                SYSTEMS_AR.get(record["system"], ""),
                " ".join(record["common_causes"]),
                " ".join(record["suggested_first_checks"]),
            ]
        ).lower()
        if needle in haystack:
            results.append(record)
    return results


def filter_by_system(
    system: str, records: tuple[CodeRecord, ...] | None = None
) -> list[CodeRecord]:
    """Return all records for a system key (e.g. ``ignition``) or its Arabic name."""
    wanted = system.strip().lower()
    arabic_match = {name: key for key, name in SYSTEMS_AR.items()}
    key = arabic_match.get(system.strip(), wanted)
    return [
        record
        for record in (records if records is not None else load_codes())
        if record["system"] == key
    ]


def known_systems() -> list[str]:
    return sorted({record["system"] for record in load_codes()})
