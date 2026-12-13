"""Core lookup logic, independent of the command-line interface."""

from __future__ import annotations

import json
import random
import re
from functools import lru_cache
from importlib import resources
from typing import Any

CodeRecord = dict[str, Any]

_CODE_RE = re.compile(r"^[PBCU][0-9][0-9A-F]{3}$")

SYSTEMS_AR = {
    "air_intake": "سحب الهواء",
    "body": "الجسم وأنظمة السلامة",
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


@lru_cache(maxsize=1)
def load_checklists() -> tuple[CodeRecord, ...]:
    """Per-code freeze-frame/live-data checklists for high-frequency codes."""
    resource = resources.files("obd_arabic").joinpath("data/checklists.json")
    with resource.open(encoding="utf-8") as handle:
        return tuple(json.load(handle))


def lookup_checklist(code: str) -> CodeRecord | None:
    """Return the freeze-frame checklist for ``code``, or ``None``."""
    wanted = normalise_code(code)
    for item in load_checklists():
        if item["code"] == wanted:
            return item
    return None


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


def related_codes(
    record: CodeRecord,
    limit: int = 5,
    records: tuple[CodeRecord, ...] | None = None,
) -> list[CodeRecord]:
    """Suggest nearby codes worth checking alongside ``record``.

    Ranking prefers the same code family (same letter and first two digits,
    e.g. P03xx misfire/ignition codes), then the same system, then numeric
    closeness. This mirrors workshop practice: companion codes in the same
    family often share a root cause.
    """
    pool = records if records is not None else load_codes()
    code = record["code"]
    family = code[:3]
    number = int(code[1:], 16)  # hex: hybrid codes look like P0A00

    def score(other: CodeRecord) -> tuple[int, int, str]:
        same_family = 0 if other["code"][:3] == family else 1
        same_system = 0 if other["system"] == record["system"] else 1
        distance = abs(int(other["code"][1:], 16) - number)
        return (same_family + same_system, distance, other["code"])

    candidates = [other for other in pool if other["code"] != code]
    candidates.sort(key=score)
    return candidates[: max(limit, 0)]



# Shared-root-cause hints for codes that commonly appear together. Each rule
# is (required code set, Arabic hint). A rule fires when all its codes are
# present in the queried set; pattern rules below handle families.
_COOCCURRENCE_RULES = [
    ({"P0300", "P0171"}, "اختلال احتراق مع خليط فقير: اشتبه أولا بتسرب هواء في السحب أو ضعف ضغط الوقود قبل استبدال شمعات أو ملفات."),
    ({"P0300", "P0174"}, "اختلال احتراق مع خليط فقير في الضفة 2: افحص تسربات السحب وضغط الوقود وقراءات MAF قبل قطع الإشعال."),
    ({"P0171", "P0174"}, "خليط فقير في الضفتين معا: السبب غالبا مشترك (تسرب سحب، MAF، ضغط وقود) لا حساس أكسجين واحد."),
    ({"U0100", "P0562"}, "فقد اتصال مع انخفاض جهد النظام: افحص البطارية والشحن والأرضي المشترك قبل الحكم على وحدة تحكم."),
    ({"P0420", "P0300"}, "كفاءة محول حفاز مع اختلال احتراق: أصلح الاختلال أولا؛ الوقود غير المحترق يتلف المحول، ولا تستبدله قبل إصلاح السبب."),
    ({"P0420", "P0171"}, "كفاءة محول مع خليط فقير: صحح الخليط وتسربات العادم أولا ثم أعد تقييم المحول."),
    ({"P0011", "P0012"}, "توقيت كامة متقدم ومتأخر معا: اشتبه بضغط/حالة الزيت أو صمام التوقيت العالق قبل السلسلة."),
    ({"C0035", "C0040"}, "حساسا سرعة عجلتين أماميتين معا: افحص تغذية وأرضي وحدة ABS والأسلاك المشتركة قبل استبدال الحساسين."),
    ({"P0562", "P0563"}, "جهد نظام منخفض ومرتفع معا: اشتبه بمنظم الشحن أو توصيلات البطارية والأرضي المتقطعة."),
]


def cooccurrence_hints(codes: list[str]) -> list[str]:
    """Shared-root-cause hints for a set of codes read together.

    Mirrors workshop reasoning: companion codes often share one cause, so
    fixing the shared cause first avoids replacing good parts.
    """
    wanted = {normalise_code(code) for code in codes}
    hints = [hint for required, hint in _COOCCURRENCE_RULES if required <= wanted]
    misfires = {c for c in wanted if c.startswith("P030") and c[4:].isdigit()}
    if len(misfires) >= 2 and "P0300" not in wanted:
        hints.append("اختلال في أسطوانات متعددة: ابحث عن سبب مشترك (وقود، هواء، إشعال عام) قبل معالجة كل أسطوانة وحدها.")
    if any(c.startswith("U01") for c in wanted) and len(wanted) >= 3:
        hints.append("أكواد اتصال متعددة: افحص جهد البطارية والأرضي وناقل CAN قبل استبدال أي وحدة تحكم.")
    return hints


def _unique_options(pool: list[CodeRecord], field: str, correct: str) -> list[str]:
    """Pick 3 distractor texts distinct from each other and the correct one."""
    seen = {correct}
    picked: list[str] = []
    for record in pool:
        value = record[field]
        text = value[0] if isinstance(value, list) else value
        if text not in seen:
            seen.add(text)
            picked.append(text)
        if len(picked) == 3:
            break
    return picked


def make_quiz(
    count: int = 5,
    seed: int | None = None,
    system: str | None = None,
    mode: str = "mixed",
    records: tuple[CodeRecord, ...] | None = None,
) -> list[dict[str, Any]]:
    """Build a study quiz with Arabic multiple-choice questions.

    ``mode`` is ``meaning`` (what does the code mean), ``check`` (safest first
    check), ``cause`` (likely root cause) or ``mixed`` (rotate all three).
    Deterministic for a given ``seed``. Distractors prefer the same system.
    Each question carries an ``explanation`` naming the trap to avoid.
    """
    if mode not in {"meaning", "check", "cause", "mixed"}:
        raise ValueError(f"وضع اختبار غير معروف: {mode}")
    pool = list(records if records is not None else load_codes())
    if system:
        pool = filter_by_system(system, tuple(pool))
    if len(pool) < 4:
        raise ValueError("لا أكواد كافية لبناء اختبار من هذا النظام")
    rng = random.Random(seed)
    count = max(1, min(count, len(pool)))
    kinds = ["meaning", "check", "cause"]
    questions = []
    for position, record in enumerate(rng.sample(pool, count)):
        kind = kinds[position % len(kinds)] if mode == "mixed" else mode
        same_system = [r for r in pool if r["system"] == record["system"] and r["code"] != record["code"]]
        others = [r for r in pool if r["system"] != record["system"]]
        rng.shuffle(same_system)
        rng.shuffle(others)
        if kind == "meaning":
            prompt = f"ما معنى الكود {record['code']}؟"
            correct = record["title_ar"]
            wrong = _unique_options(same_system + others, "title_ar", correct)
            explanation = "الكود يحدد الدائرة أو النظام المشتبه به، ولا يثبت وحده أن القطعة المذكورة تالفة."
        elif kind == "check":
            prompt = f"عند ظهور {record['code']} ({record['title_ar']})، ما الفحص الأول الأسلم؟"
            correct = record["suggested_first_checks"][0]
            wrong = _unique_options(same_system + others, "suggested_first_checks", correct)
            explanation = "ابدأ بالفحص والقياس قبل استبدال القطع؛ الاستبدال المباشر أشهر فخ تشخيصي."
        else:
            prompt = f"أي سبب محتمل شائع للكود {record['code']} ({record['title_ar']})؟"
            correct = record["common_causes"][0]
            wrong = _unique_options(same_system + others, "common_causes", correct)
            explanation = "الأسباب المحتملة قائمة اشتباه لا حكم نهائي؛ أكد بالقياس والبيانات الحية."
        options = [correct, *wrong]
        order = list(range(len(options)))
        rng.shuffle(order)
        shuffled = [options[i] for i in order]
        questions.append(
            {
                "code": record["code"],
                "system": record["system"],
                "kind": kind,
                "prompt": prompt,
                "options": shuffled,
                "answer_index": shuffled.index(correct),
                "explanation": explanation,
            }
        )
    return questions
