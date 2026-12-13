"""Command-line interface: ``obd-arabic lookup|search|list`` (or a bare code)."""

from __future__ import annotations

import argparse
import json
import sys

from .core import (
    SEVERITY_AR,
    SYSTEMS_AR,
    filter_by_system,
    is_valid_code,
    known_systems,
    load_codes,
    lookup_code,
    normalise_code,
    search_codes,
)

DISCLAIMER = (
    "تنبيه: هذه المعلومات تعليمية عامة عن الأكواد القياسية، ولا تغني عن دليل "
    "الصيانة الرسمي للصانع وإجراءات السلامة المعتمدة."
)


def format_record(record: dict) -> str:
    system_ar = SYSTEMS_AR.get(record["system"], record["system"])
    severity_ar = SEVERITY_AR.get(record["severity"], record["severity"])
    lines = [
        f"{record['code']} — {record['title_ar']}",
        f"  English: {record['title_en']}",
        f"  النظام: {system_ar} ({record['system']}) | الخطورة: {severity_ar}",
        "  أسباب شائعة:",
        *[f"    - {cause}" for cause in record["common_causes"]],
        "  فحوصات أولية مقترحة:",
        *[f"    - {check}" for check in record["suggested_first_checks"]],
    ]
    return "\n".join(lines)


def _emit(records: list[dict], as_json: bool) -> None:
    if as_json:
        print(json.dumps(records, ensure_ascii=False, indent=2))
        return
    for index, record in enumerate(records):
        if index:
            print()
        print(format_record(record))
    print()
    print(DISCLAIMER)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="obd-arabic",
        description="بحث أكواد أعطال OBD-II بالعربية / Arabic OBD-II fault-code lookup",
    )
    sub = parser.add_subparsers(dest="command")

    lookup = sub.add_parser("lookup", help="ابحث عن كود محدد مثل P0300")
    lookup.add_argument("code")
    lookup.add_argument("--json", action="store_true", help="إخراج بصيغة JSON")

    search = sub.add_parser("search", help="ابحث بكلمة عربية أو إنجليزية")
    search.add_argument("query")
    search.add_argument("--json", action="store_true", help="إخراج بصيغة JSON")

    listing = sub.add_parser("list", help="اعرض الأكواد، ويمكن التصفية حسب النظام")
    listing.add_argument(
        "--system",
        help="مفتاح النظام مثل ignition أو اسمه بالعربية، والأنظمة المتاحة: "
        + ", ".join(known_systems()),
    )
    listing.add_argument(
        "--severity",
        choices=sorted(SEVERITY_AR),
        help="تصفية حسب الخطورة: low, medium, high, critical",
    )
    listing.add_argument("--json", action="store_true", help="إخراج بصيغة JSON")

    stats = sub.add_parser("stats", help="إحصاءات قاعدة البيانات")
    stats.add_argument("--json", action="store_true", help="إخراج بصيغة JSON")
    return parser


def dataset_stats() -> dict:
    """Counts of codes by system and severity, plus the total."""
    records = load_codes()
    by_system: dict[str, int] = {}
    by_severity: dict[str, int] = {}
    for record in records:
        by_system[record["system"]] = by_system.get(record["system"], 0) + 1
        by_severity[record["severity"]] = by_severity.get(record["severity"], 0) + 1
    return {
        "total": len(records),
        "by_system": dict(sorted(by_system.items())),
        "by_severity": {
            key: by_severity[key] for key in SEVERITY_AR if key in by_severity
        },
    }


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    # Shorthand: `obd-arabic P0300` means `obd-arabic lookup P0300`.
    if args and is_valid_code(args[0]):
        args = ["lookup", *args]

    parser = build_parser()
    parsed = parser.parse_args(args)

    if parsed.command == "lookup":
        if not is_valid_code(parsed.code):
            print(
                f"كود غير صالح: {parsed.code!r}. الصيغة المتوقعة حرف (P/B/C/U) ثم أربعة أرقام، مثل P0300.",
                file=sys.stderr,
            )
            return 2
        record = lookup_code(parsed.code)
        if record is None:
            print(
                f"الكود {normalise_code(parsed.code)} غير موجود في قاعدة البيانات الحالية. "
                "قد يكون كودا خاصا بالصانع؛ راجع دليل الصيانة الرسمي.",
                file=sys.stderr,
            )
            return 1
        _emit([record], parsed.json)
        return 0

    if parsed.command == "search":
        results = search_codes(parsed.query)
        if not results:
            if parsed.json:
                print("[]")
            else:
                print(f"لا نتائج عن: {parsed.query}", file=sys.stderr)
            return 1
        _emit(results, parsed.json)
        return 0

    if parsed.command == "list":
        if parsed.system:
            results = filter_by_system(parsed.system)
            if not results:
                print(
                    f"نظام غير معروف: {parsed.system}. الأنظمة المتاحة: "
                    + ", ".join(known_systems()),
                    file=sys.stderr,
                )
                return 1
        else:
            results = list(load_codes())
        if parsed.severity:
            results = [r for r in results if r["severity"] == parsed.severity]
            if not results:
                print("لا أكواد مطابقة للتصفية المطلوبة.", file=sys.stderr)
                return 1
        _emit(results, parsed.json)
        return 0

    if parsed.command == "stats":
        stats = dataset_stats()
        if parsed.json:
            print(json.dumps(stats, ensure_ascii=False, indent=2))
            return 0
        print(f"إجمالي الأكواد: {stats['total']}")
        print("حسب النظام:")
        for system, count in stats["by_system"].items():
            print(f"  {SYSTEMS_AR.get(system, system)} ({system}): {count}")
        print("حسب الخطورة:")
        for severity, count in stats["by_severity"].items():
            print(f"  {SEVERITY_AR.get(severity, severity)} ({severity}): {count}")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
