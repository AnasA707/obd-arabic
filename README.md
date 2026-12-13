# OBD Arabic — بحث أكواد أعطال OBD-II بالعربية

[![CI](https://github.com/AnasA707/obd-arabic/actions/workflows/ci.yml/badge.svg)](https://github.com/AnasA707/obd-arabic/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](pyproject.toml)
[![Version 6.0.0](https://img.shields.io/badge/version-6.0.0-orange.svg)](CHANGELOG.md)

**لماذا؟** أغلب مراجع أكواد الأعطال بالإنجليزية، فيضطر طالب وفني السيارات
الناطق بالعربية لفك اللغة قبل تعلم التشخيص نفسه. هذا المشروع يخدم التعليم
الفني العربي والورش المستقلة الناطقة بالعربية، وهي فئة كبيرة تفتقر لأدوات
تشخيص مفتوحة بلغتها: بيانات منظمة قابلة للتحقق آليا، اختبارات وCI،
ومصطلحات موحدة تقابل أسماء أجهزة الفحص الإنجليزية. **OBD Arabic** يشرح
**4830 أكواد قياسية شائعة** بالعربية: المعنى، النظام المتأثر، مستوى الخطورة،
الأسباب الشائعة، والفحوصات الأولية الآمنة قبل استبدال أي قطعة — من سطر
الأوامر أو من صفحة ويب عربية تعمل على الجوال دون إنترنت.

**Why?** Most fault-code references are English-only, so Arabic-speaking
automotive students must decode the language before learning diagnosis
itself. OBD Arabic explains **4830 common generic OBD-II codes** in Arabic —
meaning, system, severity, common causes, and safe first checks — from the
CLI or an offline Arabic web page for phones.

## المزايا

- 🔎 بحث فوري بالكود أو بكلمة عربية/إنجليزية، مع تطبيع الحروف العربية في الويب
- 🗂️ 4830 أكواد عبر 11 نظاما، مع تصفية حسب النظام والخطورة
- 📱 صفحة ويب عربية RTL مكتملة ذاتيا للجوال والورشة: [docs/index.html](docs/index.html)
- 🧭 أدوات ويب إبداعية دون إنترنت: مستكشف سيارة تفاعلي (رسم SVG تضغط أنظمته)، كود اليوم وتحدي يومي بسلسلة مذاكرة، بطاقات مذاكرة تنقلب، مقارنة كودين جنبا إلى جنب، بحث صوتي بالعربية، محاكاة تعليمية لمحول ELM327 ببيانات نموذجية، معالج أعراض، تحليل عدة أكواد معا، فك ردود ELM327 داخل المتصفح، اختبار مذاكرة، لوحة إحصاءات وعائلات أكواد، مفضلة وسجل، مشاركة لكل كود، وتقرير تشخيصي قابل للطباعة، ومسار تعلم من عشرة دروس لطلاب SJAHI بتتبع تقدم، وشجرة تشخيص تفاعلية (تقطيع/خليط فقير/عدم تشغيل/حرارة) تنتهي بأسلم فحص تالٍ مع تحذيرات سلامة، وبطاقة عمل ورشة قابلة للطباعة برقم هيكل مخفي جزئيا، وبطاقات قصّ وورقة مذاكرة للطباعة، واختبار مصغر لكل نظام من مستكشف السيارة، ووضع ليلي محفوظ، واختبارات دروس بحد نجاح 70٪ مع ملخص إتمام دراسة ذاتية قابل للطباعة (ليس شهادة رسمية)، وجلسات تشخيص محفوظة قابلة للاستئناف والإرسال لبطاقة العمل أو التقرير، و«كراجي» بنقاط وشارات وتحدي أسبوع ولوحة شرف محلية فقط، ومسرد مصطلحات تفاعلي تصل إليه من شرائح المصطلحات في صفحة الكود، وبحث أسرع بعرض تدريجي للنتائج وزر تثبيت PWA، ومراجعة متباعدة للبطاقات بجدولة SM-2 وقائمة مستحقات يومية، وتصدير/استيراد تقدمك المحلي JSON مع تصفير مؤكد، ووضع معلم يولّد اختبارا قابلا للطباعة من نظام أو درس ببذرة ثابتة ومفتاح إجابة في صفحة مستقلة (تدريب صفي لا اختبار رسمي)، وبحث بالعامية السعودية (بواجي، بلف الحرارة، طرمبة بنزين، دبة التلوث…) يترجم كلام الورشة للمصطلح القياسي وأكواده، ومكتبة 12 حالة تشخيص تدريبية توضيحية تُكشف خطوة خطوة (شكوى، أكواد، فحوصات، سبب جذري، درس)، ومحاكي بيانات حية بعدادات متحركة وسيناريوهات حقن أعطال (تسرب هواء، اختلال، غني، ثرموستات عالق، سخونة)، وترشيح آلي للخيارات المشتتة شديدة التشابه في اختبار المعلم مع ورقة شرح قابلة للطباعة، واختبار مرتبط بكل حالة تدريبية بدرجة نجاح 70٪، ولقطة إطار مجمد من المحاكي تُصدّر لبطاقة العمل أو التقرير، ولعبة «خمّن العطل» بنقاط وسلسلة محلية، ونطق عربي لشرح الكود من المتصفح، ومستويات صعوبة للعبة «خمّن العطل» (سهل/متوسط/صعب بنقاط متدرجة وقرائن أقل) مع وضع مؤقت اختياري بعدّاد تنازلي ومكافأة سرعة، ونطق عربي لملخص كل درس ودليله في مسار التعلم، وبحث عربي متسامح مع الأخطاء الإملائية (تطبيع الحروف ومسافة تحرير صغيرة ونتائج تقريبية موسومة) يعمل مع العامية السعودية أيضا، وجولة يومية ببذرة ثابتة من التاريخ في لعبة «خمّن العطل» (نفس الحالة للجميع اليوم ومحاولة واحدة محسوبة)، وشرائح اقتراح «هل تقصد» عند الخطأ الإملائي، وتحدي لاعبين يتناوبان على جهاز واحد بنقاط محلية مع اختيار نظام الأسئلة ومباراة إعادة وسلسلة مواجهات، وسلسلة أيام جولة اليوم مع نص مشاركة لا يكشف الإجابة، وملصق قابل للطباعة وبطاقة مشاركة (نقشة زخرفية ليست رمز QR)، وصيغة «الأول إلى 3 انتصارات» في تحدي اللاعبين، وملصق كود اليوم اليومي، وبطولة أسبوع محلية لأربعة أو ثمانية لاعبين بخروج المغلوب (ربع نهائي في صيغة الثمانية)، وملصق أرشيف أكواد الأسبوع يجمع أكواد الأيام السبعة في ورقة واحدة، وسجل أبطال بطولة الأسبوع عبر الأسابيع مع الأكثر تتويجا، وتقويم أكواد الشهر ملصقا يجمع كود كل يوم، وترتيب موسم محلي من سجل الأبطال (10 نقاط للقب ونقطة للمشاركة)، وتقويم أكواد السنة ملصقا يجمع أكواد أيام العام شهرا شهرا، ونص مشاركة لترتيب الموسم يلخص النقاط والألقاب والمشاركات (محليا فقط)، وملصق ترتيب موسم قابل للطباعة في ورقة واحدة، وملصق بطل موسم يكرّم متصدر الترتيب المحلي، وقاعة مشاهير محلية تجمع الشارات والأبطال والسلاسل مع ملصق قابل للطباعة، وجدار إنجازات ببلاطات الشارات والألقاب والسلاسل ونسبة اكتمال وهدف تالٍ مع نص مشاركة وملصق قابل للطباعة وتصدير/استيراد تقدم JSON محلي مع مقارنة جدارك بجدار مستورد جنبا إلى جنب ونص مشاركة وملصق قابل للطباعة للمقارنة وسجل محلي يحفظ آخر 20 مقارنة جدارين مع نص مشاركة ومسح مؤكد للسجل وملصق قابل للطباعة للسجل مع إبراز أطول سلسلة تقدم متتالية وزر يعرضها ونص مشاركة وملصق قابل للطباعة للسلسلة ومعالم سلسلة 3/5/10 تقدم متتالٍ مع نص مشاركة وملصق قابل للطباعة للمعالم وعد تنازلي للمعلم القادم يحسب التقدم المتتالي الباقي من سلسلتك الحالية مع نص مشاركة وملصق قابل للطباعة للعد التنازلي وتواريخ تحقيق كل معلم سلسلة لأول مرة مع نص مشاركة وملصق قابل للطباعة لتواريخ المعالم وتصدير تواريخ المعالم JSON محلي واستيراد تواريخ معالم زميل ومقارنتها بتواريخك جنبا إلى جنب مع نص مشاركة وملصق قابل للطباعة للمقارنة وسجل محلي يحفظ آخر 20 مقارنة تواريخ معالم مع ملخص ومشاركة ومسح مؤكد وملصق قابل للطباعة لأحدث 8 مقارنات مع إبراز أطول سلسلة أسبقية متتالية وزر يعرضها مع معالم سلسلة أسبقية 3/5/10 بالتواريخ وتواريخ تحقيقها لأول مرة وعد تنازلي من السلسلة الحالية مع نص مشاركة وملصق قابل للطباعة للمعالم وتصدير معالم سلسلة الأسبقية JSON واستيراد معالم زميل ومقارنتها بمعالمك جنبا إلى جنب مع نص مشاركة وملصق قابل للطباعة للمقارنة وسجل محلي يحفظ آخر 20 مقارنة معالم سلسلة مع ملخص ومشاركة ومسح مؤكد وملصق قابل للطباعة لأحدث 8 مقارنات مع إبراز أطول سلسلة تقدم متتالية في السجل وزر يعرضها مع نص مشاركة وملصق قابل للطباعة للسلسلة ومعالم سلسلة تقدم معالم السلسلة 3/5/10 وتواريخ تحقيقها لأول مرة وعد تنازلي من السلسلة الحالية مع نص مشاركة وملصق قابل للطباعة للمعالم وتصدير معالم سلسلة تقدم معالم السلسلة JSON واستيراد معالم زميل ومقارنتها بمعالمك جنبا إلى جنب دون المساس بتقدمك مع نص مشاركة وملصق قابل للطباعة للمقارنة بعد الاستيراد (محلي فقط) — الدليل: [docs/guides/web-features.md](docs/guides/web-features.md)
- 📚 67 دليل تشخيص بالعربية ومسرد مصطلحات: [docs/guides/](docs/guides/)، [docs/glossary.md](docs/glossary.md)
- 📤 تصدير CSV/JSON وإخراج JSON لكل الأوامر، وإحصاءات `stats`
- 🎓 وضع مذاكرة `quiz`: اختبار اختيار من متعدد لمعاني الأكواد مع بذرة قابلة للمشاركة
- 🛡️ أكواد هيكل وجسم (ABS/TPMS/وسائد هوائية SRS) مع تنبيهات سلامة صريحة
- 🔗 اقتراح أكواد ذات صلة عند البحث عن كود، وورقة ورشة قابلة للطباعة: [docs/workshop-sheet.md](docs/workshop-sheet.md)
- 🔌 فك ردود ELM327 الخام بأمر `decode`: أكواد Mode 03/07/0A، بيانات حية Mode 01، إطار مجمد Mode 02، جاهزية المراقبات PID 01، نتائج اختبارات المراقبات Mode 06 بالهامش المتبقي، ومعرف المعايرة CAL ID ورقم التحقق CVN ورقم هيكل مخفيا افتراضيا (Mode 09)، دون أي اتصال بالمركبة
- 📋 قوائم فحص إطار مجمد وبيانات حية لأكواد شائعة (P0300، P0171/P0174، P0420، P0128، P0442/P0455، P0016) تظهر مع نتيجة البحث
- 🧾 تحليل ملف سجل ELM327 كامل بـ`decode --file`: الأكواد، نطاقات البيانات الحية، وأخطاء المحول ملخصة بالعربية
- 📲 صفحة الويب قابلة للتثبيت كتطبيق (PWA) وتعمل دون إنترنت بعد أول زيارة عبر GitHub Pages
- ✅ اختبارات تحقق من البيانات وCI على Python 3.11 و3.12، وسكربت تدقيق جودة بيانات `scripts/audit_data.py` (تكرارات، مصطلحات، اكتمال) يعمل في CI

## مثال سريع

```text
$ obd-arabic P0300

P0300 — اختلال احتراق عشوائي في أسطوانات متعددة
  English: Random/Multiple Cylinder Misfire Detected
  النظام: الإشعال (ignition) | الخطورة: عالية
  أسباب شائعة:
    - ضعف ضغط الوقود
    - تسرب هواء كبير
    - شمعات أو ملفات إشعال ضعيفة
  فحوصات أولية مقترحة:
    - فحص شمعات الاحتراق وملفات الإشعال
    - قياس ضغط الوقود
    - فحص تسربات السحب وقراءة عدادات الاختلال
```

**بداية سريعة للويب:** افتح [docs/index.html](docs/index.html) في أي متصفح
(تعمل دون إنترنت)، أو نسخة GitHub Pages عند تفعيلها من إعدادات المستودع.

> **تنبيه:** هذه المعلومات تعليمية عامة عن الأكواد القياسية، ولا تغني عن دليل
> الصيانة الرسمي للصانع وإجراءات السلامة المعتمدة. الكود يحدد الدائرة أو النظام
> المشتبه به، ولا يعني تلقائيا أن القطعة المذكورة تالفة. أطفئ المحرك قبل فصل
> الفيش، ولا تقصر أسلاكا حية، ووميض لمبة فحص المحرك مع اختلال شديد يستدعي
> تخفيف الحمل والتوقف بأمان لحماية المحول الحفاز.

## التثبيت

```bash
git clone https://github.com/AnasA707/obd-arabic.git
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

وضع المذاكرة للطلاب (اختبار اختيار من متعدد، والبذرة تجعل الاختبار قابلا
للتكرار والمشاركة مع الزملاء):

```bash
obd-arabic quiz --count 10
obd-arabic quiz --count 5 --seed 7 --system chassis
obd-arabic P0300 P0171   # أكواد معا: تلميحات سبب مشترك محتمل
```

فك ردود محول ELM327 الخام الملصقة (أكواد وبيانات حية) بالعربية:

```bash
obd-arabic decode "43 03 00 01 71" "41 0C 1A F8"
obd-arabic decode "42 02 00 03 00" "42 0C 00 1A F8"   # إطار مجمد
obd-arabic decode "41 01 82 07 65 04"                 # جاهزية المراقبات
obd-arabic decode --file elm327-log.txt                # ملخص سجل كامل
cat elm327-log.txt | obd-arabic decode -
```

تصدير الأكواد إلى ملف CSV (يفتح في جداول البيانات) أو JSON، مع إمكان
التصفية حسب النظام والخطورة:

```bash
obd-arabic export --output codes.csv
obd-arabic export --format json --system cooling --output cooling.json
```

## البحث من المتصفح والجوال

صفحة بحث عربية كاملة في [docs/index.html](docs/index.html): بحث فوري بالكود أو
الكلمة، تصفية حسب النظام والخطورة، وعرض تفاصيل كل كود مع أسبابه وفحوصاته.
الصفحة ملف واحد مكتمل ذاتيا يعمل دون إنترنت ودون أي مكتبات خارجية، ومناسبة
للجوال في الورشة. وعند نشرها عبر GitHub Pages تصبح قابلة للتثبيت كتطبيق
(PWA) مع تخزين مؤقت للعمل دون اتصال، بفضل `docs/manifest.webmanifest`
و`docs/sw.js` المولدين معها. بعد تعديل البيانات أعد توليدها بـ:

```bash
python3 scripts/build_web.py
```

## أدلة تشخيص بالعربية

أدلة تعلم ترتيب الفحص خطوة بخطوة:

- [اختلال الاحتراق (Misfire)](docs/guides/misfire.md)
- [الخليط الفقير والغني](docs/guides/lean-rich.md)
- [نظام التبريد وارتفاع الحرارة](docs/guides/cooling.md)
- [صعوبة التشغيل ونظام الشحن](docs/guides/starting-charging.md)
- [المحرك لا يعمل: لا تدوير / تدوير دون اشتعال](docs/guides/no-start.md)
- [لمبة ABS وحساسات سرعة العجلات](docs/guides/abs-brakes.md)
- [مشاكل تبديل ناقل الحركة الأوتوماتيكي](docs/guides/transmission-shifting.md)
- [الإطار المجمد والبيانات الحية (Freeze Frame & PIDs)](docs/guides/freeze-frame-pids.md)
- [نظام أبخرة الوقود (EVAP)](docs/guides/evap.md)
- [الوعي بسلامة الهجينة والكهربائية](docs/guides/hybrid-ev-safety.md)
- [لماذا لا تستبدل القطعة بعد؟ أخطاء تشخيص شائعة](docs/guides/why-not-replace-yet.md)
- [محولات ELM327: فك الردود الخام](docs/guides/elm327.md)
- [مراقبات الجاهزية والاستعداد لفحص الانبعاثات](docs/guides/readiness-monitors.md)
- [Mode 06: نتائج اختبارات المراقبات ومعرفات المعايرة](docs/guides/mode06.md)
- [قوائم فحص الإطار المجمد والبيانات الحية لأكواد شائعة](docs/guides/freeze-frame-checklists.md)

وورقة ورشة قابلة للطباعة بأشهر الأكواد في [docs/workshop-sheet.md](docs/workshop-sheet.md)، ومسرد مصطلحات التشخيص (Freeze Frame، Fuel Trim، Closed Loop وغيرها)
مشروحا ببساطة في [docs/glossary.md](docs/glossary.md).

الأنظمة المتاحة: `air_intake` (سحب الهواء)، `body` (الجسم وأنظمة السلامة)،
`chassis` (الهيكل والمكابح)،
`cooling` (التبريد)، `electrical` (الكهرباء)، `emissions` (الانبعاثات)،
`engine` (المحرك)، `fuel_system` (نظام الوقود)، `ignition` (الإشعال)،
`network` (شبكة الاتصال)، `transmission` (ناقل الحركة).

## البيانات

تضم قاعدة البيانات الحالية 4830 أكواد قياسية شائعة عبر 11 نظاما، مكتوبة بصياغة
أصلية لهذا المشروع. تنبيه مهم: تعريفات أكواد الهيكل (C) والجسم (B) تختلف
بين الصانعين أكثر من أكواد المحرك القياسية، فتأكد دائما من تعريف الكود
لمركبتك تحديدا قبل شراء أي قطعة. أكواد الوسائد الهوائية (SRS) خطرة:
لا تقس دوائر النشر بملتيميتر عادي، واتبع إجراءات فصل البطارية والانتظار
في دليل الصانع، وأوكل العمل لفني مؤهل.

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
obd-arabic export --output codes.csv
obd-arabic decode "43 03 00 01 71" "41 0C 1A F8"
obd-arabic decode --file elm327-log.txt
```

The bundled dataset covers 4830 common generic codes across 11 systems, written
in original wording for this project. Manufacturer-specific codes are not
included yet. A self-contained Arabic RTL web lookup for phones lives in
[docs/index.html](docs/index.html) (regenerate with `scripts/build_web.py`),
Arabic diagnostic workflow guides are in [docs/guides/](docs/guides/), an
Arabic diagnostics glossary is in [docs/glossary.md](docs/glossary.md), related codes are suggested on lookup, a printable workshop sheet is in
docs/workshop-sheet.md, codes can be exported with `obd-arabic export` (CSV/JSON), students can
practise with `obd-arabic quiz` (seeded multiple-choice), raw ELM327 adapter
responses can be decoded with `obd-arabic decode` (Mode 03/07/0A DTCs,
Mode 01 live data and PID 01 readiness monitors, Mode 02 freeze frame, and
Mode 09 VIN masked by default; whole session logs via `--file`;
Arabic-labelled, parsing only — no vehicle connection),
the web lookup is installable as an offline PWA on GitHub Pages, and the project plan is
in [ROADMAP.md](ROADMAP.md).

**Disclaimer:** This is general educational information about generic codes. It
does not replace the manufacturer's service manual or approved safety
procedures. A code points to a suspect circuit or system; it does not by
itself prove that a named part has failed.

Contributions are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md). Licensed
under MIT.
