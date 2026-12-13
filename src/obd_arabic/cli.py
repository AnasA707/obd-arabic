"""Command-line interface: ``obd-arabic lookup|search|list`` (or a bare code)."""

from __future__ import annotations

import argparse
import csv
import io
import json
import sys
from pathlib import Path

from .elm327 import analyse_log, parse_elm327
from .core import (
    SEVERITY_AR,
    SYSTEMS_AR,
    filter_by_system,
    is_valid_code,
    known_systems,
    cooccurrence_hints,
    load_codes,
    lookup_checklist,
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


def format_checklist(item: dict) -> str:
    lines = [f"قائمة فحص الإطار المجمد والبيانات الحية لـ{item['code']}:"]
    for entry in item["record_pids"]:
        lines.append(
            f"  - سجل PID {entry['pid']} ({entry['name_ar']}): {entry['why_ar']}؛ "
            f"{entry['interpret_ar']}"
        )
    lines.append("  خطوات مقترحة:")
    lines.extend(f"    {i}. {step}" for i, step in enumerate(item["steps_ar"], 1))
    lines.append("  فخاخ شائعة:")
    lines.extend(f"    - {trap}" for trap in item["traps_ar"])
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

    decode = sub.add_parser(
        "decode",
        help="فك ردود ELM327 الخام: أكواد، بيانات حية، إطار مجمد، جاهزية، نتائج مراقبات Mode 06، VIN/CAL ID/CVN، أو ملف سجل كامل",
    )
    decode.add_argument(
        "response",
        nargs="*",
        help='سطور الرد كما طبعها المحول، مثل "43 03 00 01 71" و"41 0C 1A F8"؛ '
        "بدونها أو مع - يقرأ من الإدخال القياسي",
    )
    decode.add_argument("--json", action="store_true", help="إخراج بصيغة JSON")
    decode.add_argument(
        "--file",
        metavar="LOG",
        help="تحليل ملف سجل ELM327 كامل وتلخيصه (أكواد، نطاقات PID، أخطاء المحول)",
    )
    decode.add_argument(
        "--show-vin",
        action="store_true",
        help="إظهار رقم الهيكل VIN كاملا محليا (افتراضيا يخفى؛ لا تشاركه علنا)",
    )
    return parser


_DTC_KIND_AR = {
    "stored": "مخزن (Mode 03)",
    "pending": "معلق لم يؤكد بعد (Mode 07)",
    "permanent": "دائم لا يمسح يدويا (Mode 0A)",
}


def format_decoded(result: dict, show_vin: bool = False) -> str:
    """Render a parse_elm327() result with Arabic labels."""
    lines: list[str] = []
    if result["dtcs"]:
        lines.append("أكواد الأعطال المفكوكة:")
        for entry in result["dtcs"]:
            record = lookup_code(entry["code"])
            kind_ar = _DTC_KIND_AR.get(entry["kind"], entry["kind"])
            if record is not None:
                lines.append(f"  {entry['code']} [{kind_ar}] — {record['title_ar']}")
            else:
                lines.append(
                    f"  {entry['code']} [{kind_ar}] — غير موجود في قاعدة البيانات الحالية؛ "
                    "قد يكون خاصا بالصانع، راجع دليل الصيانة."
                )
    if result["pids"]:
        lines.append("البيانات الحية المفكوكة (Mode 01):")
        for pid in result["pids"]:
            line = f"  {pid['name_ar']}: {pid['value']} {pid['unit']} (PID {pid['pid']})"
            if "fuel_trim_percent" in pid:
                line += f" | تصحيح وقود مرتبط: {pid['fuel_trim_percent']} %"
            lines.append(line)
    freeze = result.get("freeze_frame")
    if freeze:
        lines.append(f"الإطار المجمد (Mode 02، إطار {freeze['frame']}):")
        if freeze.get("dtc"):
            record = lookup_code(freeze["dtc"])
            title = f" — {record['title_ar']}" if record else ""
            lines.append(f"  الكود المرتبط بالإطار المجمد: {freeze['dtc']}{title}")
        else:
            lines.append("  لا كود مرتبط بالإطار المجمد (PID 02 = 0000).")
        for pid in freeze.get("pids", []):
            lines.append(
                f"  {pid['name_ar']}: {pid['value']} {pid['unit']} (PID {pid['pid']})"
            )
        if freeze.get("readiness"):
            lines.extend(_format_readiness(freeze["readiness"]))
    if result.get("readiness"):
        lines.extend(_format_readiness(result["readiness"]))
    if result.get("mode06"):
        lines.append("نتائج اختبارات المراقبات (Mode 06):")
        for test in result["mode06"]:
            lines.append(
                f"  {test['monitor_ar']} — {test['test_ar']}: {test['status_ar']}"
            )
            if test["value"] is not None:
                unit = f" {test['unit']}" if test["unit"] else ""
                lines.append(
                    f"    القيمة: {test['value']}{unit} | الحد الأدنى: {test['minimum']}{unit} "
                    f"| الحد الأقصى: {test['maximum']}{unit}"
                    + (f" | هامش متبق: {test['margin_percent']}%" if test["margin_percent"] is not None else "")
                )
            else:
                lines.append(
                    f"    قيمة خام: {test['raw_value']} | حد خام أدنى: {test['raw_minimum']} "
                    f"| حد خام أقصى: {test['raw_maximum']} (بلا وحدة قياسية معروفة)"
                )
        lines.append(
            "  ملاحظة: حدود واختبارات كثيرة معرفة من الصانع؛ لا تقارن القيم بين مركبات مختلفة."
        )
    if result.get("supported_mids"):
        lines.append(
            "مراقبات Mode 06 المدعومة (MID): " + ", ".join(result["supported_mids"])
        )
    if result.get("calibration_ids"):
        lines.append("معرفات المعايرة (CAL ID، Mode 09): " + ", ".join(result["calibration_ids"]))
    if result.get("cvns"):
        lines.append(
            "أرقام التحقق من المعايرة (CVN، Mode 09): " + ", ".join(result["cvns"])
            + " — تقارن بمرجع الصانع لمعايرتك، لا برقم عالمي."
        )
    if result.get("vin"):
        shown = result["vin"] if show_vin else result["vin_masked"]
        lines.append(f"رقم الهيكل (VIN، Mode 09): {shown}")
        lines.append(
            "  خصوصية: رقم الهيكل معرف خاص بمركبتك؛ لا تشاركه كاملا علنا "
            "في المنتديات أو لقطات الشاشة."
        )
    if result["adapter_voltage"] is not None:
        lines.append(f"جهد المحول/البطارية (ATRV): {result['adapter_voltage']} V")
    for message in result["messages"]:
        lines.append(f"رسالة المحول: {message}")
    for line in result["unparsed"]:
        lines.append(f"سطر لم يفهم: {line}")
    return "\n".join(lines)



def _format_readiness(readiness: dict) -> list[str]:
    lines = [
        "حالة الجاهزية والمراقبات (Readiness، PID 01):",
        f"  {readiness['mil_ar']} | عدد الأكواد المخزنة: {readiness['dtc_count']} | "
        f"{readiness['ignition_type_ar']}",
        f"  المراقبات المدعومة: {readiness['supported_count']}، "
        f"المكتملة: {readiness['complete_count']}، "
        f"غير المكتملة: {readiness['incomplete_count']}",
    ]
    for monitor in readiness["monitors"]:
        if monitor["supported"]:
            lines.append(f"    - {monitor['name_ar']}: {monitor['status_ar']}")
    return lines


def format_log_summary(summary: dict) -> str:
    """Render an analyse_log() summary with Arabic labels."""
    lines = [f"ملخص سجل ELM327 ({summary['lines']} سطرا):"]
    if summary["dtcs"]:
        lines.append("أكواد الأعطال:")
        for entry in summary["dtcs"]:
            record = lookup_code(entry["code"])
            kind_ar = _DTC_KIND_AR.get(entry["kind"], entry["kind"])
            title = record["title_ar"] if record else "غير موجود في قاعدة البيانات الحالية"
            lines.append(f"  {entry['code']} [{kind_ar}] — {title}")
    else:
        lines.append("أكواد الأعطال: لا أكواد مفكوكة في السجل.")
    if summary["freeze_frame_dtc"]:
        lines.append(f"كود الإطار المجمد المرتبط: {summary['freeze_frame_dtc']}")
    if summary["pid_ranges"]:
        lines.append("نطاقات البيانات الحية:")
        for entry in summary["pid_ranges"]:
            lines.append(
                f"  {entry['name_ar']} (PID {entry['pid']}): "
                f"{entry['min']}–{entry['max']} {entry['unit']} "
                f"({entry['count']} قراءة)"
            )
    if summary.get("mode06"):
        counts = summary["mode06_counts"]
        lines.append(
            f"نتائج Mode 06: {counts['total']} اختبارا "
            f"({counts['passed']} ناجح، {counts['failed']} راسب، {counts['not_run']} لم يكتمل)"
        )
        for test in summary["mode06"]:
            if test["passed"] is not True:
                lines.append(f"  {test['monitor_ar']} — {test['test_ar']}: {test['status_ar']}")
    if summary.get("calibration_ids"):
        lines.append("معرفات المعايرة (CAL ID): " + ", ".join(summary["calibration_ids"]))
    if summary.get("cvns"):
        lines.append("أرقام التحقق من المعايرة (CVN): " + ", ".join(summary["cvns"]))
    if summary["readiness"]:
        lines.extend(_format_readiness(summary["readiness"]))
    if summary["adapter_voltage"] is not None:
        lines.append(f"جهد المحول/البطارية (ATRV): {summary['adapter_voltage']} V")
    if summary["vin_masked"]:
        lines.append(
            f"رقم الهيكل (VIN) مخفيا: {summary['vin_masked']} "
            "(لا تشارك الرقم الكامل علنا)"
        )
    for error in summary["adapter_errors"]:
        lines.append(f"خطأ/رسالة محول: {error}")
    if summary["unparsed_count"]:
        lines.append(f"سطور لم تفهم: {summary['unparsed_count']}")
    return "\n".join(lines)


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
        if not parsed.json:
            for record in records:
                checklist = lookup_checklist(record["code"])
                if checklist is not None:
                    print()
                    print(format_checklist(checklist))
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

    if parsed.command == "decode":
        if parsed.file and parsed.response:
            print("اختر إما --file أو ردودا ملصقة، لا كليهما.", file=sys.stderr)
            return 2
        if parsed.file:
            try:
                text = Path(parsed.file).read_text(encoding="utf-8", errors="replace")
            except OSError as exc:
                print(f"تعذر قراءة ملف السجل: {exc}", file=sys.stderr)
                return 2
            if not text.strip():
                print("ملف السجل فارغ.", file=sys.stderr)
                return 2
            summary = analyse_log(text)
            if parsed.show_vin:
                summary = {**summary, "vin": parse_elm327(text)["vin"]}
            if parsed.json:
                print(json.dumps(summary, ensure_ascii=False, indent=2))
            else:
                print(format_log_summary(summary))
                if parsed.show_vin and summary.get("vin"):
                    print(f"رقم الهيكل الكامل (محليا فقط): {summary['vin']}")
                print()
                print(DISCLAIMER)
            decoded_anything = bool(
                summary["dtcs"] or summary["pid_ranges"] or summary["readiness"]
                or summary["freeze_frame_dtc"] or summary["vin_masked"]
                or summary.get("mode06") or summary.get("calibration_ids")
                or summary.get("cvns") or summary.get("supported_mids")
                or summary["adapter_voltage"] is not None
            )
            return 0 if decoded_anything else 1
        if not parsed.response or parsed.response == ["-"]:
            text = sys.stdin.read()
        else:
            text = "\n".join(parsed.response)
        if not text.strip():
            print(
                'لا إدخال. الصق ردود المحول، مثال: obd-arabic decode "43 03 00 01 71" "41 0C 1A F8"',
                file=sys.stderr,
            )
            return 2
        result = parse_elm327(text)
        if parsed.json:
            enriched = dict(result)
            if not parsed.show_vin:
                enriched["vin"] = None  # masked by default; see vin_masked
            enriched["dtcs"] = [
                {**entry, "record": lookup_code(entry["code"])} for entry in result["dtcs"]
            ]
            print(json.dumps(enriched, ensure_ascii=False, indent=2))
        else:
            print(format_decoded(result, show_vin=parsed.show_vin))
            known = [entry["code"] for entry in result["dtcs"] if lookup_code(entry["code"])]
            if len(known) > 1:
                hints = cooccurrence_hints(known)
                if hints:
                    print()
                    print("تلميحات سبب مشترك محتمل:")
                    for hint in hints:
                        print(f"  - {hint}")
            print()
            print(DISCLAIMER)
        decoded_anything = bool(
            result["dtcs"] or result["pids"] or result["adapter_voltage"] is not None
            or result["readiness"] or result["freeze_frame"] or result["vin"]
            or result.get("mode06") or result.get("calibration_ids")
            or result.get("cvns") or result.get("supported_mids")
        )
        return 0 if decoded_anything else 1

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
