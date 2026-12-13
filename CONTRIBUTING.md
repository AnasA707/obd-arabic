# Contributing / المساهمة

شكرا لاهتمامك! هذا المشروع صغير وجديد، والمساهمات المدروسة مرحب بها.
Thanks for your interest — this is a small, new project and thoughtful
contributions are welcome.

## Ways to help / طرق المساهمة

- **Correct a translation** — Arabic wording should be clear to automotive
  students; keep technical terms consistent with the existing dataset.
- **Add generic codes** — only standard (generic) OBD-II codes for now, with
  original wording. Do not copy text from manufacturer manuals, commercial
  databases, or websites.
- **Improve the CLI or tests** — small, focused changes are easiest to review.

## جرّبه على أكواد حقيقية (طلاب SJAHI والورش)

أثمن مساهمة الآن هي التجربة الحقيقية، لا البرمجة:

1. افتح صفحة الويب `docs/index.html` على جوالك وابحث عن كود قابلته فعلا
   في التدريب أو الورشة.
2. إذا لم تجد الكود، أو وجدت شرحا غير واضح، افتح Issue بقالب
   **Code request / correction** واكتب: الكود، نوع السيارة وسنتها إن أمكن،
   وما الذي توقعته. لا ترسل بيانات شخصية أو رقم هيكل كاملا.
3. إذا أفادك الشرح في حالة حقيقية، شارك ذلك في Issue أو نقاش؛ قصص
   الاستخدام الحقيقي تساعدنا نرتب أولويات الأكواد التالية.
4. تصحيح ترجمة مصطلح واحد مساهمة كاملة ومقدّرة.

## Adding a code / إضافة كود

Add an entry to `src/obd_arabic/data/codes.json` with all fields:

```json
{
  "code": "P0000",
  "title_en": "Generic English title",
  "title_ar": "العنوان بالعربية",
  "system": "engine",
  "severity": "medium",
  "common_causes": ["سبب شائع"],
  "suggested_first_checks": ["فحص أولي آمن"]
}
```

Rules:

- `system` must be one of the existing keys (see README) unless you also add
  its Arabic name in `src/obd_arabic/core.py`.
- `severity` is one of `low`, `medium`, `high`, `critical`.
- Suggested checks must be safe first steps; never instruct readers to bypass
  safety systems or work on a hot/pressurised system.
- Keep explanations factual and generic; a code does not prove a part failed.

## Development / التطوير

```bash
pip install -e ".[dev]"
pytest -q
obd-arabic P0300
```

Please make sure tests pass before opening a pull request, and describe what
you changed and why. By contributing, you agree your contribution is licensed
under the MIT License.
