"""Command-line interface: ``obd-arabic lookup|search|list`` (or a bare code)."""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path

from .core import (
    SEVERITY_AR,
    SYSTEMS_AR,
    filter_by_system,
    is_valid_code,
    known_systems,
    cooccurrence_hints,
    load_codes,
    make_quiz,
    lookup_code,
    normalise_code,
    related_codes,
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
    lookup.add_argument("code", nargs="+", help="كود واحد أو 2-3 أكواد معا لعرض تلميحات السبب المشترك")
    lookup.add_argument("--json", action="store_true", help="إخراج بصيغة JSON")
    lookup.add_argument("--no-related", action="store_true", help="إخفاء الأكواد ذات الصلة")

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

    export = sub.add_parser("export", help="تصدير الأكواد إلى CSV أو JSON")
    export.add_argument("--format", choices=["csv", "json"], default="csv", help="صيغة التصدير")
    export.add_argument("--output", help="مسار ملف الإخراج؛ بدونها يطبع على الشاشة")
    export.add_argument("--system", help="تصفية حسب النظام مثل ignition أو التبريد")
    export.add_argument("--severity", choices=sorted(SEVERITY_AR), help="تصفية حسب الخطورة")

    quiz = sub.add_parser("quiz", help="وضع مذاكرة: اختبار اختيار من متعدد لمعاني الأكواد")
    quiz.add_argument("--count", type=int, default=5, help="عدد الأسئلة (الافتراضي 5)")
    quiz.add_argument("--seed", type=int, help="بذرة عشوائية لتكرار نفس الاختبار أو مشاركته")
    quiz.add_argument("--system", help="حصر الأسئلة في نظام واحد مثل chassis أو التبريد")
    quiz.add_argument("--mode", choices=["meaning", "check", "cause", "mixed"], default="mixed", help="نوع الأسئلة: معنى الكود، الفحص الأسلم، السبب المحتمل، أو مختلط")
    quiz.add_argument(
        "--answers",
        help="إجابات غير تفاعلية مفصولة بفواصل مثل 1,3,2,4,1 (للاختبار والتصحيح الآلي)",
    )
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



def export_records(records: list[dict], fmt: str) -> str:
    """Serialise records as CSV (spreadsheet-friendly) or JSON text."""
    if fmt == "json":
        return json.dumps(records, ensure_ascii=False, indent=2) + "\n"
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["code", "title_ar", "title_en", "system", "severity", "common_causes", "suggested_first_checks"])
    for record in records:
        writer.writerow([
            record["code"], record["title_ar"], record["title_en"],
            record["system"], record["severity"],
            "؛ ".join(record["common_causes"]),
            "؛ ".join(record["suggested_first_checks"]),
        ])
    return buffer.getvalue()


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    # Shorthand: `obd-arabic P0300` means `obd-arabic lookup P0300`.
    if args and is_valid_code(args[0]):
        args = ["lookup", *args]

    parser = build_parser()
    parsed = parser.parse_args(args)

    if parsed.command == "lookup":
        records = []
        for raw_code in parsed.code:
            if not is_valid_code(raw_code):
                print(
                    f"كود غير صالح: {raw_code!r}. الصيغة المتوقعة حرف (P/B/C/U) ثم أربعة أرقام، مثل P0300.",
                    file=sys.stderr,
                )
                return 2
            record = lookup_code(raw_code)
            if record is None:
                print(
                    f"الكود {normalise_code(raw_code)} غير موجود في قاعدة البيانات الحالية. "
                    "قد يكون كودا خاصا بالصانع؛ راجع دليل الصيانة الرسمي.",
                    file=sys.stderr,
                )
                return 1
            records.append(record)
        _emit(records, parsed.json)
        if not parsed.json and len(records) > 1:
            hints = cooccurrence_hints([r["code"] for r in records])
            if hints:
                print()
                print("تلميحات سبب مشترك محتمل:")
                for hint in hints:
                    print(f"  - {hint}")
        if not parsed.json and not parsed.no_related and len(records) == 1:
            related = related_codes(records[0])
            if related:
                print()
                print("أكواد ذات صلة تستحق الفحص معه:")
                for other in related:
                    print(f"  {other['code']} — {other['title_ar']}")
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

    if parsed.command == "export":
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
        text = export_records(results, parsed.format)
        if parsed.output:
            Path(parsed.output).write_text(text, encoding="utf-8-sig" if parsed.format == "csv" else "utf-8")
            print(f"تم تصدير {len(results)} كودا إلى {parsed.output}")
        else:
            sys.stdout.write(text)
        return 0

    if parsed.command == "quiz":
        try:
            questions = make_quiz(count=parsed.count, seed=parsed.seed, system=parsed.system, mode=parsed.mode)
        except ValueError as exc:
            print(str(exc), file=sys.stderr)
            return 1
        given: list[int] = []
        if parsed.answers:
            try:
                given = [int(part) - 1 for part in parsed.answers.split(",") if part.strip()]
            except ValueError:
                print("صيغة الإجابات غير صحيحة؛ مثال: --answers 1,3,2", file=sys.stderr)
                return 2
        score = 0
        print(f"اختبار مذاكرة: {len(questions)} أسئلة. اختر معنى كل كود.")
        for number, question in enumerate(questions, start=1):
            print()
            print(f"{number}. {question['prompt']}")
            for index, option in enumerate(question["options"], start=1):
                print(f"   {index}. {option}")
            if number - 1 < len(given):
                answer = given[number - 1]
            else:
                try:
                    raw = input("إجابتك (1-4): ").strip()
                except EOFError:
                    print("\nانتهى الإدخال؛ أوقف الاختبار.")
                    break
                answer = int(raw) - 1 if raw.isdigit() else -1
            if answer == question["answer_index"]:
                score += 1
                print("✅ صحيح")
            else:
                correct = question["options"][question["answer_index"]]
                print(f"❌ خطأ. الصحيح: {question['answer_index'] + 1}. {correct}")
                print(f"   تنبيه: {question['explanation']}")
        print()
        print(f"النتيجة: {score} من {len(questions)}")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
