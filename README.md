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

الأنظمة المتاحة: `air_intake` (سحب الهواء)، `chassis` (الهيكل والمكابح)،
`cooling` (التبريد)، `electrical` (الكهرباء)، `emissions` (الانبعاثات)،
`engine` (المحرك)، `fuel_system` (نظام الوقود)، `ignition` (الإشعال)،
`network` (شبكة الاتصال)، `transmission` (ناقل الحركة).

## البيانات

تضم قاعدة البيانات الحالية أكثر من 60 كودا قياسيا شائعا، مكتوبة بصياغة أصلية
لهذا المشروع. الأكواد الخاصة بالصانعين غير مشمولة حاليا؛ راجع دليل الصيانة
الرسمي لمركبتك عند ظهور كود غير موجود هنا.

## المساهمة

راجع [CONTRIBUTING.md](CONTRIBUTING.md). تصحيحات الترجمة وإضافة أكواد قياسية
جديدة مرحب بها، بشرط أن تكون الصياغة أصلية لا منسوخة من أدلة الصانعين.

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
```

The bundled dataset covers 60+ common generic codes, written in original
wording for this project. Manufacturer-specific codes are not included yet.

**Disclaimer:** This is general educational information about generic codes. It
does not replace the manufacturer's service manual or approved safety
procedures. A code points to a suspect circuit or system; it does not by
itself prove that a named part has failed.

Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Licensed
under MIT.
