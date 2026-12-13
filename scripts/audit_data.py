#!/usr/bin/env python3
"""Audit the obd-arabic dataset for quality problems. CI-ready.

Usage: python3 scripts/audit_data.py [--json] [--min-codes 2990]
Exit code 1 when errors are found; warnings never fail the build.
Checks: duplicate/unsorted codes, code pattern, complete fields, Arabic
titles, valid system/severity, duplicate English titles, placeholder text,
inconsistent Arabic terminology, checklist codes that exist, and thin
records (too few causes/checks). No network, standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CODES = ROOT / "src" / "obd_arabic" / "data" / "codes.json"
CHECKLISTS = ROOT / "src" / "obd_arabic" / "data" / "checklists.json"

SYSTEMS = {
    "air_intake", "body", "chassis", "cooling", "electrical", "emissions",
    "engine", "fuel_system", "ignition", "network", "transmission",
}
SEVERITIES = {"low", "medium", "high", "critical"}
CODE_RE = re.compile(r"^[PBCU][0-9][0-9A-F]{3}$")
ARABIC_RE = re.compile(r"[\u0600-\u06FF]")
# Preferred term -> variants that should be normalised to it.
TERMINOLOGY = {
    "ثرموستات": ["ترموستات", "ثيرموستات"],
    "ملتيميتر": ["مالتيميتر", "افوميتر", "أفوميتر"],
    "فيش": ["فيشة"],
    "حساس": ["سنسر"],
    "وحدة التحكم": ["كمبيوتر السيارة"],
}


def audit(records: list, checklists: list, min_codes: int = 2990) -> dict:
    errors: list[str] = []
    warnings: list[str] = []
    if len(records) < min_codes:
        errors.append(f"dataset has {len(records)} codes, below floor {min_codes}")
    codes = [r.get("code", "") for r in records]
    for code, count in Counter(codes).items():
        if count > 1:
            errors.append(f"duplicate code {code} x{count}")
    if codes != sorted(codes):
        errors.append("codes are not sorted")
    titles_en = Counter(r.get("title_en", "").strip().lower() for r in records)
    for title, count in titles_en.items():
        if title and count > 1:
            warnings.append(f"duplicate English title x{count}: {title}")
    for record in records:
        code = record.get("code", "?")
        if not CODE_RE.match(code):
            errors.append(f"{code}: bad code pattern")
        if record.get("system") not in SYSTEMS:
            errors.append(f"{code}: unknown system {record.get('system')!r}")
        if record.get("severity") not in SEVERITIES:
            errors.append(f"{code}: unknown severity {record.get('severity')!r}")
        if not str(record.get("title_en", "")).strip():
            errors.append(f"{code}: empty title_en")
        if not ARABIC_RE.search(str(record.get("title_ar", ""))):
            errors.append(f"{code}: title_ar has no Arabic")
        for field in ("common_causes", "suggested_first_checks"):
            items = record.get(field)
            if not isinstance(items, list) or len(items) < 2:
                errors.append(f"{code}: {field} needs at least 2 items")
            elif len(set(items)) != len(items):
                errors.append(f"{code}: duplicate items in {field}")
            elif any(not str(i).strip() for i in items):
                errors.append(f"{code}: empty item in {field}")
        blob = json.dumps(record, ensure_ascii=False).lower()
        for marker in ("todo", "placeholder", "lorem"):
            if marker in blob:
                errors.append(f"{code}: placeholder marker {marker!r}")
        for preferred, variants in TERMINOLOGY.items():
            for variant in variants:
                if variant in blob:
                    warnings.append(
                        f"{code}: use {preferred!r} instead of {variant!r}"
                    )
        # Safety-critical body/SRS records must carry a safety caveat.
        if record.get("system") == "body" and record.get("severity") == "critical":
            text = " ".join(record.get("suggested_first_checks", []))
            if not any(word in text for word in ("فني", "بطارية", "ملتيميتر", "سلامة")):
                warnings.append(f"{code}: critical body code without safety caveat")
    known = set(codes)
    for item in checklists:
        if item.get("code") not in known:
            errors.append(f"checklist for unknown code {item.get('code')}")
    return {
        "codes": len(records),
        "systems": dict(sorted(Counter(r.get("system") for r in records).items())),
        "severities": dict(sorted(Counter(r.get("severity") for r in records).items())),
        "errors": errors,
        "warnings": warnings,
        "ok": not errors,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--min-codes", type=int, default=2990)
    args = parser.parse_args(argv)
    records = json.loads(CODES.read_text(encoding="utf-8"))
    checklists = (
        json.loads(CHECKLISTS.read_text(encoding="utf-8"))
        if CHECKLISTS.exists() else []
    )
    report = audit(records, checklists, args.min_codes)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"codes: {report['codes']}  systems: {report['systems']}")
        print(f"severities: {report['severities']}")
        for warning in report["warnings"]:
            print(f"WARN  {warning}")
        for error in report["errors"]:
            print(f"ERROR {error}")
        print("audit OK" if report["ok"] else "audit FAILED")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
