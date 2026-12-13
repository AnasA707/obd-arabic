# OBD Arabic — بحث أكواد أعطال OBD-II بالعربية

أداة سطر أوامر مفتوحة المصدر تساعد طلاب وفنيي تقنية السيارات الناطقين بالعربية على فهم
أكواد أعطال OBD-II القياسية: معنى الكود بالعربية والإنجليزية، النظام المتأثر، مستوى
الخطورة، الأسباب الشائعة، والفحوصات الأولية المقترحة قبل استبدال أي قطعة.

> **تنبيه:** هذه المعلومات تعليمية عامة عن الأكواد القياسية، ولا تغني عن دليل
> الصيانة الرسمي للصانع وإجراءات السلامة المعتمدة. الكود يحدد الدائرة أو النظام
> المشتبه به، ولا يعني تلقائيا أن القطعة المذكورة تالفة.

## التثبيت

```bash
git clone <رابط المستودع>
cd obd-arabic
pip install .
```

للتطوير وتشغيل الاختبارات:

```bash
pip install -e ".[dev]"
pytest -q
```

## الاستخدام

البحث عن كود محدد (يمكن كتابة الكود مباشرة):

```bash
obd-arabic P0300
obd-arabic lookup P0420
```

البحث بكلمة عربية أو إنجليزية:

```bash
obd-arabic search ثرموستات
obd-arabic search misfire
```

عرض الأكواد حسب النظام:

```bash
obd-arabic list --system ignition
obd-arabic list --system التبريد
```

إخراج JSON لأي أمر:

```bash
obd-arabic lookup P0171 --json
obd-arabic list --system cooling --json
```

التصفية حسب الخطورة وإحصاءات قاعدة البيانات:

```bash
obd-arabic list --severity critical
obd-arabic stats
```

## البحث من المتصفح والجوال

صفحة بحث عربية كاملة في [docs/index.html](docs/index.html): بحث فوري بالكود أو
الكلمة، تصفية حسب النظام والخطورة، وعرض تفاصيل كل كود مع أسبابه وفحوصاته.
الصفحة ملف واحد مكتمل ذاتيا يعمل دون إنترنت ودون أي مكتبات خارجية، ومناسبة
للجوال في الورشة. بعد تعديل البيانات أعد توليدها بـ:

```bash
python3 scripts/build_web.py
```

## أدلة تشخيص بالعربية

أدلة تعلم ترتيب الفحص خطوة بخطوة:

- [اختلال الاحتراق (Misfire)](docs/guides/misfire.md)
- [الخليط الفقير والغني](docs/guides/lean-rich.md)
- [نظام التبريد وارتفاع الحرارة](docs/guides/cooling.md)
- [صعوبة التشغيل ونظام الشحن](docs/guides/starting-charging.md)

الأنظمة المتاحة: `air_intake` (سحب الهواء)، `chassis` (الهيكل والمكابح)،
`cooling` (التبريد)، `electrical` (الكهرباء)، `emissions` (الانبعاثات)،
`engine` (المحرك)، `fuel_system` (نظام الوقود)، `ignition` (الإشعال)،
`network` (شبكة الاتصال)، `transmission` (ناقل الحركة).

## البيانات

تضم قاعدة البيانات الحالية 236 كودا قياسيا شائعا عبر 10 أنظمة، مكتوبة بصياغة
أصلية لهذا المشروع. الأكواد الخاصة بالصانعين غير مشمولة حاليا؛ راجع دليل
الصيانة الرسمي لمركبتك عند ظهور كود غير موجود هنا.

## المساهمة

راجع [CONTRIBUTING.md](CONTRIBUTING.md) و[خارطة الطريق](ROADMAP.md). تصحيحات
الترجمة وإضافة أكواد قياسية جديدة مرحب بها، بشرط أن تكون الصياغة أصلية لا
منسوخة من أدلة الصانعين.

## الترخيص

MIT — راجع [LICENSE](LICENSE).

---

## English summary

**OBD Arabic** is an open-source command-line tool that explains generic OBD-II
fault codes in Arabic (with English titles) for automotive students and
technicians: affected system, severity, common causes, and suggested first
checks before replacing parts.

```bash
pip install .
obd-arabic P0300
obd-arabic search misfire
obd-arabic list --system ignition --json
obd-arabic list --severity critical
obd-arabic stats
```

The bundled dataset covers 236 common generic codes across 10 systems, written
in original wording for this project. Manufacturer-specific codes are not
included yet. A self-contained Arabic RTL web lookup for phones lives in
[docs/index.html](docs/index.html) (regenerate with `scripts/build_web.py`),
Arabic diagnostic workflow guides are in [docs/guides/](docs/guides/), and the
project plan is in [ROADMAP.md](ROADMAP.md).

**Disclaimer:** This is general educational information about generic codes. It
does not replace the manufacturer's service manual or approved safety
procedures. A code points to a suspect circuit or system; it does not by
itself prove that a named part has failed.

Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Licensed
under MIT.
