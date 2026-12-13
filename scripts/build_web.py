#!/usr/bin/env python3
"""Regenerate docs/index.html (self-contained web lookup) from the dataset.

Usage: python3 scripts/build_web.py
The generated page embeds the full dataset, so it works offline, from a
file, or on GitHub Pages with no external dependencies.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "src" / "obd_arabic" / "data" / "codes.json"
CHECKLISTS = ROOT / "src" / "obd_arabic" / "data" / "checklists.json"
OUT = ROOT / "docs" / "index.html"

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
SEVERITY_AR = {"low": "منخفضة", "medium": "متوسطة", "high": "عالية", "critical": "حرجة"}

TEMPLATE = r"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>OBD Arabic — بحث أكواد أعطال OBD-II بالعربية</title>
<meta name="description" content="ابحث في __COUNT__ كود عطل OBD-II بالعربية: المعنى، الأسباب الشائعة، الفحوصات الأولية، معالج أعراض، فك ردود ELM327، ومذاكرة للطلاب. يعمل دون إنترنت.">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<meta name="theme-color" content="#0b6e4f">
<style>
:root{--bg:#f6f7f9;--card:#fff;--text:#17202a;--muted:#5b6b7a;--accent:#0b6e4f;--accent-text:#fff;--chip:#e8f3ee;--border:#d7dee5;--low:#2e7d32;--medium:#b26a00;--high:#c62828;--critical:#7b1fa2}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#10161c;--card:#18222c;--text:#e8eef4;--muted:#9fb0bf;--accent:#2ea87f;--accent-text:#08130e;--chip:#1d2f28;--border:#2b3a47;--low:#7cc47f;--medium:#ffb74d;--high:#ef9a9a;--critical:#ce93d8}}
:root[data-theme="dark"]{--bg:#10161c;--card:#18222c;--text:#e8eef4;--muted:#9fb0bf;--accent:#2ea87f;--accent-text:#08130e;--chip:#1d2f28;--border:#2b3a47;--low:#7cc47f;--medium:#ffb74d;--high:#ef9a9a;--critical:#ce93d8}
:focus-visible{outline:3px solid var(--medium);outline-offset:2px}
button,input,select,textarea{min-height:44px}
.skip{position:absolute;inset-inline-start:1rem;top:-4rem;background:var(--card);color:var(--text);padding:.5rem 1rem;border-radius:.5rem;z-index:9}
.skip:focus{top:.5rem}
.lesson{border:1px solid var(--border);border-radius:.8rem;padding:.8rem 1rem;margin:.6rem 0}
.lesson.done{border-color:var(--accent);background:var(--chip)}
.progress{height:16px;background:var(--chip);border-radius:999px;overflow:hidden}
.progress i{display:block;height:100%;background:var(--accent)}
.tree-opt{display:block;width:100%;text-align:right;margin:.4rem 0}
.job-grid{display:grid;grid-template-columns:1fr 1fr;gap:.7rem}
.job-grid label{display:flex;flex-direction:column;gap:.25rem;font-weight:600}
@media(max-width:640px){.job-grid{grid-template-columns:1fr}.bar-row{grid-template-columns:110px 1fr 40px}header h1{font-size:1.25rem}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,"Segoe UI",Tahoma,Arial,sans-serif;background:var(--bg);color:var(--text);line-height:1.65}
.wrap{max-width:1080px;margin:0 auto;padding:0 1rem}
header{background:var(--accent);color:var(--accent-text);padding:1.4rem 0 1rem}
header h1{margin:0;font-size:1.55rem}
.sub{margin:.3rem 0 1rem;opacity:.92}
nav.tabs{display:flex;gap:.45rem;flex-wrap:wrap}
nav.tabs button{background:transparent;color:inherit;border:1.5px solid currentColor;border-radius:999px;padding:.32rem .95rem;font:inherit;cursor:pointer;opacity:.85}
nav.tabs button.active{background:var(--accent-text);color:var(--accent);opacity:1;font-weight:700}
.controls{display:flex;gap:.6rem;flex-wrap:wrap;margin:1rem 0 .4rem}
.controls input[type=search]{flex:1 1 260px}
input,select,textarea{padding:.6rem .8rem;border-radius:.6rem;border:1px solid var(--border);background:var(--card);color:var(--text);font:inherit}
textarea{width:100%;direction:ltr;text-align:left;font-family:ui-monospace,Consolas,monospace}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:.8rem;padding:.6rem 0 1.2rem}
.card{background:var(--card);border:1px solid var(--border);border-radius:.8rem;padding:.9rem 1rem;cursor:pointer;text-align:right;width:100%;color:var(--text);font:inherit}
.card:hover{border-color:var(--accent)}
.code{font-family:ui-monospace,Consolas,monospace;font-weight:700;font-size:1.15rem;direction:ltr;display:inline-block}
.title{font-weight:600;margin:.2rem 0}
.en{color:var(--muted);font-size:.88rem;direction:ltr;text-align:right}
.badges{margin-top:.5rem;display:flex;gap:.4rem;flex-wrap:wrap}
.badge{background:var(--chip);border-radius:999px;padding:.05rem .6rem;font-size:.82rem}
.sev-low{color:var(--low)}.sev-medium{color:var(--medium)}.sev-high{color:var(--high)}.sev-critical{color:var(--critical);font-weight:700}
.panel{background:var(--card);border:1px solid var(--border);border-radius:.9rem;padding:1rem 1.1rem;margin:1rem 0}
#detail{border:2px solid var(--accent);display:none}
#detail.open{display:block}
#detail h2{margin:.1rem 0;font-size:1.2rem}
#detail ul,.panel ul{margin:.3rem 0 .8rem;padding-inline-start:1.2rem}
.btn{background:var(--accent);color:var(--accent-text);border:0;border-radius:.6rem;padding:.45rem 1rem;font:inherit;cursor:pointer;margin:.15rem}
.btn.ghost{background:var(--chip);color:var(--text)}
.chip{background:var(--chip);color:var(--text);border:1px solid var(--border);border-radius:999px;padding:.2rem .8rem;font:inherit;cursor:pointer;margin:.15rem}
.chip.on{background:var(--accent);color:var(--accent-text);font-weight:700}
.bar-row{display:grid;grid-template-columns:150px 1fr 48px;gap:.6rem;align-items:center;margin:.3rem 0}
.bar{height:14px;background:var(--chip);border-radius:999px;overflow:hidden}
.bar i{display:block;height:100%;background:var(--accent);border-radius:999px}
.warn{border-inline-start:4px solid var(--medium);padding:.4rem .8rem;background:var(--chip);border-radius:.4rem}
.mono{direction:ltr;font-family:ui-monospace,Consolas,monospace;text-align:left}
footer{color:var(--muted);font-size:.9rem;padding:1rem 0 2rem}
.empty{text-align:center;color:var(--muted);padding:2rem 0}
.quiz-opt{display:block;width:100%;text-align:right;margin:.4rem 0}
.quiz-opt.right{outline:3px solid var(--low)}
.quiz-opt.wrong{outline:3px solid var(--high)}
section.tab{display:none}
section.tab.open{display:block}
#printReport{display:none}
.car-wrap{overflow-x:auto}
svg.car{width:100%;min-width:560px;height:auto;display:block}
svg.car .zone{cursor:pointer;stroke:var(--border);stroke-width:2;opacity:.92}
svg.car .zone:hover,svg.car .zone.on{stroke:var(--accent);stroke-width:4;opacity:1}
svg.car text{fill:var(--text);font-size:15px;font-weight:700;pointer-events:none}
.flash{perspective:900px;max-width:520px;margin:1rem auto}
.flash-inner{position:relative;transition:transform .55s;transform-style:preserve-3d;min-height:190px}
.flash.flipped .flash-inner{transform:rotateY(180deg)}
.flash-face{position:absolute;inset:0;backface-visibility:hidden;background:var(--chip);border:2px solid var(--accent);border-radius:1rem;padding:1.2rem;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.flash-back{transform:rotateY(180deg)}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:.8rem}
@media(max-width:640px){.cmp{grid-template-columns:1fr}}
table.cmp-t{width:100%;border-collapse:collapse}
table.cmp-t td,table.cmp-t th{border:1px solid var(--border);padding:.45rem .6rem;text-align:right;vertical-align:top}
.badge-card{display:inline-block;background:var(--chip);border:1.5px solid var(--border);border-radius:.8rem;padding:.5rem .9rem;margin:.25rem;text-align:center}
.badge-card.earned{border-color:var(--accent);font-weight:700}
.badge-card.locked{opacity:.55}
.term-chip{margin:.15rem}
.cert{border:3px double var(--accent);border-radius:1rem;padding:1.2rem;text-align:center}
.demo-log{background:#0d1512;color:#b7f0d2;border-radius:.7rem;padding:.8rem 1rem;direction:ltr;text-align:left;font-family:ui-monospace,Consolas,monospace;white-space:pre-wrap;min-height:5rem}
.gauge{display:inline-block;background:var(--chip);border-radius:.8rem;padding:.5rem 1rem;margin:.25rem;text-align:center}
.gauge b{display:block;font-size:1.35rem;direction:ltr}
.sim-gauges{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:.7rem;margin:.8rem 0}
.sim-gauge{background:var(--chip);border-radius:.8rem;padding:.7rem .9rem;text-align:center}
.sim-gauge b{display:block;font-size:1.5rem;direction:ltr}
.sim-gauge .bar{margin-top:.4rem}
.sim-gauge.bad{outline:3px solid var(--high)}
.case-step{border-inline-start:4px solid var(--accent);padding:.4rem .9rem;margin:.7rem 0;background:var(--chip);border-radius:.4rem}
@media print{
  body>*{display:none!important}
  #printReport{display:block!important;color:#000;background:#fff;padding:1rem}
  #printReport h1{font-size:1.3rem}
  #printReport .rep-code{border:1px solid #999;border-radius:.5rem;padding:.7rem 1rem;margin:.7rem 0;page-break-inside:avoid}
  #printReport .deck{display:grid;grid-template-columns:1fr 1fr;gap:.6rem}
  #printReport .print-card{border:1.5px dashed #666;border-radius:.5rem;padding:.8rem;min-height:7rem;page-break-inside:avoid}
  #printReport .print-card .back{border-top:1px dotted #999;margin-top:.5rem;padding-top:.5rem}
  #printReport table{width:100%;border-collapse:collapse}
  #printReport td,#printReport th{border:1px solid #999;padding:.45rem .6rem;text-align:right}
  #printReport .page-break{page-break-before:always}
  #printReport .sign{display:grid;grid-template-columns:1fr 1fr;gap:2rem;margin-top:2.5rem}
  #printReport .poster{border:4px solid #0b6e4f;border-radius:1rem;padding:2rem;text-align:center}
  #printReport .poster h1{font-size:2.2rem;margin:.4rem 0}
  #printReport .poster .big{font-size:1.35rem;line-height:1.9}
  #printReport .poster .url{direction:ltr;font-family:ui-monospace,Consolas,monospace;font-size:1.15rem;font-weight:700}
  #printReport .poster-pattern{display:grid;grid-template-columns:repeat(12,1.1rem);gap:2px;justify-content:center;margin:1rem auto}
  #printReport .poster-pattern i{width:1.1rem;height:1.1rem;background:#fff;border:1px solid #ccc}
  #printReport .poster-pattern i.on{background:#0b6e4f}
}
</style>
</head>
<body>
<a class="skip" href="#main">تخط إلى المحتوى</a>
<header><div class="wrap">
<h1>OBD Arabic — أكواد أعطال OBD-II بالعربية</h1>
<p class="sub">__COUNT__ كودا قياسيا: المعنى والأسباب والفحوصات الأولية، ومعالج أعراض، وفك ردود ELM327، ومذاكرة للطلاب — كله يعمل دون إنترنت.</p>
<p><button class="btn ghost" id="installBtn" type="button" hidden>📲 ثبّت التطبيق دون إنترنت</button> <span id="installMsg"></span></p>
<p><button class="btn ghost" id="themeBtn" type="button" aria-pressed="false">🌙 الوضع الليلي</button></p>
<nav class="tabs" aria-label="أقسام الموقع">
<button type="button" data-tab="search" class="active">بحث الأكواد</button>
<button type="button" data-tab="symptoms">معالج الأعراض</button>
<button type="button" data-tab="multi">تحليل عدة أكواد</button>
<button type="button" data-tab="elm">فك ELM327</button>
<button type="button" data-tab="quiz">مذاكرة واختبار</button>
<button type="button" data-tab="explore">مستكشف السيارة</button>
<button type="button" data-tab="dash">لوحة الأكواد</button>
<button type="button" data-tab="learn">مسار التعلم</button>
<button type="button" data-tab="tree">شجرة تشخيص</button>
<button type="button" data-tab="job">بطاقة عمل ورشة</button>
<button type="button" data-tab="teacher">وضع المعلم 📝</button>
<button type="button" data-tab="cases">حالات تدريبية 🕵️</button>
<button type="button" data-tab="sim">محاكي البيانات الحية 📈</button>
<button type="button" data-tab="game">خمّن العطل 🎯</button>
<button type="button" data-tab="garage">كراجي 🏆</button>
<button type="button" data-tab="glossary">مسرد المصطلحات</button>
<button type="button" data-tab="report">تقريري</button>
</nav>
</div></header>
<main class="wrap" id="main">
<section id="detail" class="panel" aria-live="polite"></section>

<section id="tab-search" class="tab open">
<div class="controls">
<input id="q" type="search" placeholder="ابحث بكود مثل P0300 أو كلمة مثل ثرموستات أو misfire" aria-label="بحث">
<select id="system" aria-label="النظام"><option value="">كل الأنظمة</option></select>
<select id="severity" aria-label="الخطورة"><option value="">كل مستويات الخطورة</option></select>
<button class="btn ghost" id="voiceBtn" type="button">🎙 بحث صوتي</button>
</div>
<p id="voiceMsg" aria-live="polite"></p>
<p>جرّب بالعامية السعودية: <span id="aliasChips"></span></p>
<p id="aliasNote" aria-live="polite"></p>
<p id="didYouMean" aria-live="polite"></p>
<div class="panel"><h3>كود اليوم</h3><div id="dailyCode"></div></div>
<div class="panel"><h3>قارن كودين جنبا إلى جنب</h3>
<div class="controls"><input id="cmpA" placeholder="P0171" aria-label="الكود الأول" style="direction:ltr;text-align:left">
<input id="cmpB" placeholder="P0174" aria-label="الكود الثاني" style="direction:ltr;text-align:left">
<button class="btn" id="cmpBtn" type="button">قارن</button></div>
<div id="cmpOut"></div></div>
<div id="favRow"></div>
<div id="histRow"></div>
<p id="count"></p>
<div id="results" class="grid"></div>
<p style="text-align:center"><button class="btn ghost" id="moreBtn" type="button" hidden>عرض المزيد من النتائج</button></p>
<p id="empty" class="empty" hidden>لا نتائج مطابقة. جرّب كلمة أخرى، أو تأكد من صيغة الكود (حرف P/B/C/U ثم أربعة أرقام). قد يكون الكود خاصا بالصانع.</p>
</section>

<section id="tab-symptoms" class="tab">
<div class="panel">
<h2>معالج الأعراض</h2>
<p>اختر ما تلاحظه في المركبة، وسنقترح عائلات الأكواد الأقرب وأسلم الفحوصات الأولى.</p>
<p class="warn"><strong>إرشاد لا تشخيص:</strong> الأعراض الواحدة لها أسباب كثيرة. اقرأ الأكواد الفعلية بجهاز فحص قبل استبدال أي قطعة، وتوقف بأمان عند حرارة مرتفعة أو وميض لمبة فحص المحرك أو فقدان فرامل.</p>
<div id="symptomChips"></div>
<div id="symptomOut"></div>
</div>
</section>

<section id="tab-multi" class="tab">
<div class="panel">
<h2>تحليل عدة أكواد معا</h2>
<p>أدخل كودين أو ثلاثة ظهرت معا (مفصولة بمسافة أو فاصلة) لعرض تلميحات السبب الجذري المشترك.</p>
<div class="controls">
<input id="multiIn" type="search" placeholder="مثال: P0171 P0174 P0300" aria-label="أكواد متعددة" style="direction:ltr;text-align:left">
<button class="btn" id="multiBtn" type="button">حلّل</button>
</div>
<div id="multiOut"></div>
</div>
</section>

<section id="tab-elm" class="tab">
<div class="panel">
<h2>فك ردود ELM327</h2>
<p>الصق رد المحول كما هو (أكواد Mode 03/07/0A، بيانات حية Mode 01، نتائج Mode 06، أو Mode 09) وسيُفك في متصفحك دون إرسال أي شيء لأي خادم. رقم VIN يُخفى جزئيا تلقائيا.</p>
<textarea id="elmIn" rows="6" placeholder="43 01 71 03 00 00 00&#10;41 0C 1A F8&#10;46 21 80 05 25 24 20 05 FF FF"></textarea>
<p><button class="btn" id="elmBtn" type="button">فك الرد</button>
<button class="btn ghost" id="elmSample" type="button">مثال جاهز</button></p>
<div id="elmOut"></div>
<hr>
<h3>وضع تجريبي: محاكاة محول ELM327</h3>
<p class="warn"><strong>محاكاة تعليمية ببيانات نموذجية، ليست اتصالا حقيقيا بالمركبة.</strong> لا نرسل أوامر مسح أكواد أبدا. للاتصال الحقيقي استخدم تطبيق محول موثوقا، واقرأ الأكواد والبيانات فقط، ولا تمسح قبل توثيق الإطار المجمد.</p>
<p><button class="btn" id="demoBtn" type="button">شغّل المحاكاة</button></p>
<div class="demo-log" id="demoLog" aria-live="polite">جاهز للمحاكاة…</div>
<div id="demoGauges"></div>
</div>
</section>

<section id="tab-quiz" class="tab">
<div class="panel">
<h2>مذاكرة واختبار للطلاب</h2>
<p>أسئلة من قاعدة الأكواد نفسها: معنى الكود، أو فحصه الأول، أو سببه الشائع. نتيجتك تحفظ على جهازك فقط.</p>
<p id="quizScore"></p>
<div id="quizBox"></div>
<p id="streakLine"></p>
<p><button class="btn" id="dailyQuizBtn" type="button">تحدي اليوم</button>
<button class="btn" id="quizStart" type="button">سؤال جديد</button></p>
<h3>تحدي لاعبين على جهاز واحد 👥</h3>
<p>مرّر الجهاز بينكما: يتناوب لاعبان على أسئلة من قاعدة الأكواد، 10 نقاط للإجابة الصحيحة، والنتيجة محلية على هذا الجهاز فقط لا ترتيب عالمي. اختر نظاما واحدا للتركيز عليه أو اترك كل الأنظمة، وبعد النهاية زر «مباراة إعادة» يبدأ جولة جديدة بنفس اللاعبين والنظام مع تتبع انتصارات السلسلة. صيغة «الأول إلى 3 انتصارات» تحسم بطل السلسلة عند فوز لاعب بثلاث مباريات.</p>
<div class="controls"><input id="duelNameA" placeholder="اسم اللاعب الأول" aria-label="اسم اللاعب الأول">
<input id="duelNameB" placeholder="اسم اللاعب الثاني" aria-label="اسم اللاعب الثاني">
<label>أسئلة لكل لاعب <select id="duelRounds" aria-label="عدد أسئلة كل لاعب">
<option value="3">3</option><option value="5" selected>5</option><option value="10">10</option></select></label>
<label>نظام الأسئلة <select id="duelSystem" aria-label="نظام أسئلة التحدي"><option value="">كل الأنظمة</option></select></label>
<label>صيغة المواجهة <select id="duelFormat" aria-label="صيغة مواجهة اللاعبين">
<option value="single">مباراة واحدة</option>
<option value="best3">الأفضل من خمس: الأول إلى 3 انتصارات 🏆</option></select></label>
<button class="btn" id="duelStart" type="button">ابدأ تحدي اللاعبين</button></div>
<div id="duelBox"></div>
<h3>بطولة الأسبوع المحلية 🏟️</h3>
<p>بطولة خروج مغلوب لأربعة أو ثمانية لاعبين على هذا الجهاز: في صيغة الثمانية ربع نهائي ثم نصف نهائي ثم نهائي، وفي الأربعة نصفا نهائي ثم نهائي، وكل مباراة تحدي لاعبين بأسئلة من قاعدة الأكواد (التعادل يعاد). تُحفظ البطولة محليا مرتبطة بأسبوعها؛ عند بدء أسبوع جديد تبدأ بطولة جديدة. محلية فقط، لا ترتيب عالمي ولا خادم.</p>
<div class="controls"><label>عدد اللاعبين <select id="tourSize" aria-label="عدد لاعبي البطولة">
<option value="4">4 لاعبين</option>
<option value="8">8 لاعبين — ربع نهائي 🏟️</option></select></label>
<input id="tourName1" placeholder="اللاعب 1" aria-label="اسم لاعب البطولة الأول">
<input id="tourName2" placeholder="اللاعب 2" aria-label="اسم لاعب البطولة الثاني">
<input id="tourName3" placeholder="اللاعب 3" aria-label="اسم لاعب البطولة الثالث">
<input id="tourName4" placeholder="اللاعب 4" aria-label="اسم لاعب البطولة الرابع">
<span id="tourExtraNames" hidden><input id="tourName5" placeholder="اللاعب 5" aria-label="اسم لاعب البطولة الخامس">
<input id="tourName6" placeholder="اللاعب 6" aria-label="اسم لاعب البطولة السادس">
<input id="tourName7" placeholder="اللاعب 7" aria-label="اسم لاعب البطولة السابع">
<input id="tourName8" placeholder="اللاعب 8" aria-label="اسم لاعب البطولة الثامن"></span>
<button class="btn" id="tourStart" type="button">ابدأ بطولة الأسبوع</button></div>
<div id="tourBox"></div>
<div id="champBox"></div>
<p><button class="btn ghost" id="seasonShareBtn" type="button">مشاركة ترتيب الموسم 🏆</button>
<button class="btn ghost" id="seasonPosterBtn" type="button">طباعة ملصق ترتيب الموسم 🖨️</button>
<button class="btn ghost" id="championPosterBtn" type="button">طباعة ملصق بطل الموسم 👑</button></p>
<p id="seasonMsg" aria-live="polite"></p>
<h3>بطاقات مذاكرة</h3>
<div class="flash" id="flashCard"><div class="flash-inner">
<div class="flash-face" id="flashFront">اضغط «بطاقة جديدة» ثم اضغط البطاقة لقلبها</div>
<div class="flash-face flash-back" id="flashBack"></div>
</div></div>
<p style="text-align:center"><button class="btn" id="flashBtn" type="button">بطاقة جديدة</button>
<button class="btn ghost" id="flashKnow" type="button">عرفتها ✓</button>
<button class="btn ghost" id="flashMiss" type="button">أعدها عليّ</button></p>
<p id="flashScore"></p>
<h3>مراجعة متباعدة (تكرار متباعد SM-2)</h3>
<p>البطاقة التي تنساها تعود غدا، والتي تعرفها تتباعد مراجعتها تدريجيا (يوم، ثم 6 أيام، ثم أطول حسب سهولتها) حتى تثبت في ذاكرتك. جدولك يحفظ على جهازك فقط.</p>
<p id="srsStats" aria-live="polite"></p>
<p><button class="btn" id="srsStart" type="button">ابدأ مراجعة اليوم</button></p>
<div id="srsBox"></div>
<h3>مجموعة بطاقات وورقة مذاكرة للطباعة</h3>
<p>اطبع بطاقات قصّ من مفضّلتك أو من نظام تختاره، أو ورقة مذاكرة بجدول الأكواد وأسبابها وأول فحص. الوجه والظهر في البطاقة نفسها لتقصّها وتذاكر دون جوال.</p>
<div class="controls">
<select id="deckSource" aria-label="مصدر البطاقات"><option value="favs">من المفضلة</option><option value="system">من نظام</option><option value="history">من آخر ما فتحته</option></select>
<select id="deckSystem" aria-label="نظام البطاقات"></select>
<button class="btn" id="printDeckBtn" type="button">طباعة البطاقات</button>
<button class="btn ghost" id="printStudyBtn" type="button">طباعة ورقة مذاكرة</button>
</div>
<p id="deckMsg" aria-live="polite"></p>
</div>
</section>

<section id="tab-explore" class="tab">
<div class="panel">
<h2>مستكشف السيارة التفاعلي</h2>
<p>اضغط أي نظام في الرسم لتصفية أكواده وعرض دليله وأشهر أكواده. رسم تعليمي مبسط، أماكن المكونات تختلف حسب المركبة.</p>
<div class="car-wrap"><svg class="car" viewBox="0 0 900 360" role="img" aria-label="رسم سيارة بأنظمة قابلة للضغط">
<rect class="zone" data-system="cooling" x="40" y="120" width="70" height="110" rx="12" fill="#7fc8e8"/>
<rect class="zone" data-system="air_intake" x="120" y="80" width="110" height="60" rx="12" fill="#b8e0c8"/>
<rect class="zone" data-system="engine" x="120" y="150" width="170" height="100" rx="14" fill="#f4c27a"/>
<rect class="zone" data-system="ignition" x="200" y="95" width="90" height="45" rx="10" fill="#f7e08a"/>
<rect class="zone" data-system="electrical" x="310" y="90" width="80" height="55" rx="10" fill="#d9c7f2"/>
<rect class="zone" data-system="transmission" x="300" y="170" width="150" height="75" rx="14" fill="#f2a9a9"/>
<path class="zone" data-system="body" d="M430 245 L470 130 Q480 105 520 102 L640 102 Q685 105 720 150 L760 245 Z" fill="#a9c7f2"/>
<rect class="zone" data-system="network" x="500" y="165" width="120" height="45" rx="10" fill="#c9b8f5"/>
<rect class="zone" data-system="fuel_system" x="690" y="205" width="110" height="55" rx="12" fill="#f7b267"/>
<rect class="zone" data-system="emissions" x="120" y="285" width="640" height="34" rx="17" fill="#b7c9b0"/>
<circle class="zone" data-system="chassis" cx="210" cy="275" r="52" fill="#8a97a5"/>
<circle class="zone" data-system="chassis" cx="700" cy="275" r="52" fill="#8a97a5"/>
<text x="75" y="180" text-anchor="middle">التبريد</text>
<text x="175" y="115" text-anchor="middle">سحب الهواء</text>
<text x="205" y="205" text-anchor="middle">المحرك</text>
<text x="245" y="122" text-anchor="middle">الإشعال</text>
<text x="350" y="122" text-anchor="middle">الكهرباء</text>
<text x="375" y="212" text-anchor="middle">القير</text>
<text x="590" y="135" text-anchor="middle">الجسم والسلامة</text>
<text x="560" y="192" text-anchor="middle">الشبكة</text>
<text x="745" y="238" text-anchor="middle">الوقود</text>
<text x="440" y="307" text-anchor="middle">العادم والانبعاثات</text>
<text x="210" y="280" text-anchor="middle">الفرامل</text>
<text x="700" y="280" text-anchor="middle">ABS</text>
</svg></div>
<div id="exploreOut"></div>
</div>
</section>

<section id="tab-dash" class="tab">
<div class="panel">
<h2>لوحة الأكواد</h2>
<p>توزيع الأكواد على الأنظمة ومستويات الخطورة، ومستكشف عائلات الأكواد: اضغط عائلة لتصفية البحث بها.</p>
<h3>حسب النظام</h3><div id="dashSystems"></div>
<h3>حسب الخطورة</h3><div id="dashSeverity"></div>
<h3>عائلات الأكواد</h3><div id="dashFamilies"></div>
</div>
</section>


<section id="tab-learn" class="tab">
<div class="panel">
<h2>مسار تعلم لطلاب SJAHI والفنيين</h2>
<p>دروس مرتبة من الأساس إلى التشخيص العملي: كل درس يربط دليلا عربيا وأكوادا للتجربة ونقطة اختبار. علّم الدرس منجزا عند إتمامه؛ تقدمك يحفظ على جهازك فقط.</p>
<div class="progress" role="progressbar" aria-label="تقدم المسار" aria-valuemin="0" aria-valuemax="100" id="learnBarWrap"><i id="learnBar" style="width:0%"></i></div>
<p id="learnProgress"></p>
<div id="lessonList"></div>
<div id="lessonQuizBox"></div>
<h3>ملخص إتمام الدراسة الذاتية</h3>
<p>عند اجتياز اختبارات الدروس يمكنك طباعة ملخص إتمام. هذا ملخص دراسة ذاتية من هذا الموقع، وليس شهادة رسمية ولا اعتمادا من أي جهة.</p>
<div class="controls"><input id="certName" placeholder="اسمك كما تريده في الملخص (اختياري)" aria-label="الاسم في الملخص">
<button class="btn" id="certBtn" type="button">طباعة ملخص الإتمام</button></div>
<div id="certOut"></div>
</div>
</section>

<section id="tab-tree" class="tab">
<div class="panel">
<h2>شجرة تشخيص تفاعلية</h2>
<p class="warn"><strong>إرشاد لا تشخيص نهائي:</strong> أجب خطوة بخطوة لتصل إلى أسلم فحص تالٍ. توقف فورا عند أي تحذير سلامة، واقرأ الأكواد الفعلية قبل استبدال أي قطعة.</p>
<div id="treeChips"></div>
<div id="treeBox"></div>
<h3>جلسات تشخيص محفوظة على جهازك</h3>
<div id="sessionList"></div>
</div>
</section>

<section id="tab-job" class="tab">
<div class="panel">
<h2>بطاقة عمل ورشة قابلة للطباعة</h2>
<p>املأ بيانات المركبة والشكوى والأكواد والفحوصات المنفذة، ثم اطبع بطاقة عربية نظيفة للملف أو العميل. رقم الهيكل VIN اختياري ويُخفى جزئيا في الطباعة؛ لا تشاركه كاملا علنا.</p>
<div class="job-grid">
<label>المركبة (الموديل/السنة) <input id="jobVehicle" placeholder="مثال: كامري 2019"></label>
<label>رقم الهيكل VIN (اختياري) <input id="jobVin" dir="ltr" placeholder="اختياري"></label>
<label>شكوى العميل <input id="jobComplaint" placeholder="مثال: تقطيع عند الوقوف"></label>
<label>الأكواد المقروءة <input id="jobCodes" dir="ltr" placeholder="P0300 P0171"></label>
<label>فحوصات منفذة <input id="jobChecks" placeholder="مثال: فحص شمعات، قياس ضغط وقود"></label>
<label>النتيجة / التوصية <input id="jobResult" placeholder="مثال: استبدال ملف أسطوانة 2 وإعادة فحص"></label>
<label>اسم الفني <input id="jobTech" placeholder="اختياري"></label>
<label>عداد الكيلومترات <input id="jobOdo" inputmode="numeric" placeholder="اختياري"></label>
</div>
<p><button class="btn" id="printJobBtn" type="button">طباعة بطاقة العمل</button>
<button class="btn ghost" id="jobFromReport" type="button">جلب أكواد تقريري</button></p>
<div id="jobPreview"></div>
</div>
</section>

<section id="tab-teacher" class="tab">
<div class="panel">
<h2>وضع المعلم: اختبار قابل للطباعة</h2>
<p>ولّد اختبار اختيار من متعدد من نظام أو درس، واطبعه للطلاب، ثم اطبع مفتاح الإجابة في صفحة مستقلة لا توزع مع ورقة الأسئلة. بذرة ثابتة تعني نفس الأسئلة كل مرة، فتشاركها مع زميل أو تعيد توليد الاختبار نفسه.</p>
<p class="warn"><strong>تدريب صفي ودراسة ذاتية:</strong> هذا الاختبار مولّد من قاعدة أكواد هذا الموقع، وليس اختبارا رسميا ولا معتمدا من SJAHI أو أي جهة، ولا يغني عن منهج المعلم ودليل الصانع.</p>
<div class="job-grid">
<label>المصدر <select id="examSource"><option value="system">من نظام</option><option value="lesson">من درس في مسار التعلم</option></select></label>
<label>النظام <select id="examSystem"></select></label>
<label>الدرس <select id="examLesson"></select></label>
<label>عدد الأسئلة <input id="examCount" type="number" min="5" max="30" value="10"></label>
<label>بذرة الأسئلة (اختياري) <input id="examSeed" placeholder="مثال: فصل-1"></label>
<label>عنوان الاختبار <input id="examTitle" placeholder="مثال: تدريب أكواد التبريد"></label>
<label>اسم الطالب (يترك فارغا للكتابة) <input id="examName" placeholder="اختياري"></label>
</div>
<p><button class="btn" id="examGen" type="button">ولّد الاختبار</button>
<button class="btn ghost" id="examPrint" type="button">طباعة ورقة الأسئلة</button>
<button class="btn ghost" id="examKeyPrint" type="button">طباعة مفتاح الإجابة (صفحة مستقلة)</button>
<button class="btn ghost" id="examExplainPrint" type="button">طباعة ورقة الشرح</button></p>
<p>الخيارات المشتتة تُرشّح آليا لاستبعاد العناوين شديدة التشابه مع الإجابة حتى لا يكون السؤال غامضا، وورقة الشرح تشرح كل إجابة بسببها وفحصها الأول بعد الاختبار.</p>
<div id="examOut"></div>
</div>
</section>

<section id="tab-cases" class="tab">
<div class="panel">
<h2>مكتبة حالات تشخيص تدريبية</h2>
<p class="warn"><strong>حالات تدريبية توضيحية مخترعة للتعليم، ليست حالات عملاء حقيقية.</strong> اقرأ الشكوى، ثم اكشف الخطوات واحدة واحدة: الأكواد، الفحوصات، السبب الجذري، والدرس. فكّر في خطوتك التالية قبل كشفها.</p>
<div id="caseChips"></div>
<div id="caseBox"></div>
<h3>اختبار الحالة</h3>
<p>ثلاثة أسئلة مرتبطة بهذه الحالة: الأكواد المتوقعة، أسلم فحص أول، والدرس المستفاد. درجة النجاح 70٪.</p>
<p><button class="btn" id="caseQuizBtn" type="button">ابدأ اختبار الحالة</button></p>
<div id="caseQuizBox"></div>
</div>
</section>

<section id="tab-sim" class="tab">
<div class="panel">
<h2>محاكي البيانات الحية مع حقن أعطال</h2>
<p class="warn"><strong>محاكاة تعليمية بقيم نموذجية، ليست اتصالا حقيقيا بالمركبة.</strong> اختر سيناريو عطل وراقب كيف تتغير سرعة المحرك وحرارة سائل التبريد وتدفق الهواء وتصحيح الوقود، ثم قارنها بالسليم لتتعلم قراءة البيانات الحية قبل لمس أي قطعة.</p>
<div class="controls"><select id="simScenario" aria-label="سيناريو المحاكاة"></select>
<button class="btn" id="simStart" type="button">تشغيل المحاكاة</button>
<button class="btn ghost" id="simStop" type="button">إيقاف</button>
<button class="btn ghost" id="simSnapJob" type="button">لقطة إطار مجمد إلى بطاقة العمل</button>
<button class="btn ghost" id="simSnapReport" type="button">لقطة إطار مجمد إلى التقرير</button></div>
<div id="simSnapOut"></div>
<div id="simGauges" class="sim-gauges" aria-live="polite"></div>
<div id="simNote"></div>
</div>
</section>

<section id="tab-game" class="tab">
<div class="panel">
<h2>خمّن العطل 🎯</h2>
<p>لعبة تدريب: شكوى عميل وقيم بيانات حية من محاكاة تعليمية، وعليك اختيار مجموعة الأكواد الأرجح قبل كشف الإجابة. اختر مستوى الصعوبة: السهل يعرض كل القرائن وتلميح النظام، والمتوسط يخفي المركبة، والصعب يعرض الشكوى فقط ونقاطه أعلى. الوضع المؤقت اختياري: عدّاد تنازلي ومكافأة سرعة، وانتهاء الوقت يحسب إجابة خاطئة. سلسلة الإجابات الصحيحة تضيف مكافأة أيضا. الحالات توضيحية مخترعة للتعليم، والنقاط محلية على جهازك.</p>
<div class="controls"><label>مستوى الصعوبة <select id="guessLevel" aria-label="مستوى صعوبة اللعبة">
<option value="easy">سهل — كل القرائن + تلميح (10 نقاط)</option>
<option value="medium">متوسط — دون مركبة (15 نقطة)</option>
<option value="hard">صعب — الشكوى فقط (25 نقطة)</option></select></label>
<label><input type="checkbox" id="guessTimed"> وضع مؤقت ⏱</label>
<button class="btn" id="guessBtn" type="button">جولة جديدة</button>
<button class="btn ghost" id="guessDailyBtn" type="button">جولة اليوم 📅</button></div>
<p id="guessDailyNote" aria-live="polite">جولة اليوم ببذرة ثابتة من التاريخ: نفس الحالة والخيارات لكل من يفتح الموقع اليوم، بمستوى متوسط، ومحاولة واحدة محسوبة في اليوم.</p>
<p id="guessTimer" aria-live="polite"></p>
<p id="guessShareRow"></p>
<div id="guessBox"></div>
</div>
</section>

<section id="tab-garage" class="tab">
<div class="panel">
<h2>كراجي 🏆 — نقاط وشارات الدراسة</h2>
<p>نقاط خبرة وشارات من مذاكرتك: دروس منجزة، إجابات صحيحة، بطاقات عرفتها، سلسلة تحدي اليوم، وجلسات تشخيص محفوظة. كل شيء محلي على جهازك فقط؛ لا حساب ولا خادم.</p>
<div id="garageOut"></div>
<h3>قاعة المشاهير 🌟</h3>
<p>لوحة واحدة تجمع إنجازاتك المحلية: الشارات والمستوى، أبطال الأسابيع وترتيب الموسم، وسلاسل جولة اليوم وتحدي الدراسة. محلية على هذا الجهاز فقط، ليست ترتيبا عالميا.</p>
<div id="hallOut"></div>
<p><button class="btn ghost" id="hallShareBtn" type="button">مشاركة قاعة المشاهير 🌟</button>
<button class="btn" id="hallPosterBtn" type="button">طباعة ملصق قاعة المشاهير 🖨️</button></p>
<p id="hallMsg" aria-live="polite"></p>
<h3>جدار الإنجازات 🧱</h3>
<p>بلاطات إنجازك المحلية في جدار واحد: الشارات المكتسبة والمقفلة، ألقاب الأسابيع، صدارة الموسم، وسلاسل الأيام. شارك جدارك مع زملائك؛ محلي على هذا الجهاز فقط، لا ترتيب عالمي.</p>
<div id="wallOut"></div>
<p><button class="btn ghost" id="wallShareBtn" type="button">مشاركة جدار الإنجازات 🧱</button>
<button class="btn" id="wallPosterBtn" type="button">طباعة ملصق الإنجازات 🖨️</button>
<button class="btn ghost" id="wallExportBtn" type="button">تصدير تقدم الجدار JSON ⬇️</button>
<button class="btn ghost" id="wallImportBtn" type="button">استيراد تقدم الجدار JSON ⬆️</button>
<input id="wallImportFile" type="file" accept="application/json,.json" hidden>
<button class="btn ghost" id="wallCompareShareBtn" type="button" hidden>مشاركة مقارنة الجدارين ⚖️</button>
<button class="btn" id="wallComparePosterBtn" type="button" hidden>طباعة ملصق مقارنة الجدارين 🖨️</button>
<button class="btn ghost" id="wallHistoryBtn" type="button">سجل مقارنات الجدارين 🗂️</button>
<button class="btn ghost" id="wallHistoryShareBtn" type="button">مشاركة سجل المقارنات 🗂️</button>
<button class="btn ghost" id="wallHistoryClearBtn" type="button">مسح سجل المقارنات 🗑️</button>
<button class="btn" id="wallHistoryPosterBtn" type="button">طباعة ملصق سجل المقارنات 🖨️</button>
<button class="btn ghost" id="wallHistoryStreakBtn" type="button">أطول سلسلة تقدم 🔥</button>
<button class="btn ghost" id="wallHistoryStreakShareBtn" type="button">مشاركة سلسلة التقدم 🔥</button>
<button class="btn" id="wallHistoryStreakPosterBtn" type="button">طباعة ملصق سلسلة التقدم 🖨️</button>
<button class="btn ghost" id="wallHistoryStreakMilestonesBtn" type="button">معالم سلسلة التقدم 🏅</button>
<button class="btn ghost" id="wallStreakMilestonesShareBtn" type="button">مشاركة معالم السلسلة 🏅</button>
<button class="btn" id="wallStreakMilestonesPosterBtn" type="button">طباعة ملصق معالم السلسلة 🖨️</button>
<button class="btn ghost" id="wallMilestoneCountdownBtn" type="button">العد التنازلي للمعلم القادم ⏳</button>
<button class="btn ghost" id="wallMilestoneCountdownShareBtn" type="button">مشاركة العد التنازلي ⏳</button>
<button class="btn" id="wallMilestoneCountdownPosterBtn" type="button">طباعة ملصق العد التنازلي 🖨️</button>
<button class="btn ghost" id="wallMilestoneDatesBtn" type="button">تواريخ تحقيق المعالم 📅</button>
<button class="btn ghost" id="wallMilestoneDatesShareBtn" type="button">مشاركة تواريخ المعالم 📅</button>
<button class="btn" id="wallMilestoneDatesPosterBtn" type="button">طباعة ملصق تواريخ المعالم 🖨️</button>
<button class="btn ghost" id="wallMilestoneDatesExportBtn" type="button">تصدير تواريخ المعالم JSON ⬇️</button>
<button class="btn ghost" id="wallMilestoneDatesImportBtn" type="button">استيراد تواريخ معالم زميل JSON ⬆️</button>
<input id="wallMilestoneDatesImportFile" type="file" accept="application/json,.json" hidden>
<button class="btn ghost" id="wallMilestoneDatesCompareShareBtn" type="button">مشاركة مقارنة تواريخ المعالم 📅</button>
<button class="btn" id="wallMilestoneDatesComparePosterBtn" type="button">طباعة ملصق مقارنة تواريخ المعالم 🖨️</button>
<button class="btn ghost" id="wallMilestoneDatesHistoryBtn" type="button">سجل مقارنات تواريخ المعالم 🗂️</button>
<button class="btn ghost" id="wallMilestoneDatesHistoryShareBtn" type="button">مشاركة سجل مقارنات التواريخ 🗂️</button>
<button class="btn ghost" id="wallMilestoneDatesHistoryClearBtn" type="button">مسح سجل مقارنات التواريخ 🗑️</button>
<button class="btn" id="wallMilestoneDatesHistoryPosterBtn" type="button">طباعة ملصق سجل مقارنات التواريخ 🖨️</button>
<button class="btn ghost" id="wallMilestoneDatesHistoryStreakBtn" type="button">أطول سلسلة أسبقية بالتواريخ 🔥</button>
<button class="btn ghost" id="wallMilestoneDatesHistoryStreakShareBtn" type="button">مشاركة سلسلة الأسبقية بالتواريخ 🔥</button>
<button class="btn" id="wallMilestoneDatesHistoryStreakPosterBtn" type="button">طباعة ملصق سلسلة الأسبقية بالتواريخ 🖨️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesBtn" type="button">معالم سلسلة الأسبقية بالتواريخ 🏅</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesShareBtn" type="button">مشاركة معالم سلسلة الأسبقية بالتواريخ 🏅</button>
<button class="btn" id="wallMilestoneDatesStreakMilestonesPosterBtn" type="button">طباعة ملصق معالم سلسلة الأسبقية بالتواريخ 🖨️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesExportBtn" type="button">تصدير معالم سلسلة الأسبقية JSON ⬇️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesImportBtn" type="button">استيراد معالم سلسلة أسبقية زميل JSON ⬆️</button>
<input id="wallMilestoneDatesStreakMilestonesImportFile" type="file" accept="application/json,.json" hidden>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareShareBtn" type="button">مشاركة مقارنة معالم سلسلة الأسبقية 🏅</button>
<button class="btn" id="wallMilestoneDatesStreakMilestonesComparePosterBtn" type="button">طباعة ملصق مقارنة معالم سلسلة الأسبقية 🖨️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareHistoryBtn" type="button">سجل مقارنات معالم سلسلة الأسبقية 🗂️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareHistoryShareBtn" type="button">مشاركة سجل مقارنات معالم السلسلة 🗂️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareHistoryClearBtn" type="button">مسح سجل مقارنات معالم السلسلة 🗑️</button>
<button class="btn" id="wallMilestoneDatesStreakMilestonesCompareHistoryPosterBtn" type="button">طباعة ملصق سجل مقارنات معالم السلسلة 🖨️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakBtn" type="button">أطول سلسلة تقدم بمعالم السلسلة 🔥</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakShareBtn" type="button">مشاركة سلسلة تقدم معالم السلسلة 🔥</button>
<button class="btn" id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakPosterBtn" type="button">طباعة ملصق سلسلة تقدم معالم السلسلة 🖨️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesBtn" type="button">معالم سلسلة تقدم معالم السلسلة 🏅</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesShareBtn" type="button">مشاركة معالم سلسلة تقدم معالم السلسلة 🏅</button>
<button class="btn" id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesPosterBtn" type="button">طباعة ملصق معالم سلسلة تقدم معالم السلسلة 🖨️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesExportBtn" type="button">تصدير معالم سلسلة تقدم معالم السلسلة JSON ⬇️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesImportBtn" type="button">استيراد معالم سلسلة تقدم زميل JSON ⬆️</button>
<button class="btn ghost" id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareShareBtn" type="button">مشاركة مقارنة معالم سلسلة تقدم معالم السلسلة 🏅</button>
<button class="btn" id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesComparePosterBtn" type="button">طباعة ملصق مقارنة معالم سلسلة تقدم معالم السلسلة 🖨️</button>
<input id="wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesImportFile" type="file" accept="application/json,.json" hidden></p>
<p id="wallMsg" aria-live="polite" style="white-space:pre-line"></p>
<h3>تحدي الأسبوع</h3>
<div id="weeklyOut"></div>
<h3>لوحة الشرف المحلية</h3>
<p class="warn">لوحة محلية على هذا الجهاز فقط، ليست ترتيبا عالميا ولا تقارن بطلاب آخرين. سجّل اسمك ونقاطك الحالية للمتابعة الشخصية.</p>
<div class="controls"><input id="playerName" placeholder="اسمك أو لقبك في الكراج" aria-label="اسم اللاعب">
<button class="btn" id="boardBtn" type="button">سجّل نقاطي محليا</button></div>
<div id="boardOut"></div>
<h3>ملصق وبطاقة مشاركة للطباعة 🖨️</h3>
<p>اطبع ملصقا عربيا تعرّف به زملاءك بالمشروع (للوحة المعهد أو الورشة) أو انسخ نص مشاركة جاهزا. النقشة المربعة على الملصق زخرفية فقط وليست رمز QR ولا تُمسح؛ الرابط مكتوب نصا واضحا تحتها.</p>
<p><button class="btn" id="posterBtn" type="button">طباعة الملصق</button>
<button class="btn ghost" id="posterDailyBtn" type="button">طباعة ملصق كود اليوم 📅</button>
<button class="btn ghost" id="posterCopyBtn" type="button">نسخ نص المشاركة</button>
<button class="btn ghost" id="posterDailyCopyBtn" type="button">نسخ مشاركة كود اليوم</button>
<button class="btn ghost" id="posterWeekBtn" type="button">طباعة ملصق أكواد الأسبوع 🗓️</button>
<button class="btn ghost" id="posterWeekCopyBtn" type="button">نسخ مشاركة أكواد الأسبوع</button>
<button class="btn ghost" id="posterMonthBtn" type="button">طباعة تقويم أكواد الشهر 📆</button>
<button class="btn ghost" id="posterMonthCopyBtn" type="button">نسخ مشاركة تقويم الشهر</button>
<button class="btn ghost" id="posterYearBtn" type="button">طباعة تقويم أكواد السنة 🗓️</button>
<button class="btn ghost" id="posterYearCopyBtn" type="button">نسخ مشاركة تقويم السنة</button></p>
<p>ملصق كود اليوم نسخة يومية من الملصق تحمل كود اليوم نفسه عند كل من يفتح الموقع (ببذرة التاريخ): معناه ونظامه وأول فحص آمن له، مناسب للوحة المعهد كل صباح. وملصق أكواد الأسبوع أرشيف أسبوعي يجمع أكواد الأيام السبعة (الاثنين إلى الأحد) في ورقة واحدة للوحة أو دفتر المذاكرة، وتقويم أكواد الشهر يجمع كود كل يوم من أيام الشهر الحالي في ملصق تقويم واحد، وتقويم أكواد السنة يجمع أكواد أيام السنة كلها شهرا شهرا في ملصق واحد للمذاكرة طوال العام.</p>
<p id="posterMsg" aria-live="polite"></p>
<h3>نسخة احتياطية من تقدمي</h3>
<p>صدّر تقدمك المحلي (مفضلة، دروس، اختبارات، بطاقات التكرار المتباعد، جلسات، نقاط) إلى ملف JSON تنقله لجوال آخر أو تحفظه قبل مسح بيانات المتصفح. لا يرسل أي شيء لأي خادم؛ الملف يبقى عندك.</p>
<p><button class="btn" id="exportBtn" type="button">تصدير تقدمي JSON</button>
<label class="btn ghost" for="importFile">استيراد من ملف</label>
<input id="importFile" type="file" accept="application/json,.json" hidden>
<button class="btn ghost" id="resetBtn" type="button">تصفير كل تقدمي</button></p>
<textarea id="backupText" rows="4" placeholder="أو الصق هنا نسخة JSON سبق تصديرها ثم اضغط استيراد من النص" style="direction:ltr;text-align:left"></textarea>
<p><button class="btn ghost" id="importTextBtn" type="button">استيراد من النص</button></p>
<p id="backupMsg" aria-live="polite"></p>
<p class="warn">الاستيراد يستبدل تقدمك الحالي على هذا الجهاز بعد تأكيدك، والتصفير يحذفه نهائيا. صدّر نسخة أولا إن كنت مترددا.</p>
</div>
</section>

<section id="tab-glossary" class="tab">
<div class="panel">
<h2>مسرد مصطلحات التشخيص بالعربية</h2>
<p>ابحث بمصطلح إنجليزي يظهر في جهاز الفحص مثل MAF أو STFT، أو بكلمة عربية. في صفحة أي كود اضغط شريحة مصطلح للانتقال إلى شرحه هنا.</p>
<div class="controls"><input id="glossQ" type="search" placeholder="مثال: MAF أو تصحيح الوقود أو حساس الكرنك" aria-label="بحث في المسرد"></div>
<div id="glossOut"></div>
</div>
</section>

<section id="tab-report" class="tab">
<div class="panel">
<h2>تقريري التشخيصي</h2>
<p>الأكواد التي أضفتها من صفحات التفاصيل. اطبع تقريرا عربيا نظيفا أو احفظه PDF من نافذة الطباعة.</p>
<div id="reportList"></div>
<p><button class="btn" id="printBtn" type="button">طباعة التقرير</button>
<button class="btn ghost" id="reportClear" type="button">تفريغ التقرير</button></p>
</div>
</section>

<footer>
<p><strong>تنبيه:</strong> هذه المعلومات تعليمية عامة عن الأكواد القياسية، ولا تغني عن دليل الصيانة الرسمي للصانع وإجراءات السلامة المعتمدة. الكود يحدد الدائرة أو النظام المشتبه به، ولا يعني تلقائيا أن القطعة المذكورة تالفة.</p>
<p>مشروع مفتوح المصدر برخصة MIT — <a href="https://github.com/AnasA707/obd-arabic">github.com/AnasA707/obd-arabic</a></p>
</footer>
</main>
<section id="printReport" aria-hidden="true"></section>
<script>
"use strict";
const DATA = __DATA__;
const CHECKLISTS = __CHECKLISTS__;
const SYSTEMS = __SYSTEMS__;
const SEVERITY = __SEVERITY__;
// __PURE_START__
function norm(s) {
  return String(s).toLowerCase().replace(/[ً-ٟ]/g, "")
    .replace(/[إأآ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي").trim();
}
function esc(s) {
  return String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}
const SYMPTOMS = [
 {id:"hard-start", label:"صعوبة تشغيل / لا يعمل", prefixes:["P033","P034","P023","P056","P062"],
  checks:["قياس جهد البطارية أثناء التدوير وفحص الأطراف والأرضي","التأكد من سماع مضخة الوقود وقياس ضغطه","مراقبة إشارة RPM أثناء التدوير: صفر يعني اشتباه حساس كرنك"]},
 {id:"shake", label:"اهتزاز / تقطيع المحرك", prefixes:["P030","P031","P035","P036","P017"],
  checks:["اقرأ الأكواد وحدد الأسطوانة من عدادات الاختلال قبل أي استبدال","افحص الشمعات والملفات وبدّل ملفا مشتبها به مع أسطوانة أخرى للتجربة","وميض لمبة فحص المحرك: خفف الحمل وتوقف بأمان لحماية المحول الحفاز"]},
 {id:"overheat", label:"ارتفاع حرارة المحرك", prefixes:["P011","P012","P021","P048","P069","P218"],
  checks:["توقف بأمان ولا تفتح غطاء الرديتر والمحرك ساخن أبدا","بعد البرود التام افحص مستوى سائل التبريد والتسربات","تأكد من عمل المروحة والثرموستات وراقب منحنى الحرارة"]},
 {id:"fuel", label:"استهلاك وقود مرتفع", prefixes:["P017","P010","P011","P0128","P044"],
  checks:["راقب تصحيحات الوقود STFT/LTFT عند الخمول والحمل","افحص ضغط الإطارات وفلتر الهواء وتسربات السحب","تأكد أن المحرك يصل لحرارة التشغيل؛ ثرموستات عالق مفتوحا يرفع الاستهلاك"]},
 {id:"slip", label:"انزلاق / نتعة القير", prefixes:["P07","P08","P17","P27"],
  checks:["افحص مستوى وحالة زيت القير حسب إجراء الصانع ودرجة حرارته","اقرأ أكواد القير والمحرك معا؛ عطل محرك قد يسبب نتعة","لا تمسح الأكواد قبل تسجيل الإطار المجمد"]},
 {id:"lights", label:"لمبات تحذير (ABS / وسائد / ثبات)", prefixes:["C0","B0","U0"],
  checks:["اقرأ أكواد الوحدة المعنية بجهاز يدعمها؛ قارئ محرك فقط لا يكفي","افحص جهد البطارية والفيوزات أولا","أكواد الوسائد الهوائية: لا تقس دوائر النشر بملتيميتر، وأوكلها لفني مؤهل"]},
 {id:"power", label:"ضعف عزم / خنقة", prefixes:["P010","P029","P040","P042","P001"],
  checks:["قارن قراءة MAF/MAP المتوقعة مع الفعلية تحت الحمل","افحص فلتر الهواء والعادم المسدود وتسربات الشحن إن وجد توربو","راجع تصحيحات الوقود وضغط الوقود تحت الحمل"]},
 {id:"stall", label:"ينطفئ عند الوقوف", prefixes:["P050","P010","P033","P040","P017"],
  checks:["افحص تسربات هواء السحب واتساخ بوابة الخانق","راقب RPM وتصحيح الوقود لحظة الانطفاء إن أمكن بأمان","افحص صمام EGR العالق مفتوحا عند الخمول"]}
];
function symptomResult(ids) {
  const chosen = SYMPTOMS.filter(s => ids.includes(s.id));
  const prefixes = [...new Set(chosen.flatMap(s => s.prefixes))];
  const sevRank = {critical:0, high:1, medium:2, low:3};
  const codes = DATA.filter(r => prefixes.some(p => r.code.startsWith(p)))
    .sort((a,b) => (sevRank[a.severity]-sevRank[b.severity]) || a.code.localeCompare(b.code))
    .slice(0, 24);
  const checks = [...new Set(chosen.flatMap(s => s.checks))];
  return {codes, checks};
}
function multiHints(codes) {
  const set = new Set(codes), hints = [];
  const has = (...cs) => cs.some(c => set.has(c));
  const anyPrefix = p => codes.some(c => c.startsWith(p));
  if (has("P0171") && has("P0174")) hints.push("خليط فقير في الضفتين معا: ابحث عن سبب مشترك أولا — تسرب هواء بعد حساس MAF، قراءة MAF منخفضة، أو ضغط وقود ضعيف — قبل حساسات أكسجين منفردة.");
  if (has("P0172") && has("P0175")) hints.push("خليط غني في الضفتين معا: ضغط وقود مرتفع، منظم ضغط، أو قراءة MAF مبالغ فيها أرجح من بخاخين منفردين.");
  if (anyPrefix("P030") && (has("P0171","P0174"))) hints.push("اختلال احتراق مع خليط فقير: أصلح سبب الفقر أولا؛ الخليط الفقير نفسه يسبب اختلالا، وقد يختفي كود الاختلال بعده.");
  if (anyPrefix("P030") && has("P0420","P0430")) hints.push("اختلال احتراق مع كفاءة محول منخفضة: أصلح الاختلال أولا، فهو يجهد المحول وقد يتلف أي محول جديد.");
  if (codes.filter(c => c.startsWith("U0")).length >= 2) hints.push("أكواد شبكة متعددة: افحص جهد البطارية والأرضيات والمقاومات الطرفية لشبكة CAN قبل استبدال أي وحدة تحكم.");
  if (codes.some(c => /^P0[0-9]/.test(c)) && codes.some(c => c.startsWith("C0"))) hints.push("أكواد محرك مع أكواد هيكل/فرامل: بعض أنظمة الثبات تتعطل تبعا لعطل المحرك؛ أصلح كود المحرك أولا ثم أعد الفحص.");
  if (has("P0128") && (has("P0171","P0172","P0174","P0175"))) hints.push("حرارة منخفضة مع انحراف خليط: محرك لا يسخن يبقى في إثراء بارد؛ عالج الثرموستات/الحساس قبل مطاردة الخليط.");
  if (codes.filter(c => c.startsWith("P044") || c.startsWith("P045")).length >= 2) hints.push("أكواد EVAP متعددة: غطاء الوقود والخراطيم وصمام التهوية قبل علبة الفحم.");
  if (!hints.length && codes.length >= 2) hints.push("لا قاعدة مشتركة معروفة لهذه المجموعة: عالج الكود الأعلى خطورة أو الأقدم ظهورا أولا، ثم امسح وأعد الفحص لترى ما يعود.");
  return hints;
}
const PID_DECODE = {
 "04":[1,"حمل المحرك المحسوب",v=>v[0]*100/255,"%"],
 "05":[1,"حرارة سائل التبريد",v=>v[0]-40,"°C"],
 "06":[1,"تصحيح وقود قصير ضفة 1 STFT",v=>(v[0]-128)*100/128,"%"],
 "07":[1,"تصحيح وقود طويل ضفة 1 LTFT",v=>(v[0]-128)*100/128,"%"],
 "08":[1,"تصحيح وقود قصير ضفة 2 STFT",v=>(v[0]-128)*100/128,"%"],
 "09":[1,"تصحيح وقود طويل ضفة 2 LTFT",v=>(v[0]-128)*100/128,"%"],
 "0A":[1,"ضغط الوقود",v=>v[0]*3,"kPa"],
 "0B":[1,"ضغط مجمع السحب MAP",v=>v[0],"kPa"],
 "0C":[2,"سرعة دوران المحرك RPM",v=>(v[0]*256+v[1])/4,"rpm"],
 "0D":[1,"سرعة المركبة",v=>v[0],"km/h"],
 "0E":[1,"تقدم توقيت الإشعال",v=>v[0]/2-64,"°"],
 "0F":[1,"حرارة هواء السحب",v=>v[0]-40,"°C"],
 "10":[2,"تدفق كتلة الهواء MAF",v=>(v[0]*256+v[1])/100,"g/s"],
 "11":[1,"وضع الخانق",v=>v[0]*100/255,"%"],
 "2F":[1,"مستوى الوقود",v=>v[0]*100/255,"%"],
 "33":[1,"الضغط الجوي",v=>v[0],"kPa"],
 "42":[2,"جهد وحدة التحكم",v=>(v[0]*256+v[1])/1000,"V"],
 "46":[1,"حرارة الهواء المحيط",v=>v[0]-40,"°C"],
 "5C":[1,"حرارة زيت المحرك",v=>v[0]-40,"°C"]
};
function dtcFromBytes(a, b) {
  const letter = "PCBU"[a >> 6];
  return letter + ((a >> 4) & 3) + (a & 15).toString(16).toUpperCase() +
    (b >> 4).toString(16).toUpperCase() + (b & 15).toString(16).toUpperCase();
}
function hexBytes(line) {
  const clean = line.replace(/>/g, " ").trim().toUpperCase();
  if (!clean || /SEARCHING|NO DATA|ERROR|STOPPED|UNABLE|BUS INIT/.test(clean)) return null;
  let toks = clean.split(/\s+/);
  if (/^[0-9A-F]{3}$/.test(toks[0])) toks = toks.slice(1); // CAN header 7E8
  if (toks.length === 1 && /^[0-9A-F]+$/.test(toks[0]) && toks[0].length % 2 === 0)
    toks = toks[0].match(/../g);
  if (!toks.every(t => /^[0-9A-F]{2}$/.test(t))) return null;
  let bytes = toks.map(t => parseInt(t, 16));
  if (bytes.length > 1 && bytes[1] === bytes.length - 2 &&
      [0x41,0x42,0x43,0x46,0x47,0x49,0x4A].includes(bytes[2])) bytes = bytes.slice(2);
  else if (bytes[0] === 0x10) bytes = bytes.slice(2);
  else if (bytes[0] >= 0x21 && bytes[0] <= 0x2F) bytes = bytes.slice(1);
  return bytes;
}
function decodeElm(text) {
  const out = {dtcs:{}, pids:[], mode06:[], calIds:[], cvns:[], vin:"", unparsed:[]};
  const vinBytes = [];
  for (const line of String(text).split(/\r?\n/)) {
    const b = hexBytes(line);
    if (!b || !b.length) continue;
    const mode = b[0];
    if ([0x43,0x47,0x4A].includes(mode)) {
      let i = 1;
      if (b.length % 2 === 0 && b[1] !== undefined && (b.length - 2) / 2 === b[1]) i = 2;
      const label = {0x43:"مؤكدة Mode 03",0x47:"معلقة Mode 07",0x4A:"دائمة Mode 0A"}[mode];
      out.dtcs[label] = out.dtcs[label] || [];
      for (; i + 1 < b.length; i += 2) {
        if (b[i] === 0 && b[i+1] === 0) continue;
        const code = dtcFromBytes(b[i], b[i+1]);
        if (!out.dtcs[label].includes(code)) out.dtcs[label].push(code);
      }
    } else if (mode === 0x41 && b.length >= 3) {
      const pid = b[1].toString(16).toUpperCase().padStart(2, "0");
      const spec = PID_DECODE[pid];
      if (spec && b.length >= 2 + spec[0]) {
        const value = Math.round(spec[2](b.slice(2, 2 + spec[0])) * 100) / 100;
        out.pids.push({pid, name: spec[1], value, unit: spec[3]});
      } else if (pid === "01" && b.length >= 6) {
        out.pids.push({pid, name: "جاهزية المراقبات: أكواد مخزنة " + (b[2] & 0x7F) +
          ((b[2] & 0x80) ? "، لمبة فحص المحرك مضيئة" : "، اللمبة مطفأة"),
          value: "", unit: ""});
      } else out.unparsed.push(line.trim());
    } else if (mode === 0x46) {
      const p = b.slice(1);
      if (p.length === 6 && [0,0x20,0x40,0x60,0x80,0xA0,0xC0,0xE0].includes(p[0])) {
        const mids = [];
        for (let i = 0; i < 32; i++)
          if (p[1 + (i >> 3)] & (0x80 >> (i % 8)))
            mids.push((p[0] + i + 1).toString(16).toUpperCase().padStart(2, "0"));
        out.mode06.push({text: "مراقبات مدعومة MID: " + mids.join(", ")});
      } else if (p.length % 9 === 0 && p.length >= 9) {
        for (let i = 0; i < p.length; i += 9) {
          const u16 = j => p[i+j] * 256 + p[i+j+1];
          const val = u16(3), mn = u16(5), mx = u16(7);
          const notRun = val === 0 && mn === 0 && mx === 0;
          out.mode06.push({text: "MID " + p[i].toString(16).toUpperCase().padStart(2,"0") +
            " TID " + p[i+1].toString(16).toUpperCase().padStart(2,"0") +
            " UASID " + p[i+2].toString(16).toUpperCase().padStart(2,"0") +
            ": قيمة خام " + val + "، حد أدنى " + mn + "، حد أقصى " + mx + " — " +
            (notRun ? "لم يكتمل الاختبار بعد" : (val >= mn && val <= mx ? "ناجح" : "راسب"))});
        }
      } else out.unparsed.push(line.trim());
    } else if (mode === 0x49 && b.length >= 3) {
      if (b[1] === 0x02) vinBytes.push(...b.slice(3));
      else if (b[1] === 0x04) {
        const id = String.fromCharCode(...b.slice(3).filter(x => x >= 32 && x < 127)).trim();
        if (id && !out.calIds.includes(id)) out.calIds.push(id);
      } else if (b[1] === 0x06) {
        for (let i = 3; i + 3 < b.length; i += 4) {
          const cvn = b.slice(i, i + 4).map(x => x.toString(16).toUpperCase().padStart(2, "0")).join("");
          if (!out.cvns.includes(cvn)) out.cvns.push(cvn);
        }
      }
    } else if (![0x41,0x42].includes(mode)) out.unparsed.push(line.trim());
  }
  const vin = String.fromCharCode(...vinBytes.filter(x => x >= 32 && x < 127)).trim();
  if (vin) out.vin = vin.slice(0, 3) + "…" + vin.slice(-4);
  return out;
}
function makeQuiz(rand) {
  rand = rand || Math.random;
  const rec = DATA[Math.floor(rand() * DATA.length)];
  const types = ["meaning", "check", "cause"];
  const type = types[Math.floor(rand() * types.length)];
  const answer = type === "meaning" ? rec.title_ar :
    type === "check" ? rec.suggested_first_checks[0] : rec.common_causes[0];
  const options = [answer];
  let guard = 0;
  while (options.length < 4 && guard++ < 200) {
    const other = DATA[Math.floor(rand() * DATA.length)];
    const cand = type === "meaning" ? other.title_ar :
      type === "check" ? other.suggested_first_checks[0] : other.common_causes[0];
    if (cand && !options.includes(cand)) options.push(cand);
  }
  for (let i = options.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [options[i], options[j]] = [options[j], options[i]];
  }
  const question = type === "meaning" ? "ما معنى الكود " + rec.code + "؟" :
    type === "check" ? "ما أول فحص مقترح للكود " + rec.code + " (" + rec.title_ar + ")؟" :
    "ما سبب شائع للكود " + rec.code + " (" + rec.title_ar + ")؟";
  return {code: rec.code, type, question, options, answer};
}
function dashboardCounts() {
  const systems = {}, severity = {}, families = {};
  for (const r of DATA) {
    systems[r.system] = (systems[r.system] || 0) + 1;
    severity[r.severity] = (severity[r.severity] || 0) + 1;
    const fam = r.code.slice(0, 3);
    families[fam] = (families[fam] || 0) + 1;
  }
  return {systems, severity, families};
}

const SYSTEM_GUIDES = {
 engine:"أدلة: تقطيع المحرك، عدم التشغيل، قوائم فحص الإطار المجمد",
 cooling:"أدلة: ارتفاع الحرارة والتبريد، قوائم فحص P0128",
 transmission:"أدلة: تبديلات القير وانزلاقه",
 chassis:"أدلة: ABS والفرامل",
 emissions:"أدلة: EVAP، الخليط الفقير/الغني، Mode 06",
 electrical:"أدلة: التشغيل والشحن، جاهزية المراقبات",
 fuel_system:"أدلة: الخليط الفقير/الغني، EVAP",
 air_intake:"أدلة: ضعف العزم وتسربات السحب في معالج الأعراض",
 ignition:"أدلة: تقطيع المحرك وعدم التشغيل",
 body:"تنبيه سلامة: أكواد SRS لفني مؤهل فقط، لا تقس دوائر النشر بملتيميتر",
 network:"أدلة: ELM327، وافحص البطارية والأرضي قبل إدانة الوحدات"
};
function codeOfDay(dateStr) {
  let h = 2166136261;
  for (const ch of String(dateStr)) { h ^= ch.codePointAt(0); h = Math.imul(h, 16777619); }
  return DATA[Math.abs(h) % DATA.length];
}
function compareCodes(a, b) {
  const ra = DATA.find(r => r.code === a), rb = DATA.find(r => r.code === b);
  if (!ra || !rb) return null;
  const sharedCauses = ra.common_causes.filter(c => rb.common_causes.includes(c));
  return {a: ra, b: rb, sameSystem: ra.system === rb.system,
    sameSeverity: ra.severity === rb.severity, sharedCauses,
    hints: multiHints([a, b])};
}
function makeFlashcard(rand) {
  rand = rand || Math.random;
  const rec = DATA[Math.floor(rand() * DATA.length)];
  return {code: rec.code, front: rec.code + " — ما معناه وأول فحص له؟",
    back: rec.title_ar + " | أول فحص: " + rec.suggested_first_checks[0] +
      " | سبب شائع: " + rec.common_causes[0]};
}
function updateStreak(state, todayStr) {
  state = state || {last: "", streak: 0, best: 0};
  if (state.last === todayStr) return state;
  const day = 86400000;
  const prev = state.last ? Date.parse(state.last + "T00:00:00Z") : NaN;
  const today = Date.parse(todayStr + "T00:00:00Z");
  const streak = (today - prev === day) ? state.streak + 1 : 1;
  return {last: todayStr, streak, best: Math.max(state.best || 0, streak)};
}
const DEMO_LINES = ["ATZ","ELM327 v1.5 (demo)","ATI","ELM327 v1.5 (demo)",
 "010C","41 0C 1A F8","0105","41 05 7B","03","43 03 00 01 71 00 00","ATRV","12.6V"];
function demoElmText() { return DEMO_LINES.join("\n"); }
const LESSONS = [
 {id:"basics", title:"أساسيات OBD-II وقراءة الكود", guide:"docs/guides/elm327.md",
  goal:"فهم بنية الكود P/B/C/U والفرق بين المؤكد والمعلق والدائم دون مسح قبل التوثيق.",
  codes:["P0300","U0100","C0035"], checkpoint:"اشرح لماذا لا يعني الكود أن القطعة المذكورة تالفة حتما."},
 {id:"freeze", title:"الإطار المجمد والبيانات الحية", guide:"docs/guides/freeze-frame-pids.md",
  goal:"تسجيل RPM والحرارة وتصحيحات الوقود لحظة العطل وقراءتها معا.",
  codes:["P0171","P0128","P0420"], checkpoint:"فسّر STFT/LTFT موجبا كبيرا عند الخمول مقابل الحمل."},
 {id:"misfire", title:"اختلال الاحتراق والتقطيع", guide:"docs/guides/misfire.md",
  goal:"عزل الأسطوانة وتبديل الملف/الشمعة قبل الحكم على البخاخ أو الانضغاط.",
  codes:["P0300","P0301","P0351"], checkpoint:"لماذا يوقف وميض لمبة فحص المحرك القيادة العنيفة؟"},
 {id:"lean-rich", title:"الخليط الفقير والغني", guide:"docs/guides/lean-rich.md",
  goal:"التمييز بين تسرب هواء وضعف وقود وقراءة MAF خاطئة بتصحيحات الضفتين.",
  codes:["P0171","P0174","P0172"], checkpoint:"ماذا يعني فقر الضفتين معا مقابل ضفة واحدة؟"},
 {id:"cooling", title:"التبريد وارتفاع الحرارة", guide:"docs/guides/cooling.md",
  goal:"فحص الثرموستات والمروحة والحساس بأمان دون فتح نظام ساخن.",
  codes:["P0128","P0117","P0480"], checkpoint:"ما أول إجراء سلامة عند حرارة مرتفعة؟"},
 {id:"nostart", title:"عدم التشغيل والشحن", guide:"docs/guides/no-start.md",
  goal:"ترتيب فحص البطارية والتدوير وإشارة الكرنك وضغط الوقود.",
  codes:["P0335","P0562","P0230"], checkpoint:"ماذا تعني RPM صفر أثناء التدوير؟"},
 {id:"evap", title:"EVAP وتسربات بخار الوقود", guide:"docs/guides/evap.md",
  goal:"البدء بغطاء الوقود والخراطيم قبل علبة الفحم وصماماتها.",
  codes:["P0442","P0455","P0446"], checkpoint:"فرّق بين تسرب صغير وكبير في خطة الفحص."},
 {id:"transmission", title:"القير: انزلاق ونتعة وأكواد ملفات", guide:"docs/guides/transmission-shifting.md",
  goal:"ربط مستوى الزيت وسرعات الدخل/الخرج وأكواد الملفات قبل فتح القير.",
  codes:["P0700","P0750","P0894"], checkpoint:"لماذا تقرأ أكواد المحرك والقير معا؟"},
 {id:"abs-srs", title:"ABS والوسائد: حدود السلامة", guide:"docs/guides/abs-brakes.md",
  goal:"معرفة ما يفحصه الطالب وما يوكل لفني مؤهل، خاصة دوائر نشر SRS.",
  codes:["C0035","B0001","U0121"], checkpoint:"لماذا لا تقاس دائرة نشر الوسادة بملتيميتر عادي؟"},
 {id:"mode06", title:"Mode 06 والجاهزية والفحص الدوري", guide:"docs/guides/mode06.md",
  goal:"قراءة هامش نجاح المراقبات ومعنى لم يكتمل الاختبار وCAL ID/CVN.",
  codes:["P0420","P0440","P0456"], checkpoint:"هل «لم يكتمل» يعني ناجحا؟ ولماذا؟"}
];
function lessonProgress(doneIds) {
  const done = LESSONS.filter(l => (doneIds || []).includes(l.id)).length;
  return {done, total: LESSONS.length,
    percent: LESSONS.length ? Math.round(done * 100 / LESSONS.length) : 0};
}
function toggleLesson(doneIds, id) {
  const set = new Set(doneIds || []);
  if (!LESSONS.some(l => l.id === id)) return [...set];
  set.has(id) ? set.delete(id) : set.add(id);
  return LESSONS.map(l => l.id).filter(x => set.has(x));
}
const TREES = {
 misfire:{title:"تقطيع / اختلال احتراق", start:"flash", nodes:{
  flash:{q:"هل لمبة فحص المحرك تومض؟", options:[{label:"نعم تومض",next:"stop-flash"},{label:"لا، ثابتة أو مطفأة",next:"codes"}]},
  "stop-flash":{result:"توقف عن الحمل العنيف بأمان", safety:"وميض اللمبة يعني اختلالا شديدا قد يتلف المحول الحفاز. خفف السرعة والحمل وتوقف في مكان آمن.",
    checks:["اقرأ الأكواد وعدادات اختلال الأسطوانات","لا تكمل قيادة طويلة قبل إصلاح السبب"], codes:["P0300"]},
  codes:{q:"هل حددت الأسطوانة من الأكواد/العدادات؟", options:[{label:"نعم أسطوانة محددة",next:"swap"},{label:"عشوائي في عدة أسطوانات",next:"shared"}]},
  swap:{result:"اعزل الإشعال عن الوقود والانضغاط", checks:["بدّل ملف الأسطوانة المشتبها به مع أسطوانة سليمة وراقب انتقال الاختلال","افحص الشمعة وقارن لونها بغيرها","إن بقي في مكانه: فحص بخاخ ثم انضغاط الأسطوانة"], codes:["P0301","P0351"]},
  shared:{result:"ابحث عن سبب مشترك أولا", checks:["راقب تصحيحات الوقود: فقر شديد يسبب اختلالا عشوائيا","قس ضغط الوقود وافحص تسربات السحب","راجع توقيت الكام/الكرنك إن صاحبه ضعف عزم"], codes:["P0300","P0171","P0016"]}}},
 lean:{title:"خليط فقير P0171/P0174", start:"both", nodes:{
  both:{q:"هل الفقر في الضفتين معا أم ضفة واحدة؟", options:[{label:"الضفتان معا",next:"shared"},{label:"ضفة واحدة",next:"one"}]},
  shared:{result:"سبب مشترك أرجح", checks:["افحص تسرب هواء بعد MAF وخراطيم التفريغ","قارن قراءة MAF المتوقعة وقس ضغط الوقود تحت الحمل","تحقق من وصول المحرك لحرارة التشغيل"], codes:["P0171","P0174","P0101"]},
  one:{result:"ركز على الضفة المتأثرة", checks:["افحص تسرب عادم قبل حساس أكسجين تلك الضفة","قارن إشارة حساس الضفة بالأخرى","افحص بخاخات/سحب تلك الضفة"], codes:["P0171","P0131"]}}},
 nostart:{title:"لا يعمل / صعوبة تشغيل", start:"crank", nodes:{
  crank:{q:"هل يدور المحرك بالسلف بسرعة طبيعية؟", options:[{label:"لا يدور أو بطيء جدا",next:"battery"},{label:"يدور ولا يشتعل",next:"rpm"}]},
  battery:{result:"ابدأ بالبطارية والتوصيلات", safety:"افحص الأطراف المتأكسدة قبل أي اشتراك، واتبع ترتيب كابلات الاشتراك في الدليل.",
    checks:["قس جهد البطارية ساكنا وأثناء التدوير","افحص الأطراف والأرضي وفيوز السلف","استمع لصوت طقة الريلاي/السلف"], codes:["P0562","P0615"]},
  rpm:{q:"هل تظهر قراءة RPM أثناء التدوير؟", options:[{label:"صفر",next:"ckp"},{label:"تظهر قراءة",next:"fuel-spark"}]},
  ckp:{result:"اشتباه إشارة كرنك/كام", checks:["افحص فيش وأسلاك حساس الكرنك وخلوصه","راقب إشارة الكام والكرنك معا إن توفر أوسيلوسكوب","لا تستبدل وحدة التحكم قبل إثبات الإشارة"], codes:["P0335","P0340"]},
  "fuel-spark":{result:"وقود أو إشعال أو انضغاط", checks:["اسمع مضخة الوقود وقس ضغطه بأدوات آمنة","اختبر شرارة بفاحص مخصص لا بسلك مكشوف","راجع مانع التشغيل/المفتاح وأكواد الشبكة"], codes:["P0230","P0350","U0100"]}}},
 overheat:{title:"ارتفاع حرارة المحرك", start:"hot", nodes:{
  hot:{q:"هل مؤشر الحرارة في الأحمر أو يخرج بخار؟", options:[{label:"نعم",next:"stop-hot"},{label:"مرتفعة دون بخار",next:"fan"}]},
  "stop-hot":{result:"توقف فورا في مكان آمن وأطفئ المحرك", safety:"لا تفتح غطاء الرديتر أو القربة والمحرك ساخن أبدا؛ سائل مضغوط حارق. انتظر البرود التام.",
    checks:["بعد البرود افحص المستوى والتسربات الظاهرة","لا تقد بلا سائل تبريد"], codes:["P0117","P0217"]},
  fan:{q:"هل تعمل مروحة التبريد عند ارتفاع الحرارة/المكيف؟", options:[{label:"لا تعمل",next:"fan-circuit"},{label:"تعمل",next:"flow"}]},
  "fan-circuit":{result:"افحص دائرة المروحة", checks:["فيوز وريلاي المروحة وتغذيتها وأرضيها","قارن حرارة الحساس بقراءة الجهاز","اختبر محرك المروحة حسب الدليل"], codes:["P0480","P0691"]},
  flow:{result:"افحص دورة السائل", checks:["ثرموستات عالق، رديتر مسدود، أو هواء محبوس","افحص خرطوما منهارة ومضخة الماء وغطاء الضغط","راقب منحنى الحرارة من البارد"], codes:["P0128","P2181"]}}}
};
function treeNode(treeId, nodeId) {
  const tree = TREES[treeId];
  if (!tree) return null;
  return tree.nodes[nodeId || tree.start] || null;
}
function flashcardDeck(source, favs, system, history, limit) {
  let pool = [];
  if (source === "favs") pool = (favs || []).map(c => DATA.find(r => r.code === c)).filter(Boolean);
  else if (source === "history") pool = (history || []).map(c => DATA.find(r => r.code === c)).filter(Boolean);
  else pool = DATA.filter(r => !system || r.system === system);
  return pool.slice(0, limit || 24).map(r => ({code: r.code, title_ar: r.title_ar,
    firstCheck: r.suggested_first_checks[0], cause: r.common_causes[0]}));
}
function makeQuizForSystem(system, rand) {
  const pool = DATA.filter(r => r.system === system);
  if (!pool.length) return null;
  rand = rand || Math.random;
  const rec = pool[Math.floor(rand() * pool.length)];
  const answer = rec.title_ar, options = [answer];
  let guard = 0;
  while (options.length < 4 && guard++ < 200) {
    const cand = pool[Math.floor(rand() * pool.length)].title_ar;
    if (!options.includes(cand)) options.push(cand);
  }
  for (let i = options.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [options[i], options[j]] = [options[j], options[i]];
  }
  return {code: rec.code, system, question: "ما معنى الكود " + rec.code + "؟", options, answer};
}
function maskVinText(vin) {
  const v = String(vin || "").trim().toUpperCase();
  if (!v) return "";
  return v.length > 7 ? v.slice(0, 3) + "…" + v.slice(-4) : "…";
}
function jobCard(fields) {
  fields = fields || {};
  const codes = [...new Set((String(fields.codes || "").toUpperCase()
    .match(/[PBCU][0-9A-F]{4}/g) || []))];
  return {vehicle: String(fields.vehicle || "").trim(),
    vinMasked: maskVinText(fields.vin),
    complaint: String(fields.complaint || "").trim(),
    codes, checks: String(fields.checks || "").trim(),
    result: String(fields.result || "").trim(),
    tech: String(fields.tech || "").trim(),
    odo: String(fields.odo || "").trim(),
    hints: codes.length > 1 ? multiHints(codes) : []};
}
const GLOSSARY = [
 {term:"OBD-II", ar:"التشخيص الذاتي القياسي", def:"نظام التشخيص الذاتي القياسي؛ منفذه موحد وتقرأ منه أكواد الأعطال والبيانات الحية."},
 {term:"DTC", ar:"كود عطل", def:"رمز مثل P0300 تسجله وحدة التحكم عند رصد خلل. الحرف: P محرك وقير، B جسم، C شاسيه ومكابح، U اتصال بين الوحدات."},
 {term:"Freeze Frame", ar:"الإطار المجمد", def:"لقطة قيم الحساسات لحظة تسجيل الكود: دورات المحرك والسرعة والحرارة والحمل."},
 {term:"Live Data", ar:"البيانات الحية", def:"قراءات الحساسات أثناء التشغيل لحظة بلحظة من جهاز الفحص."},
 {term:"PID", ar:"معامل بيانات", def:"قيمة يعرضها جهاز الفحص مثل حرارة سائل التبريد أو ضغط مجمع السحب."},
 {term:"Fuel Trim", ar:"تصحيح الوقود", def:"نسبة تعديل وحدة التحكم لكمية الوقود بناء على حساس الأكسجين. موجب كبير: تضيف وقودا لخليط فقير، وسالب كبير: تقلله لخليط غني."},
 {term:"STFT / LTFT", ar:"تصحيح قصير/طويل المدى", def:"تصحيح الوقود قصير المدى لحظي، وطويل المدى متعلم ومحفوظ."},
 {term:"Closed Loop", ar:"الحلقة المغلقة", def:"تحكم بالخليط اعتمادا على تغذية حساس الأكسجين بعد أن يسخن."},
 {term:"Open Loop", ar:"الحلقة المفتوحة", def:"اعتماد على جداول مبرمجة دون حساس الأكسجين، مثل التشغيل البارد أو الحمل الكامل."},
 {term:"Misfire", ar:"اختلال الاحتراق", def:"فشل أسطوانة في إنتاج قدرتها الطبيعية بسبب إشعال أو وقود أو انضغاط."},
 {term:"Bank 1 / Bank 2", ar:"الضفة 1 / 2", def:"جانبا محرك V: الضفة 1 فيها الأسطوانة رقم 1، والضفة 2 المقابلة."},
 {term:"B1S1 / B1S2", ar:"حساس أكسجين قبل/بعد المحول", def:"Sensor 1 قبل المحول الحفاز (علوي)، وSensor 2 بعده (سفلي). B1S1: ضفة 1 حساس 1."},
 {term:"MAF", ar:"حساس تدفق الهواء الكتلي", def:"يقيس كمية الهواء الداخل لحساب الوقود؛ يسمى عاميا حساس الهواء أو حساس القربة."},
 {term:"MAP", ar:"حساس ضغط مجمع السحب", def:"يقيس الضغط المطلق في مجمع السحب، ويظهر غالبا بوحدة kPa."},
 {term:"TPS", ar:"حساس موضع الخانق", def:"يخبر وحدة التحكم بفتحة صمام الخانق."},
 {term:"IAT / ECT", ar:"حرارة هواء السحب / سائل التبريد", def:"حساسا حرارة هواء السحب وحرارة سائل تبريد المحرك."},
 {term:"CKP / CMP", ar:"حساس الكرنك / الكام", def:"حساسا موضع عمود المرفق وعمود الكامات؛ توافقهما أساسي للتوقيت."},
 {term:"Knock Sensor", ar:"حساس الطرق", def:"يستشعر التصفيق فتؤخر الوحدة توقيت الإشعال لحماية المحرك."},
 {term:"EGR", ar:"إعادة تدوير غاز العادم", def:"إعادة جزء من العادم إلى السحب لخفض حرارة الاحتراق وأكاسيد النيتروجين."},
 {term:"EVAP", ar:"نظام بخار الوقود", def:"يمنع تسرب بخار البنزين من الخزان؛ من أجزائه صمام التطهير وعلبة الفحم."},
 {term:"Catalyst", ar:"المحول الحفاز", def:"يعالج غازات العادم كيميائيا. P0420 يعني كفاءة دون الحد، لا انسدادا بالضرورة."},
 {term:"Wastegate", ar:"بوابة العادم", def:"صمام ينظم ضغط التوربو بتحويل جزء من العادم بعيدا عن التوربين."},
 {term:"Boost", ar:"ضغط الشحن", def:"ضغط الهواء الذي يضخه الشاحن فوق الضغط الجوي."},
 {term:"CAN Bus", ar:"ناقل CAN", def:"شبكة اتصال وحدات السيارة؛ أكواد U تشير لمشاكل فيها أو في وحدة عليها."},
 {term:"ECM / PCM / TCM", ar:"وحدات تحكم المحرك والقير", def:"وحدة تحكم المحرك، ومجموعة القدرة، وناقل الحركة."},
 {term:"Solenoid", ar:"ملف لولبي", def:"صمام كهربائي يتحكم بمرور سائل أو هواء عند تغذيته، مثل ملفات تبديل القير."},
 {term:"Torque Converter", ar:"محول العزم", def:"ينقل قدرة المحرك إلى القير الأوتوماتيكي بالسائل، وقابضه يقفل الاتصال عند السرعات الثابتة."},
 {term:"ABS", ar:"منع انغلاق المكابح", def:"يقرأ سرعة كل عجلة ويمنع انغلاقها عند الفرملة القوية."},
 {term:"Wheel Speed Sensor", ar:"حساس سرعة العجلة", def:"حساس تعتمد عليه أنظمة ABS والثبات."},
 {term:"Lean / Rich", ar:"فقير / غني", def:"خليط هواؤه زائد (فقير) أو وقوده زائد (غني)."},
 {term:"Stoichiometric", ar:"النسبة المثالية", def:"نسبة الهواء إلى الوقود للاحتراق الكامل، نحو 14.7:1 للبنزين."},
 {term:"Readiness Monitors", ar:"مراقبات الجاهزية", def:"اختبارات ذاتية لأنظمة الانبعاثات؛ اكتمالها قد يطلب لفحص الانبعاثات الدوري."},
 {term:"Pending / Confirmed", ar:"كود معلق / مؤكد", def:"معلق رصد مرة ولم يتأكد، ومؤكد تكرر فأضاء لمبة فحص المحرك غالبا."},
 {term:"MIL", ar:"لمبة فحص المحرك", def:"لمبة تحذير المحرك؛ وميضها عطل شديد قد يتلف المحول الحفاز."},
 {term:"Voltage Drop", ar:"هبوط الجهد", def:"قياس الجهد المفقود عبر سلك أثناء عمل الدائرة؛ يكشف مقاومة لا يظهرها فحص الاستمرارية."},
 {term:"Ground", ar:"الأرضي", def:"مسار عودة التيار إلى البطارية؛ ضعفه سبب شائع لأعطال غامضة ومتعددة."},
 {term:"SRS", ar:"الوسائد وشدادات الأحزمة", def:"نظام الحماية التكميلية؛ دوائر النشر خطرة ولا تقاس بملتيميتر عادي."},
 {term:"TPMS", ar:"مراقبة ضغط الإطارات", def:"حساس لاسلكي في كل عجلة يرسل الضغط والحرارة."},
 {term:"EPS", ar:"التوجيه المعزز كهربائيا", def:"يعتمد على حساس زاوية المقود وعزم التوجيه."},
 {term:"ESC / ESP", ar:"الثبات الإلكتروني", def:"يستخدم حساسات سرعة العجلات والانعراج والتسارع الجانبي."},
 {term:"Mode 06", ar:"نتائج مراقبات على متن المركبة", def:"قيم اختبارات المراقبات وحدودها وهامش نجاحها؛ لم يكتمل لا يعني ناجحا."},
 {term:"ELM327", ar:"محول فحص OBD-II", def:"شريحة محولات شائعة تترجم أوامر OBD-II؛ الردود الخام تفك هنا دون مسح أكواد."}
];
function searchGlossary(query) {
  const needle = norm(query || "");
  if (!needle) return GLOSSARY.slice();
  return GLOSSARY.filter(g => norm(g.term + " " + g.ar + " " + g.def).includes(needle));
}
function glossaryTermsForRecord(rec) {
  const hay = (rec.title_en + " " + rec.title_ar + " " +
    rec.common_causes.join(" ") + " " + rec.suggested_first_checks.join(" ")).toUpperCase();
  const keys = ["MAF","MAP","TPS","EGR","EVAP","CAN","ABS","SRS","TPMS","EPS","MIL","TCM","PCM","ECM","CKP","CMP","IAT","ECT","STFT","LTFT"];
  const found = GLOSSARY.filter(g => keys.some(k =>
    g.term.toUpperCase().includes(k) && new RegExp("\\b" + k + "\\b").test(hay)));
  const add = term => { const g = GLOSSARY.find(x => x.term === term);
    if (g && !found.includes(g)) found.push(g); };
  if (/MISFIRE|اختلال/.test(hay)) add("Misfire");
  if (/CATALYST|محول/.test(hay)) add("Catalyst");
  if (/LEAN|فقير/.test(hay)) add("Lean / Rich");
  return found.slice(0, 6);
}
const LESSON_PASS_PERCENT = 70;
function makeLessonQuiz(lessonId, rand, count) {
  const lesson = LESSONS.find(l => l.id === lessonId);
  if (!lesson) return null;
  rand = rand || Math.random;
  count = count || 5;
  const pool = lesson.codes.map(c => DATA.find(r => r.code === c)).filter(Boolean);
  const systems = [...new Set(pool.map(r => r.system))];
  const widened = DATA.filter(r => systems.includes(r.system));
  const questions = [], used = new Set();
  let guard = 0;
  while (questions.length < count && guard++ < 400) {
    const rec = (guard <= 200 && pool.length) ?
      pool[Math.floor(rand() * pool.length)] :
      widened[Math.floor(rand() * widened.length)];
    if (!rec || used.has(rec.code)) continue;
    used.add(rec.code);
    const answer = rec.title_ar, options = [answer];
    let g2 = 0;
    while (options.length < 4 && g2++ < 200) {
      const cand = widened[Math.floor(rand() * widened.length)].title_ar;
      if (!options.includes(cand)) options.push(cand);
    }
    for (let i = options.length - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      [options[i], options[j]] = [options[j], options[i]];
    }
    questions.push({code: rec.code, type: "meaning",
      question: "ما معنى الكود " + rec.code + "؟", options, answer});
  }
  return {lessonId, title: lesson.title, passPercent: LESSON_PASS_PERCENT, questions};
}
function scoreLessonQuiz(quiz, picks) {
  if (!quiz || !quiz.questions.length) return null;
  let right = 0;
  quiz.questions.forEach((q, i) => { if (picks && picks[i] === q.answer) right++; });
  const total = quiz.questions.length;
  const percent = Math.round(right * 100 / total);
  return {right, total, percent, passed: percent >= (quiz.passPercent || LESSON_PASS_PERCENT)};
}
function completionSummary(name, lessonResults, dateStr) {
  const passed = LESSONS.filter(l => lessonResults && lessonResults[l.id] &&
    lessonResults[l.id].passed).map(l => l.title);
  return {name: String(name || "").trim() || "طالب دراسة ذاتية",
    date: dateStr || "", passedCount: passed.length, total: LESSONS.length,
    lessons: passed, complete: passed.length === LESSONS.length,
    disclaimer: "ملخص دراسة ذاتية من موقع OBD Arabic، وليس شهادة رسمية ولا اعتمادا من SJAHI أو أي جهة."};
}
function makeSession(treeId, path, nodeId, ts) {
  const tree = TREES[treeId], node = treeNode(treeId, nodeId);
  if (!tree || !node || !node.result) return null;
  return {id: "s" + (ts || 0) + "-" + treeId, treeId, title: tree.title,
    path: (path || []).slice(), node: nodeId, result: node.result,
    safety: node.safety || "", checks: (node.checks || []).slice(),
    codes: (node.codes || []).slice(), ts: ts || 0};
}
function sessionToJob(session) {
  if (!session) return null;
  return {complaint: session.title + " — " + session.result,
    codes: session.codes.join(" "),
    checks: session.checks.join("؛ "),
    result: session.safety ? "تنبيه سلامة: " + session.safety : ""};
}
const BADGES = [
 {id:"first-lesson", label:"أول درس", icon:"🌱", need:s => s.lessonsDone >= 1},
 {id:"half-path", label:"نصف المسار", icon:"🛣", need:s => s.lessonsDone >= 5},
 {id:"full-path", label:"أتم المسار", icon:"🎓", need:s => s.lessonsDone >= 10},
 {id:"quiz-25", label:"25 إجابة صحيحة", icon:"🎯", need:s => s.quizRight >= 25},
 {id:"quiz-100", label:"100 إجابة صحيحة", icon:"🏹", need:s => s.quizRight >= 100},
 {id:"flash-25", label:"25 بطاقة معروفة", icon:"🃏", need:s => s.flashKnown >= 25},
 {id:"streak-7", label:"سلسلة 7 أيام", icon:"🔥", need:s => s.streakBest >= 7},
 {id:"sessions-3", label:"3 جلسات تشخيص", icon:"🔧", need:s => s.sessions >= 3},
 {id:"collector", label:"جامع مفضلة", icon:"⭐", need:s => s.favs >= 10}
];
function garageStats(state) {
  state = state || {};
  const s = {lessonsDone: state.lessonsDone || 0, quizRight: state.quizRight || 0,
    flashKnown: state.flashKnown || 0, streakBest: state.streakBest || 0,
    sessions: state.sessions || 0, favs: state.favs || 0};
  const xp = s.lessonsDone * 100 + s.quizRight * 10 + s.flashKnown * 5 +
    s.streakBest * 20 + s.sessions * 40 + s.favs * 2;
  const level = Math.floor(Math.sqrt(xp / 100)) + 1;
  const titles = ["مبتدئ الورشة","مساعد فني","فني تشخيص","فني أول","خبير أكواد","أسطورة الكراج"];
  const badges = BADGES.map(b => ({id: b.id, label: b.label, icon: b.icon, earned: !!b.need(s)}));
  return {xp, level, title: titles[Math.min(level - 1, titles.length - 1)],
    nextLevelXp: level * level * 100, badges,
    earnedCount: badges.filter(b => b.earned).length};
}
// --- v2.5: hall of fame combining badges/champions/streaks ---
function hallOfFame(input) {
  input = input || {};
  const garage = garageStats(input.garage || {});
  const champions = championStats(input.champions || []);
  const season = seasonStandings(input.champions || [],
    input.year || new Date().toISOString().slice(0, 4));
  const daily = input.daily || {streak: 0, played: 0, correctDays: 0};
  const studyBest = (input.garage && input.garage.streakBest) || 0;
  const score = garage.xp + garage.earnedCount * 50 +
    champions.weeks * 30 + (season.leader ? season.leader.points : 0) +
    daily.correctDays * 15 + daily.streak * 10 + studyBest * 10;
  const rank = score >= 3000 ? "أسطورة قاعة المشاهير" :
    score >= 1500 ? "نجم الكراج" : score >= 700 ? "بطل صاعد" :
    score >= 200 ? "وجه معروف في الورشة" : "بداية الطريق";
  return {xp: garage.xp, level: garage.level, title: garage.title,
    badgesEarned: garage.earnedCount, badgesTotal: garage.badges.length,
    earnedBadges: garage.badges.filter(b => b.earned)
      .map(b => b.icon + " " + b.label),
    championWeeks: champions.weeks,
    mostTitles: champions.mostTitles, latestChampion: champions.latest,
    seasonLeader: season.leader, seasonWeeks: season.weeks,
    dailyStreak: daily.streak || 0, dailyCorrect: daily.correctDays || 0,
    dailyPlayed: daily.played || 0, studyStreakBest: studyBest,
    score, rank};
}
function hallShareText(hall, count) {
  if (!hall) return "";
  return "🌟 قاعة مشاهيري في OBD Arabic\n" +
    "اللقب: " + hall.rank + " | المستوى " + hall.level + " (" +
    hall.title + ") | نقاط القاعة " + hall.score + "\n" +
    "الشارات: " + hall.badgesEarned + " من " + hall.badgesTotal +
    (hall.earnedBadges.length ? " — " + hall.earnedBadges.join("، ") : "") +
    "\nأبطال الأسابيع المسجلون: " + hall.championWeeks +
    (hall.mostTitles ? " | الأكثر تتويجا: " + hall.mostTitles.name +
      " (" + hall.mostTitles.count + " لقبا)" : "") +
    (hall.seasonLeader ? "\nمتصدر الموسم: " + hall.seasonLeader.name +
      " (" + hall.seasonLeader.points + " نقطة)" : "") +
    "\nجولة اليوم: " + hall.dailyCorrect + " يوما صحيحا، سلسلة حالية " +
    hall.dailyStreak + " | أفضل سلسلة دراسة " + hall.studyStreakBest +
    " يوم\n" + count + " كودا مشروحا بالعربية، يعمل دون إنترنت:\n" +
    SITE_URL;
}

// --- v2.6: hall of fame printable poster ---
function posterHallData(count, hall) {
  // One-sheet printable hall-of-fame poster from the local hall board.
  // Always returns a poster (even a fresh board shows the starting
  // rank). Local-only, no global ranking; decorative non-QR pattern.
  if (!hall) return null;
  const base = posterData(count);
  const features = ["🌟 " + hall.rank + " — نقاط القاعة " + hall.score,
    "المستوى " + hall.level + " (" + hall.title + ") | الشارات " +
      hall.badgesEarned + " من " + hall.badgesTotal];
  if (hall.earnedBadges.length)
    features.push("الشارات المكتسبة: " + hall.earnedBadges.join("، "));
  features.push("أبطال الأسابيع المسجلون: " + hall.championWeeks +
    (hall.mostTitles ? " | الأكثر تتويجا: " + hall.mostTitles.name +
      " (" + hall.mostTitles.count + " لقبا)" : ""));
  if (hall.seasonLeader)
    features.push("متصدر الموسم: " + hall.seasonLeader.name +
      " (" + hall.seasonLeader.points + " نقطة)");
  features.push("جولة اليوم: " + hall.dailyCorrect + " يوما صحيحا، " +
    "سلسلة حالية " + hall.dailyStreak +
    " | أفضل سلسلة دراسة " + hall.studyStreakBest + " يوم");
  features.push("قاعة محلية على هذا الجهاز فقط، لا ترتيب عالمي");
  features.push(count + " كودا مشروحا بالعربية، يعمل دون إنترنت");
  return {...base, variant: "hall", hall,
    tagline: "🌟 قاعة المشاهير — " + hall.rank + " (" + hall.score + " نقطة)",
    features,
    pattern: posterPattern("poster-hall-" + hall.rank + "-" + hall.score, 12)};
}
// --- v2.7: achievement wall (tiles + share) ---
function achievementWall(input) {
  const hall = hallOfFame(input || {});
  const garage = garageStats((input && input.garage) || {});
  const tiles = garage.badges.map(b => ({icon: b.icon, label: b.label,
    earned: b.earned, detail: b.earned ? "مكتسبة ✓" : "مقفلة 🔒"}));
  tiles.push({icon: "🏅", label: "بطل أسبوع",
    earned: hall.championWeeks >= 1,
    detail: hall.championWeeks + " أسبوعا مسجلا"});
  tiles.push({icon: "👑", label: "متصدر موسم",
    earned: !!hall.seasonLeader,
    detail: hall.seasonLeader ? hall.seasonLeader.name : "لا موسم بعد"});
  tiles.push({icon: "📅", label: "سلسلة جولة يوم 3 أيام",
    earned: hall.dailyStreak >= 3,
    detail: "الحالية " + hall.dailyStreak + " يوم"});
  tiles.push({icon: "🌟", label: "نجم الكراج",
    earned: hall.score >= 1500,
    detail: "نقاط القاعة " + hall.score});
  const earnedCount = tiles.filter(t => t.earned).length;
  const next = tiles.find(t => !t.earned);
  return {tiles, earnedCount, total: tiles.length,
    percent: Math.round(earnedCount * 100 / tiles.length),
    nextLocked: next ? next.label : "", rank: hall.rank,
    score: hall.score};
}
function achievementWallShareText(wall, count) {
  if (!wall) return "";
  const earned = wall.tiles.filter(t => t.earned)
    .map(t => t.icon + " " + t.label);
  return "🧱 جدار إنجازاتي في OBD Arabic\n" +
    "أنجزت " + wall.earnedCount + " من " + wall.total +
    " بلاطة (" + wall.percent + "٪) | " + wall.rank +
    " | نقاط القاعة " + wall.score + "\n" +
    (earned.length ? earned.join("، ") + "\n" : "") +
    (wall.nextLocked ? "الهدف التالي: " + wall.nextLocked + "\n" : "") +
    "جدار محلي على جهازي فقط، لا ترتيب عالمي.\n" +
    count + " كودا مشروحا بالعربية، يعمل دون إنترنت:\n" + SITE_URL;
}
// --- v2.8: achievement wall printable poster ---
function posterAchievementData(count, wall) {
  // One-sheet printable achievement poster from the local wall.
  // Always returns a poster (fresh wall shows 0% + first goal).
  // Local-only, no global ranking; decorative non-QR pattern.
  if (!wall) return null;
  const base = posterData(count);
  const earned = wall.tiles.filter(t => t.earned);
  const features = ["🧱 اكتمل " + wall.percent + "٪ من جدار الإنجازات (" +
      wall.earnedCount + " من " + wall.total + " بلاطة)",
    wall.rank + " | نقاط القاعة " + wall.score];
  if (earned.length)
    features.push("البلاطات المكتسبة: " +
      earned.map(t => t.icon + " " + t.label).join("، "));
  features.push(wall.nextLocked ? "الهدف التالي: " + wall.nextLocked
    : "الجدار مكتمل 🎉 كل البلاطات مكتسبة");
  features.push("جدار محلي على هذا الجهاز فقط، لا ترتيب عالمي");
  features.push(count + " كودا مشروحا بالعربية، يعمل دون إنترنت");
  return {...base, variant: "achievement", wall,
    tagline: "🧱 جدار الإنجازات — " + wall.percent + "٪ (" +
      wall.earnedCount + "/" + wall.total + ")",
    features,
    pattern: posterPattern("poster-achievement-" + wall.percent + "-" +
      wall.score, 12)};
}
// --- v2.9: achievement wall progress export (local JSON download) ---
function wallProgressExport(wall, count, dateStr) {
  if (!wall) return "";
  return JSON.stringify({app: "obd-arabic", kind: "achievement-wall",
    exported: dateStr || "", codes: count, localOnly: true,
    percent: wall.percent, earned: wall.earnedCount, total: wall.total,
    rank: wall.rank, hallScore: wall.score,
    nextLocked: wall.nextLocked || "",
    tiles: wall.tiles.map(t => ({label: t.label, earned: !!t.earned,
      detail: t.detail}))}, null, 2);
}
// --- v3.0: achievement wall progress import (validate + snapshot) ---
function wallProgressImport(text) {
  // Parses a wallProgressExport JSON file. Returns a normalised
  // read-only snapshot, or null for anything invalid/foreign.
  // Import never overwrites local progress; it only displays.
  let obj;
  try { obj = JSON.parse(String(text || "")); } catch (e) { return null; }
  if (!obj || obj.app !== "obd-arabic" ||
      obj.kind !== "achievement-wall" || obj.localOnly !== true ||
      !Array.isArray(obj.tiles) || !obj.tiles.length) return null;
  const tiles = [];
  for (const t of obj.tiles) {
    if (!t || typeof t.label !== "string" || !t.label.trim()) return null;
    tiles.push({label: t.label.trim().slice(0, 80),
      earned: !!t.earned,
      detail: typeof t.detail === "string" ? t.detail.slice(0, 80) : ""});
  }
  const earned = tiles.filter(t => t.earned).length;
  return {percent: Math.round(earned * 100 / tiles.length),
    earned, total: tiles.length,
    rank: typeof obj.rank === "string" ? obj.rank.slice(0, 60) : "",
    hallScore: Number.isFinite(obj.hallScore) ? obj.hallScore : 0,
    nextLocked: typeof obj.nextLocked === "string"
      ? obj.nextLocked.slice(0, 80) : "",
    exported: typeof obj.exported === "string"
      ? obj.exported.slice(0, 20) : "",
    codes: Number.isFinite(obj.codes) ? obj.codes : 0, tiles};
}
function wallImportSummary(snap) {
  if (!snap) return "";
  const earned = snap.tiles.filter(t => t.earned).map(t => t.label);
  return "⬆️ جدار مستورد (لقطة للعرض فقط، لم يتغير تقدمك المحلي): " +
    snap.earned + " من " + snap.total + " بلاطة (" + snap.percent +
    "٪)" + (snap.rank ? " | " + snap.rank : "") +
    " | نقاط القاعة " + snap.hallScore +
    (earned.length ? "\nالمكتسبة: " + earned.join("، ") : "") +
    (snap.nextLocked ? "\nالهدف التالي: " + snap.nextLocked : "") +
    (snap.exported ? "\nتاريخ التصدير: " + snap.exported : "");
}
// --- v3.1: achievement wall comparison (your wall vs imported) ---
function wallCompare(mine, snap) {
  // Pure side-by-side comparison of the local wall (achievementWall
  // shape) with an imported snapshot (wallProgressImport shape).
  // Read-only: neither wall is modified, no global ranking.
  if (!mine || !snap || !Array.isArray(mine.tiles) ||
      !Array.isArray(snap.tiles)) return null;
  const mineEarned = new Set(mine.tiles.filter(t => t.earned)
    .map(t => t.label));
  const snapEarned = new Set(snap.tiles.filter(t => t.earned)
    .map(t => t.label));
  const onlyMine = [...mineEarned].filter(l => !snapEarned.has(l));
  const onlySnap = [...snapEarned].filter(l => !mineEarned.has(l));
  const both = [...mineEarned].filter(l => snapEarned.has(l));
  const percentDiff = mine.percent - snap.percent;
  const scoreDiff = mine.score - snap.hallScore;
  const leader = percentDiff !== 0 ? (percentDiff > 0 ? "mine" : "snap")
    : scoreDiff !== 0 ? (scoreDiff > 0 ? "mine" : "snap") : "tie";
  return {mineEarned: mine.earnedCount, mineTotal: mine.total,
    minePercent: mine.percent, mineScore: mine.score,
    snapEarned: snap.earned, snapTotal: snap.total,
    snapPercent: snap.percent, snapScore: snap.hallScore,
    percentDiff, scoreDiff, onlyMine, onlySnap, both, leader};
}
function wallCompareText(mine, snap) {
  const c = wallCompare(mine, snap);
  if (!c) return "";
  const verdict = c.leader === "tie" ? "تعادل بين الجدارين 🤝"
    : c.leader === "mine" ? "جدارك متقدم 🏆" : "الجدار المستورد متقدم 🏆";
  return "⚖️ مقارنة الجدارين جنبا إلى جنب:\n" +
    "أنت: " + c.mineEarned + " من " + c.mineTotal + " بلاطة (" +
    c.minePercent + "٪) | نقاط القاعة " + c.mineScore + "\n" +
    "المستورد: " + c.snapEarned + " من " + c.snapTotal + " بلاطة (" +
    c.snapPercent + "٪) | نقاط القاعة " + c.snapScore + "\n" +
    verdict + " (فرق النسبة " + (c.percentDiff > 0 ? "+" : "") +
    c.percentDiff + "٪، فرق النقاط " + (c.scoreDiff > 0 ? "+" : "") +
    c.scoreDiff + ")" +
    (c.onlyMine.length ? "\nعندك وحدك: " + c.onlyMine.join("، ") : "") +
    (c.onlySnap.length ? "\nعنده وحده: " + c.onlySnap.join("، ") : "") +
    (c.both.length ? "\nمشتركة بينكما: " + c.both.join("، ") : "") +
    "\nمقارنة محلية للعرض فقط؛ تقدمك المحلي لم يتغير، لا ترتيب عالمي.";
}
// --- v3.2: wall comparison share text + printable poster ---
function wallCompareShareText(mine, snap, count) {
  const c = wallCompare(mine, snap);
  if (!c) return "";
  const verdict = c.leader === "tie" ? "تعادل بين الجدارين 🤝"
    : c.leader === "mine" ? "جداري متقدم 🏆" : "جدار زميلي متقدم 🏆";
  return "⚖️ قارنت جدار إنجازاتي بجدار زميل في OBD Arabic (" +
    count + " كودا بالعربية):\n" +
    "أنا: " + c.mineEarned + " من " + c.mineTotal + " بلاطة (" +
    c.minePercent + "٪) | نقاط القاعة " + c.mineScore + "\n" +
    "زميلي: " + c.snapEarned + " من " + c.snapTotal + " بلاطة (" +
    c.snapPercent + "٪) | نقاط القاعة " + c.snapScore + "\n" +
    verdict + " (فرق النسبة " + (c.percentDiff > 0 ? "+" : "") +
    c.percentDiff + "٪، فرق النقاط " + (c.scoreDiff > 0 ? "+" : "") +
    c.scoreDiff + ")" +
    (c.onlyMine.length ? "\nعندي وحدي: " + c.onlyMine.join("، ") : "") +
    (c.onlySnap.length ? "\nعنده وحده: " + c.onlySnap.join("، ") : "") +
    "\nhttps://anasa707.github.io/obd-arabic/ — مقارنة محلية، لا ترتيب عالمي.";
}
function posterWallCompareData(count, mine, snap) {
  // One-sheet printable poster of a wall-vs-wall comparison.
  // Local-only, no global ranking; decorative non-QR pattern.
  const c = wallCompare(mine, snap);
  if (!c) return null;
  const base = posterData(count);
  const verdict = c.leader === "tie" ? "تعادل بين الجدارين 🤝"
    : c.leader === "mine" ? "جدارك متقدم 🏆" : "الجدار المستورد متقدم 🏆";
  const features = ["⚖️ أنت: " + c.mineEarned + " من " + c.mineTotal +
      " بلاطة (" + c.minePercent + "٪) | نقاط القاعة " + c.mineScore,
    "المستورد: " + c.snapEarned + " من " + c.snapTotal + " بلاطة (" +
      c.snapPercent + "٪) | نقاط القاعة " + c.snapScore,
    verdict + " (فرق النسبة " + (c.percentDiff > 0 ? "+" : "") +
      c.percentDiff + "٪، فرق النقاط " + (c.scoreDiff > 0 ? "+" : "") +
      c.scoreDiff + ")"];
  if (c.onlyMine.length)
    features.push("عندك وحدك: " + c.onlyMine.join("، "));
  if (c.onlySnap.length)
    features.push("عنده وحده: " + c.onlySnap.join("، "));
  if (c.both.length)
    features.push("مشتركة بينكما: " + c.both.join("، "));
  features.push("مقارنة محلية للعرض فقط، لا ترتيب عالمي");
  features.push(count + " كودا مشروحا بالعربية، يعمل دون إنترنت");
  return {...base, variant: "wall-compare", compare: c,
    tagline: "⚖️ مقارنة الجدارين — " + c.minePercent + "٪ مقابل " +
      c.snapPercent + "٪",
    features,
    pattern: posterPattern("poster-wall-compare-" + c.minePercent + "-" +
      c.snapPercent + "-" + c.scoreDiff, 12)};
}

// --- v3.3: wall comparison history (local, capped) ---
function wallCompareHistoryAdd(history, mine, snap, dateStr) {
  // Returns a NEW history array (newest first, max 20) with this
  // comparison prepended. Pure/read-only: inputs are not mutated,
  // malformed prior entries are dropped, no global ranking.
  const c = wallCompare(mine, snap);
  const prior = (Array.isArray(history) ? history : []).filter(e =>
    e && typeof e === "object" && Number.isFinite(e.minePercent) &&
    Number.isFinite(e.snapPercent) && Number.isFinite(e.mineScore) &&
    Number.isFinite(e.snapScore));
  if (!c) return prior.slice(0, 20);
  const entry = {date: typeof dateStr === "string" ? dateStr.slice(0, 10) : "",
    exported: snap.exported || "",
    mineEarned: c.mineEarned, mineTotal: c.mineTotal,
    minePercent: c.minePercent, mineScore: c.mineScore,
    snapEarned: c.snapEarned, snapTotal: c.snapTotal,
    snapPercent: c.snapPercent, snapScore: c.snapScore,
    percentDiff: c.percentDiff, scoreDiff: c.scoreDiff, leader: c.leader};
  return [entry, ...prior].slice(0, 20);
}
function wallCompareHistoryText(history) {
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.minePercent) && Number.isFinite(e.snapPercent));
  if (!list.length)
    return "🗂️ سجل مقارنات الجدارين فارغ بعد: استورد ملف جدار زميل " +
      "وستُحفظ المقارنة هنا محليا (آخر 20 مقارنة).";
  const wins = list.filter(e => e.leader === "mine").length;
  const losses = list.filter(e => e.leader === "snap").length;
  const ties = list.length - wins - losses;
  const lines = list.map((e, i) => {
    const verdict = e.leader === "mine" ? "جدارك متقدم 🏆"
      : e.leader === "snap" ? "المستورد متقدم 🏆" : "تعادل 🤝";
    return (i + 1) + ". " + (e.date || "—") + ": أنت " + e.minePercent +
      "٪ (" + e.mineScore + ") مقابل " + e.snapPercent + "٪ (" +
      e.snapScore + ") — " + verdict;
  });
  const streak = wallHistoryBestStreak(list);
  return "🗂️ سجل مقارنات الجدارين المحلي (" + list.length +
    " مقارنة: تقدمت " + wins + "، تأخرت " + losses + "، تعادل " +
    ties + "):\n" + lines.join("\n") +
    "\n🔥 أطول سلسلة تقدم: " + streak.best + " مقارنة متتالية" +
    (streak.current ? " (الحالية " + streak.current + ")" : "") +
    "\nسجل محلي على هذا الجهاز فقط، لا ترتيب عالمي.";
}
// --- v3.4: wall comparison history share + clear (local) ---
function wallHistoryShareText(history, count) {
  // Shareable summary of the local comparison history. Pure;
  // empty history returns "" so the handler can explain instead.
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.minePercent) && Number.isFinite(e.snapPercent));
  if (!list.length) return "";
  return wallCompareHistoryText(list) + "\n" + count +
    " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
// --- v3.5: wall comparison history printable poster (local) ---
function posterWallHistoryData(count, history) {
  // One-sheet printable poster of the local comparison history.
  // Local-only, no global ranking; decorative non-QR pattern.
  // Empty/invalid history returns null so handler can explain.
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.minePercent) && Number.isFinite(e.snapPercent));
  if (!list.length) return null;
  const wins = list.filter(e => e.leader === "mine").length;
  const losses = list.filter(e => e.leader === "snap").length;
  const ties = list.length - wins - losses;
  const base = posterData(count);
  const streak = wallHistoryBestStreak(list);
  const features = ["🗂️ " + list.length + " مقارنة محفوظة: تقدمت " + wins +
      "، تأخرت " + losses + "، تعادل " + ties,
    "🔥 أطول سلسلة تقدم: " + streak.best + " مقارنة متتالية" +
      (streak.current ? " (الحالية " + streak.current + ")" : "")];
  list.slice(0, 8).forEach(e => {
    const verdict = e.leader === "mine" ? "أنت متقدم 🏆"
      : e.leader === "snap" ? "المستورد متقدم 🏆" : "تعادل 🤝";
    features.push((e.date || "—") + ": أنت " + e.minePercent + "٪ (" +
      e.mineScore + ") مقابل " + e.snapPercent + "٪ (" + e.snapScore +
      ") — " + verdict);
  });
  if (list.length > 8)
    features.push("و" + (list.length - 8) + " مقارنات أقدم في السجل");
  features.push("سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي");
  features.push(count + " كودا مشروحا بالعربية، يعمل دون إنترنت");
  return {...base, variant: "wall-history", history: list,
    tagline: "🗂️ سجل مقارنات الجدارين — تقدمت " + wins + " من " +
      list.length,
    features,
    pattern: posterPattern("poster-wall-history-" + list.length + "-" +
      wins + "-" + losses + "-" + ties, 12)};
}
// --- v3.6: wall comparison history best streak (local) ---
function wallHistoryBestStreak(history) {
  // Longest run of consecutive "mine" verdicts in the local
  // comparison history (stored newest first, so chronological
  // order is the reverse), plus the current run from the newest
  // entry backwards. Pure; empty/invalid history returns null.
  // Local-only, no global ranking.
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.minePercent) && Number.isFinite(e.snapPercent));
  if (!list.length) return null;
  let best = 0, run = 0;
  [...list].reverse().forEach(e => {
    run = e.leader === "mine" ? run + 1 : 0;
    if (run > best) best = run;
  });
  let current = 0;
  for (const e of list) {
    if (e.leader !== "mine") break;
    current++;
  }
  const wins = list.filter(e => e.leader === "mine").length;
  return {best, current, wins, total: list.length};
}
function wallHistoryStreakText(history) {
  const s = wallHistoryBestStreak(history);
  if (!s)
    return "🔥 لا سلسلة بعد: استورد ملف جدار زميل وستُحفظ " +
      "المقارنة في سجلك المحلي وتبدأ سلسلتك.";
  return "🔥 أطول سلسلة تقدم في سجل مقارنات الجدارين: " + s.best +
    " مقارنة متتالية تقدمت فيها" +
    (s.current ? "، وسلسلتك الحالية " + s.current : "، ولا سلسلة حالية") +
    " (تقدمت " + s.wins + " من " + s.total + ").\n" +
    "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي.";
}
// --- v3.7: wall streak share text + printable poster (local) ---
function wallHistoryStreakShareText(history, count) {
  // Shareable streak summary. Pure; empty history returns ""
  // so the handler can explain how to start instead.
  const s = wallHistoryBestStreak(history);
  if (!s) return "";
  return wallHistoryStreakText(history) + "\n" +
    wallStreakMilestonesText(history) + "\n" + count +
    " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallStreakData(count, history) {
  // One-sheet printable poster of the local streak. Local-only,
  // no global ranking; decorative non-QR pattern. Empty or
  // invalid history returns null so handler can explain.
  const s = wallHistoryBestStreak(history);
  if (!s) return null;
  const base = posterData(count);
  const features = ["🔥 أطول سلسلة تقدم: " + s.best +
      " مقارنة متتالية تقدمت فيها",
    s.current ? "🔥 سلسلتك الحالية: " + s.current +
      " مقارنة متتالية" : "لا سلسلة حالية — المقارنة القادمة فرصتك",
    "🗂️ تقدمت " + s.wins + " من " + s.total + " مقارنة محفوظة",
    "🏅 معالم محققة: " + wallStreakMilestones(history).filter(m => m.earned).length + " من 3 (3/5/10 تقدم متتالٍ)",
    "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي",
    count + " كودا مشروحا بالعربية، يعمل دون إنترنت"];
  return {...base, variant: "wall-streak", streak: s,
    tagline: "🔥 أطول سلسلة تقدم: " + s.best + " متتالية",
    features,
    pattern: posterPattern("poster-wall-streak-" + s.best + "-" +
      s.current + "-" + s.wins + "-" + s.total, 12)};
}
// --- v3.8: wall streak milestones 3/5/10 (local) ---
function wallStreakMilestones(history) {
  // Milestone badges for consecutive comparison wins, based on
  // the best local streak, with the date each milestone was
  // first earned (chronological scan of the local history;
  // entries without a valid date report earnedDate "").
  // Pure; empty/invalid history returns null. Local-only,
  // no global ranking, progress untouched.
  const s = wallHistoryBestStreak(history);
  if (!s) return null;
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.minePercent) &&
    Number.isFinite(e.snapPercent));
  const dates = {};
  let run = 0;
  [...list].reverse().forEach(e => {
    run = e.leader === "mine" ? run + 1 : 0;
    [3, 5, 10].forEach(t => {
      if (run === t && !(t in dates))
        dates[t] = /^\d{4}-\d{2}-\d{2}$/.test(e.date || "") ?
          e.date : "";
    });
  });
  return [3, 5, 10].map(target => ({target,
    label: "سلسلة " + target + " تقدم متتالٍ",
    earned: s.best >= target,
    earnedDate: s.best >= target ? (dates[target] || "") : "",
    remaining: Math.max(0, target - s.best)}));
}
function wallMilestoneEarnedSuffix(m) {
  return m.earnedDate ? " — محققة في " + m.earnedDate :
    " — محققة (تاريخ غير مسجل)";
}
// --- v4.2: milestone earning dates (local) ---
function wallMilestoneDatesText(history) {
  const list = wallStreakMilestones(history);
  if (!list)
    return "📅 لا تواريخ معالم بعد: استورد ملف جدار زميل " +
      "وستُحفظ المقارنة في سجلك المحلي وتبدأ سلسلتك.";
  const lines = list.map(m => (m.earned ? "🏅 " : "🔒 ") +
    m.label + (m.earned ? wallMilestoneEarnedSuffix(m) :
      " — لم تُحقق بعد، باقي " + m.remaining + " تقدم متتالٍ"));
  return "📅 تواريخ تحقيق معالم سلسلة تقدم مقارنات " +
    "الجدارين:\n" + lines.join("\n") +
    "\nالتاريخ هو يوم المقارنة التي أكملت السلسلة " +
    "لأول مرة في سجلك المحلي على هذا الجهاز فقط، " +
    "لا ترتيب عالمي.";
}
// --- v4.3: milestone dates share text + poster (local) ---
function wallMilestoneDatesShareText(history, count) {
  // Shareable milestone earning-dates summary. Pure; empty
  // history returns "" so handler can explain how to start.
  // Dates are first-earning days from the local history;
  // missing dates are never invented. Local-only.
  if (!wallStreakMilestones(history)) return "";
  return wallMilestoneDatesText(history) + "\n" + count +
    " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallMilestoneDatesData(count, history) {
  // One-sheet printable milestone-dates poster. Local-only,
  // no global ranking; decorative non-QR pattern. Empty or
  // invalid history returns null.
  const list = wallStreakMilestones(history);
  if (!list) return null;
  const s = wallHistoryBestStreak(history);
  const earned = list.filter(m => m.earned).length;
  const base = posterData(count);
  const features = list.map(m => (m.earned ? "🏅 " : "🔒 ") +
      m.label + (m.earned ? wallMilestoneEarnedSuffix(m) :
        " — لم تُحقق بعد، باقي " + m.remaining +
        " تقدم متتالٍ"))
    .concat(["📅 التاريخ هو يوم المقارنة التي أكملت " +
        "السلسلة لأول مرة في سجلك المحلي",
      "🔥 أطول سلسلة تقدم: " + s.best +
        " مقارنة متتالية تقدمت فيها",
      "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي",
      count + " كودا مشروحا بالعربية، يعمل دون إنترنت"]);
  return {...base, variant: "wall-milestone-dates",
    milestones: list, streak: s,
    tagline: "📅 معالم محققة: " + earned +
      " من 3 (3/5/10) بتواريخ تحقيقها",
    features,
    pattern: posterPattern("poster-wall-milestone-dates-" +
      s.best + "-" + earned + "-" +
      list.map(m => m.earnedDate || "-").join("-"), 12)};
}
// --- v4.4: milestone dates JSON export (local) ---
function wallMilestoneDatesExport(history, count, dateStr) {
  // Downloadable JSON of first-earning dates for the 3/5/10
  // streak milestones. Pure; empty/invalid history returns ""
  // so the handler can explain how to start. Missing earning
  // dates stay "" with dateRecorded false, never invented.
  // Local-only, no global ranking, progress untouched.
  const list = wallStreakMilestones(history);
  if (!list) return "";
  const s = wallHistoryBestStreak(history);
  return JSON.stringify({app: "obd-arabic",
    kind: "wall-milestone-dates", exported: dateStr || "",
    codes: count, localOnly: true,
    bestStreak: s.best, currentStreak: s.current,
    wins: s.wins, comparisons: s.total,
    earned: list.filter(m => m.earned).length, total: 3,
    milestones: list.map(m => ({target: m.target,
      label: m.label, earned: !!m.earned,
      earnedDate: m.earned ? (m.earnedDate || "") : "",
      dateRecorded: !!(m.earned && m.earnedDate),
      remaining: m.remaining}))}, null, 2);
}
// --- v4.5: milestone dates import/compare (local) ---
function wallMilestoneDatesImport(text) {
  // Validate an exported milestone-dates JSON file. Pure;
  // foreign/invalid files return null. Earned counts are
  // recomputed from milestones; dates never invented.
  // Read-only: local progress/history untouched.
  let o; try { o = JSON.parse(text); } catch (e) { return null; }
  if (!o || o.app !== "obd-arabic" ||
      o.kind !== "wall-milestone-dates" || o.localOnly !== true ||
      !Array.isArray(o.milestones)) return null;
  const byTarget = {};
  o.milestones.forEach(m => {
    if (m && [3, 5, 10].includes(m.target)) byTarget[m.target] = m;
  });
  if (![3, 5, 10].every(x => byTarget[x])) return null;
  const milestones = [3, 5, 10].map(target => {
    const m = byTarget[target];
    const date = (typeof m.earnedDate === "string" &&
      /^\d{4}-\d{2}-\d{2}$/.test(m.earnedDate)) ? m.earnedDate : "";
    return {target, label: "سلسلة " + target + " تقدم متتالٍ",
      earned: !!m.earned, earnedDate: m.earned ? date : "",
      dateRecorded: !!(m.earned && date),
      remaining: Math.max(0, Number(m.remaining) || 0)};
  });
  return {exported: typeof o.exported === "string" ? o.exported : "",
    bestStreak: Math.max(0, Number(o.bestStreak) || 0),
    currentStreak: Math.max(0, Number(o.currentStreak) || 0),
    earned: milestones.filter(m => m.earned).length, total: 3,
    milestones};
}
function wallMilestoneDatesCompareText(history, snap) {
  // Side-by-side milestone dates: mine vs imported classmate.
  // Earlier first-earning date wins that milestone; missing
  // dates are stated, never invented. Local-only.
  if (!snap) return "";
  const mine = wallStreakMilestones(history);
  const lines = snap.milestones.map((m, i) => {
    const a = mine ? mine[i] : null;
    const mineTxt = !a ? "لا سجل بعد" : a.earned ?
      (a.earnedDate || "محققة (تاريخ غير مسجل)") :
      "لم تُحقق (باقي " + a.remaining + ")";
    const theirTxt = m.earned ?
      (m.earnedDate || "محققة (تاريخ غير مسجل)") :
      "لم تُحقق (باقي " + m.remaining + ")";
    let verdict = "تعادل 🤝";
    if (a && a.earned && m.earned && a.earnedDate && m.earnedDate)
      verdict = a.earnedDate < m.earnedDate ? "أنت أسبق 🏆" :
        a.earnedDate > m.earnedDate ? "زميلك أسبق 🏆" : verdict;
    else if ((a && a.earned) !== m.earned)
      verdict = (a && a.earned) ? "أنت أسبق 🏆" : "زميلك أسبق 🏆";
    return "🏅 " + m.label + ": أنت " + mineTxt +
      " | زميلك " + theirTxt + " — " + verdict;
  });
  const mineEarned = mine ? mine.filter(m => m.earned).length : 0;
  return "📅 مقارنة تواريخ معالم السلسلة جنبا إلى جنب:\n" +
    "معالم محققة: أنت " + mineEarned + " من 3 | زميلك " +
    snap.earned + " من 3\n" + lines.join("\n") +
    "\nمقارنة محلية للعرض فقط، لا ترتيب عالمي، " +
    "ولم يُمس تقدمك أو سجل مقارناتك.";
}

// --- v4.6: milestone dates compare share/poster (local) ---
function wallMilestoneDatesCompareShareText(history, snap, count) {
  // Shareable side-by-side milestone-dates comparison.
  // Pure; no imported snapshot returns "" so the handler
  // can explain how to start. Local-only, no ranking.
  if (!snap) return "";
  return wallMilestoneDatesCompareText(history, snap) +
    "\n" + count + " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallMilestoneDatesCompareData(count, history, snap) {
  // One-sheet printable milestone-dates comparison poster.
  // Local-only; decorative non-QR pattern. No imported
  // snapshot returns null.
  if (!snap) return null;
  const mine = wallStreakMilestones(history);
  const mineEarned = mine ? mine.filter(m => m.earned).length : 0;
  const base = posterData(count);
  const lines = wallMilestoneDatesCompareText(history, snap)
    .split("\n").slice(2, 5);
  const features = lines.concat([
    "📅 الأسبق تاريخا في تحقيق المعلم لأول مرة يتقدم",
    "مقارنة محلية للعرض فقط، لا ترتيب عالمي",
    count + " كودا مشروحا بالعربية، يعمل دون إنترنت"]);
  return {...base, variant: "wall-milestone-dates-compare",
    tagline: "📅 معالم محققة: أنت " + mineEarned +
      " من 3 | زميلك " + snap.earned + " من 3",
    features,
    pattern: posterPattern("poster-wall-milestone-dates-compare-" +
      mineEarned + "-" + snap.earned + "-" +
      snap.milestones.map(m => m.earnedDate || "-").join("-"), 12)};
}

// --- v4.7: milestone dates compare history (local, capped) ---
function wallMilestoneDatesVerdicts(history, snap) {
  // Per-milestone winner: "mine" | "snap" | "tie" (earlier
  // first-earning date wins; earned beats locked). Pure.
  if (!snap || !Array.isArray(snap.milestones)) return null;
  const mine = wallStreakMilestones(history);
  return snap.milestones.map((m, i) => {
    const a = mine ? mine[i] : null;
    if (a && a.earned && m.earned && a.earnedDate && m.earnedDate)
      return a.earnedDate < m.earnedDate ? "mine" :
        a.earnedDate > m.earnedDate ? "snap" : "tie";
    if (!!(a && a.earned) !== m.earned)
      return (a && a.earned) ? "mine" : "snap";
    return "tie";
  });
}
function wallMilestoneDatesHistoryAdd(history, wallHistory, snap, dateStr) {
  // NEW history array (newest first, max 20) with this dates
  // comparison prepended. Pure: inputs not mutated, malformed
  // prior entries dropped, invalid snapshot leaves prior intact.
  const prior = (Array.isArray(history) ? history : []).filter(e =>
    e && typeof e === "object" && Number.isFinite(e.mineEarned) &&
    Number.isFinite(e.snapEarned) && Number.isFinite(e.ahead) &&
    Number.isFinite(e.behind));
  const verdicts = wallMilestoneDatesVerdicts(wallHistory, snap);
  if (!verdicts) return prior.slice(0, 20);
  const mine = wallStreakMilestones(wallHistory);
  const entry = {date: typeof dateStr === "string" ? dateStr.slice(0, 10) : "",
    exported: snap.exported || "",
    mineEarned: mine ? mine.filter(m => m.earned).length : 0,
    snapEarned: snap.earned,
    ahead: verdicts.filter(v => v === "mine").length,
    behind: verdicts.filter(v => v === "snap").length,
    tied: verdicts.filter(v => v === "tie").length,
    verdicts};
  return [entry, ...prior].slice(0, 20);
}
function wallMilestoneDatesHistoryText(history) {
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.mineEarned) && Number.isFinite(e.snapEarned));
  if (!list.length)
    return "🗂️ سجل مقارنات تواريخ المعالم فارغ بعد: استورد ملف " +
      "تواريخ معالم زميل وستُحفظ المقارنة هنا محليا (آخر 20 مقارنة).";
  const ahead = list.reduce((s, e) => s + (e.ahead || 0), 0);
  const behind = list.reduce((s, e) => s + (e.behind || 0), 0);
  const tied = list.reduce((s, e) => s + (e.tied || 0), 0);
  const lines = list.map((e, i) =>
    (i + 1) + ". " + (e.date || "—") + ": معالمك " + e.mineEarned +
    " من 3 مقابل " + e.snapEarned + " من 3 — أسبق في " +
    (e.ahead || 0) + "، زميلك أسبق في " + (e.behind || 0) +
    "، تعادل " + (e.tied || 0));
  const streak = wallMilestoneDatesHistoryBestStreak(list);
  return "🗂️ سجل مقارنات تواريخ المعالم المحلي (" + list.length +
    " مقارنة: أسبق في " + ahead + " معلما، زميلك أسبق في " +
    behind + "، تعادل " + tied + "):\n" + lines.join("\n") +
    (streak ? "\n🔥 أطول سلسلة أسبقية: " + streak.best +
      " مقارنة متتالية" +
      (streak.current ? "، والحالية " + streak.current : "") : "") +
    "\nسجل محلي على هذا الجهاز فقط، لا ترتيب عالمي.";
}
function wallMilestoneDatesHistoryShareText(history, count) {
  // Shareable summary; empty history returns "" for the guard.
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.mineEarned) && Number.isFinite(e.snapEarned));
  if (!list.length) return "";
  return wallMilestoneDatesHistoryText(list) + "\n" + count +
    " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function wallMilestoneDatesHistoryClear(history) {
  // New empty array; input never mutated, progress untouched.
  return [];
}
function posterWallMilestoneDatesHistoryData(count, history) {
  // One-sheet printable poster of the local milestone-dates
  // comparison history (latest 8). Local-only, no global
  // ranking; decorative non-QR pattern. Empty/invalid
  // history returns null so the handler can explain.
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.mineEarned) && Number.isFinite(e.snapEarned));
  if (!list.length) return null;
  const ahead = list.reduce((s, e) => s + (e.ahead || 0), 0);
  const behind = list.reduce((s, e) => s + (e.behind || 0), 0);
  const tied = list.reduce((s, e) => s + (e.tied || 0), 0);
  const base = posterData(count);
  const features = ["🗂️ " + list.length + " مقارنة محفوظة: أسبق في " +
      ahead + " معلما، زميلك أسبق في " + behind + "، تعادل " + tied];
  list.slice(0, 8).forEach(e => {
    features.push((e.date || "—") + ": معالمك " + e.mineEarned +
      " من 3 مقابل " + e.snapEarned + " من 3 — أسبق في " +
      (e.ahead || 0) + "، زميلك أسبق في " + (e.behind || 0) +
      "، تعادل " + (e.tied || 0));
  });
  if (list.length > 8)
    features.push("و" + (list.length - 8) + " مقارنات أقدم في السجل");
  const streak = wallMilestoneDatesHistoryBestStreak(list);
  if (streak)
    features.push("🔥 أطول سلسلة أسبقية: " + streak.best +
      " مقارنة متتالية" +
      (streak.current ? "، والحالية " + streak.current : ""));
  features.push("📅 الأسبق تاريخا في تحقيق المعلم لأول مرة يتقدم");
  features.push("سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي");
  features.push(count + " كودا مشروحا بالعربية، يعمل دون إنترنت");
  return {...base, variant: "wall-milestone-dates-history",
    history: list,
    tagline: "🗂️ سجل مقارنات تواريخ المعالم — أسبق في " + ahead +
      " معلما عبر " + list.length + " مقارنة",
    features,
    pattern: posterPattern("poster-wall-milestone-dates-history-" +
      list.length + "-" + ahead + "-" + behind + "-" + tied, 12)};
}
// --- v4.9: milestone dates history best streak (local) ---
function wallMilestoneDatesHistoryBestStreak(history) {
  // Longest run of consecutive dates comparisons where you
  // were ahead in more milestones than your classmate
  // (ahead > behind), plus the current run from the newest
  // entry backwards. History is stored newest first, so
  // chronological order is the reverse. Pure; empty or
  // invalid history returns null. Local-only, no ranking.
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.mineEarned) &&
    Number.isFinite(e.snapEarned) && Number.isFinite(e.ahead) &&
    Number.isFinite(e.behind));
  if (!list.length) return null;
  let best = 0, run = 0;
  [...list].reverse().forEach(e => {
    run = e.ahead > e.behind ? run + 1 : 0;
    if (run > best) best = run;
  });
  let current = 0;
  for (const e of list) {
    if (!(e.ahead > e.behind)) break;
    current++;
  }
  const wins = list.filter(e => e.ahead > e.behind).length;
  return {best, current, wins, total: list.length};
}
function wallMilestoneDatesHistoryStreakText(history) {
  const s = wallMilestoneDatesHistoryBestStreak(history);
  if (!s)
    return "🔥 لا سلسلة أسبقية بعد: استورد ملف تواريخ معالم " +
      "زميل وستُحفظ المقارنة في سجلك المحلي وتبدأ سلسلتك.";
  return "🔥 أطول سلسلة أسبقية في سجل مقارنات تواريخ المعالم: " +
    s.best + " مقارنة متتالية كنت فيها أسبق في معالم أكثر" +
    (s.current ? "، وسلسلتك الحالية " + s.current :
      "، ولا سلسلة حالية") +
    " (أسبق في " + s.wins + " من " + s.total + " مقارنة).\n" +
    "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي.";
}
// --- v5.0: milestone dates history streak share/poster ---
function wallMilestoneDatesHistoryStreakShareText(history, count) {
  // Shareable streak summary; empty history returns "".
  if (!wallMilestoneDatesHistoryBestStreak(history)) return "";
  return wallMilestoneDatesHistoryStreakText(history) + "\n" + count +
    " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallMilestoneDatesHistoryStreakData(count, history) {
  // One-sheet printable poster of the local dates-history
  // streak. Local-only, no global ranking; decorative
  // non-QR pattern. Empty/invalid history returns null.
  const s = wallMilestoneDatesHistoryBestStreak(history);
  if (!s) return null;
  const base = posterData(count);
  const features = ["🔥 أطول سلسلة أسبقية: " + s.best +
      " مقارنة متتالية كنت فيها أسبق في معالم أكثر",
    s.current ? "⏳ سلسلتك الحالية: " + s.current +
      " مقارنة متتالية، واصل التقدم" :
      "⏳ لا سلسلة حالية: المقارنة التالية بداية جديدة",
    "🏆 أسبق في " + s.wins + " من " + s.total + " مقارنة محفوظة",
    "📅 الأسبق تاريخا في تحقيق المعلم لأول مرة يتقدم",
    "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي",
    count + " كودا مشروحا بالعربية، يعمل دون إنترنت"];
  return {...base, variant: "wall-milestone-dates-history-streak",
    streak: s,
    tagline: "🔥 أطول سلسلة أسبقية بالتواريخ: " + s.best +
      " مقارنة متتالية",
    features,
    pattern: posterPattern("poster-wall-milestone-dates-streak-" +
      s.best + "-" + s.current + "-" + s.wins + "-" + s.total, 12)};
}
// --- v5.1: milestone dates streak milestones 3/5/10 ---
function wallMilestoneDatesStreakMilestones(history) {
  // Milestone badges for consecutive dates comparisons where
  // you were ahead in more milestones, based on the best
  // local streak, with the date each milestone was first
  // earned (chronological scan; entries without a valid
  // date report earnedDate ""). Pure; empty/invalid history
  // returns null. Local-only, no global ranking.
  const s = wallMilestoneDatesHistoryBestStreak(history);
  if (!s) return null;
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.mineEarned) &&
    Number.isFinite(e.snapEarned) && Number.isFinite(e.ahead) &&
    Number.isFinite(e.behind));
  const dates = {};
  let run = 0;
  [...list].reverse().forEach(e => {
    run = e.ahead > e.behind ? run + 1 : 0;
    [3, 5, 10].forEach(t => {
      if (run === t && !(t in dates))
        dates[t] = /^\d{4}-\d{2}-\d{2}$/.test(e.date || "") ?
          e.date : "";
    });
  });
  return [3, 5, 10].map(target => ({target,
    label: "سلسلة أسبقية " + target + " بالتواريخ",
    earned: s.best >= target,
    earnedDate: s.best >= target ? (dates[target] || "") : "",
    remaining: Math.max(0, target - s.best),
    countdown: s.best >= target ? 0 :
      Math.max(0, target - s.current)}));
}
function wallMilestoneDatesStreakMilestonesText(history) {
  const list = wallMilestoneDatesStreakMilestones(history);
  if (!list)
    return "🏅 لا معالم سلسلة أسبقية بالتواريخ بعد: استورد " +
      "ملف تواريخ معالم زميل وستُحفظ المقارنة في سجلك " +
      "المحلي وتبدأ سلسلتك.";
  const s = wallMilestoneDatesHistoryBestStreak(history);
  const lines = list.map(m => (m.earned ? "🏅 " : "🔒 ") +
    m.label + (m.earned ? wallMilestoneEarnedSuffix(m) :
      " — باقي " + m.remaining + " أسبقية متتالية لأطول سلسلة" +
      (m.countdown ? "، ومن سلسلتك الحالية " + s.current +
        " باقي " + m.countdown : "")));
  const next = list.find(m => !m.earned);
  return "🏅 معالم سلسلة الأسبقية في مقارنات تواريخ المعالم " +
    "(أطول سلسلة " + s.best + "، الحالية " + s.current + "):\n" +
    lines.join("\n") + "\n" +
    (next ? "⏳ المعلم القادم: " + next.label + " — باقي " +
      next.countdown + " أسبقية متتالية من سلسلتك الحالية.\n" :
      "🎉 حققت كل معالم سلسلة الأسبقية بالتواريخ.\n") +
    "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي.";
}
function wallMilestoneDatesStreakMilestonesShareText(history, count) {
  // Shareable milestones summary; empty history returns "".
  if (!wallMilestoneDatesStreakMilestones(history)) return "";
  return wallMilestoneDatesStreakMilestonesText(history) + "\n" +
    count + " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallMilestoneDatesStreakMilestonesData(count, history) {
  // One-sheet printable milestones poster. Local-only, no
  // global ranking; decorative non-QR pattern. Empty or
  // invalid history returns null.
  const list = wallMilestoneDatesStreakMilestones(history);
  if (!list) return null;
  const s = wallMilestoneDatesHistoryBestStreak(history);
  const earned = list.filter(m => m.earned).length;
  const base = posterData(count);
  const features = list.map(m => (m.earned ? "🏅 " : "🔒 ") +
      m.label + (m.earned ? wallMilestoneEarnedSuffix(m) :
        " — باقي " + m.remaining + " أسبقية متتالية"))
    .concat(["🔥 أطول سلسلة أسبقية: " + s.best +
        " مقارنة متتالية، والحالية " + s.current,
      "📅 الأسبق تاريخا في تحقيق المعلم لأول مرة يتقدم",
      "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي",
      count + " كودا مشروحا بالعربية، يعمل دون إنترنت"]);
  return {...base, variant: "wall-milestone-dates-streak-milestones",
    milestones: list,
    tagline: "🏅 معالم سلسلة الأسبقية بالتواريخ: " + earned +
      " من 3 محققة (3/5/10)",
    features,
    pattern: posterPattern(
      "poster-wall-milestone-dates-streak-milestones-" +
      earned + "-" + s.best + "-" + s.current, 12)};
}

// --- v5.2: dates streak milestones export/import/compare ---
function wallMilestoneDatesStreakMilestonesExport(history, count, dateStr) {
  // Downloadable JSON of 3/5/10 dates ahead-streak milestones.
  // Pure; empty/invalid history returns "". Missing earning
  // dates stay "" with dateRecorded false, never invented.
  const list = wallMilestoneDatesStreakMilestones(history);
  if (!list) return "";
  const s = wallMilestoneDatesHistoryBestStreak(history);
  return JSON.stringify({app: "obd-arabic",
    kind: "wall-milestone-dates-streak-milestones",
    exported: dateStr || "", codes: count, localOnly: true,
    bestStreak: s.best, currentStreak: s.current,
    wins: s.wins, comparisons: s.total,
    earned: list.filter(m => m.earned).length, total: 3,
    milestones: list.map(m => ({target: m.target,
      label: m.label, earned: !!m.earned,
      earnedDate: m.earned ? (m.earnedDate || "") : "",
      dateRecorded: !!(m.earned && m.earnedDate),
      remaining: m.remaining, countdown: m.countdown}))}, null, 2);
}
function wallMilestoneDatesStreakMilestonesImport(text) {
  // Validate an exported dates-streak-milestones JSON file.
  // Pure; foreign/invalid files return null. Earned counts
  // recomputed; dates never invented. Read-only.
  let o; try { o = JSON.parse(text); } catch (e) { return null; }
  if (!o || o.app !== "obd-arabic" ||
      o.kind !== "wall-milestone-dates-streak-milestones" ||
      o.localOnly !== true || !Array.isArray(o.milestones))
    return null;
  const byTarget = {};
  o.milestones.forEach(m => {
    if (m && [3, 5, 10].includes(m.target)) byTarget[m.target] = m;
  });
  if (![3, 5, 10].every(x => byTarget[x])) return null;
  const milestones = [3, 5, 10].map(target => {
    const m = byTarget[target];
    const date = (typeof m.earnedDate === "string" &&
      /^\d{4}-\d{2}-\d{2}$/.test(m.earnedDate)) ? m.earnedDate : "";
    return {target, label: "سلسلة أسبقية " + target + " بالتواريخ",
      earned: !!m.earned, earnedDate: m.earned ? date : "",
      dateRecorded: !!(m.earned && date),
      remaining: Math.max(0, Number(m.remaining) || 0),
      countdown: Math.max(0, Number(m.countdown) || 0)};
  });
  return {exported: typeof o.exported === "string" ? o.exported : "",
    bestStreak: Math.max(0, Number(o.bestStreak) || 0),
    currentStreak: Math.max(0, Number(o.currentStreak) || 0),
    earned: milestones.filter(m => m.earned).length, total: 3,
    milestones};
}
function wallMilestoneDatesStreakMilestonesCompareText(history, snap) {
  // Side-by-side dates ahead-streak milestones vs classmate.
  // Earlier first-earning date wins; missing dates stated,
  // never invented. Local-only, progress untouched.
  if (!snap) return "";
  const mine = wallMilestoneDatesStreakMilestones(history);
  const lines = snap.milestones.map((m, i) => {
    const a = mine ? mine[i] : null;
    const mineTxt = !a ? "لا سجل بعد" : a.earned ?
      (a.earnedDate || "محققة (تاريخ غير مسجل)") :
      "لم تُحقق (باقي " + a.remaining + ")";
    const theirTxt = m.earned ?
      (m.earnedDate || "محققة (تاريخ غير مسجل)") :
      "لم تُحقق (باقي " + m.remaining + ")";
    let verdict = "تعادل 🤝";
    if (a && a.earned && m.earned && a.earnedDate && m.earnedDate)
      verdict = a.earnedDate < m.earnedDate ? "أنت أسبق 🏆" :
        a.earnedDate > m.earnedDate ? "زميلك أسبق 🏆" : verdict;
    else if ((a && a.earned) !== m.earned)
      verdict = (a && a.earned) ? "أنت أسبق 🏆" : "زميلك أسبق 🏆";
    return "🏅 " + m.label + ": أنت " + mineTxt +
      " | زميلك " + theirTxt + " — " + verdict;
  });
  const mineEarned = mine ? mine.filter(m => m.earned).length : 0;
  return "🏅 مقارنة معالم سلسلة الأسبقية بالتواريخ جنبا إلى جنب:\n" +
    "معالم محققة: أنت " + mineEarned + " من 3 | زميلك " +
    snap.earned + " من 3\n" + lines.join("\n") +
    "\nمقارنة محلية للعرض فقط، لا ترتيب عالمي، " +
    "ولم يُمس تقدمك أو سجل مقارناتك.";
}
// --- v5.3: dates streak milestones compare share/poster ---
function wallMilestoneDatesStreakMilestonesCompareShareText(history, snap, count) {
  // Shareable side-by-side dates ahead-streak milestones
  // comparison. Pure; no imported snapshot returns "" so
  // the handler can explain how to start. Local-only.
  if (!snap) return "";
  return wallMilestoneDatesStreakMilestonesCompareText(history, snap) +
    "\n" + count + " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallMilestoneDatesStreakMilestonesCompareData(count, history, snap) {
  // One-sheet printable dates ahead-streak milestones
  // comparison poster. Local-only; decorative non-QR
  // pattern. No imported snapshot returns null.
  if (!snap) return null;
  const mine = wallMilestoneDatesStreakMilestones(history);
  const mineEarned = mine ? mine.filter(m => m.earned).length : 0;
  const base = posterData(count);
  const lines = wallMilestoneDatesStreakMilestonesCompareText(history, snap)
    .split("\n").slice(2, 5);
  const features = lines.concat([
    "🏅 الأسبق تاريخا في تحقيق معلم السلسلة لأول مرة يتقدم",
    "مقارنة محلية للعرض فقط، لا ترتيب عالمي",
    count + " كودا مشروحا بالعربية، يعمل دون إنترنت"]);
  return {...base,
    variant: "wall-milestone-dates-streak-milestones-compare",
    tagline: "🏅 معالم سلسلة محققة: أنت " + mineEarned +
      " من 3 | زميلك " + snap.earned + " من 3",
    features,
    pattern: posterPattern(
      "poster-wall-milestone-dates-streak-milestones-compare-" +
      mineEarned + "-" + snap.earned + "-" +
      snap.milestones.map(m => m.earnedDate || "-").join("-"), 12)};
}

// --- v5.4: dates streak milestones compare history (local) ---
function wallMilestoneDatesStreakMilestonesVerdicts(history, snap) {
  // Per-milestone winner: "mine" | "snap" | "tie" (earlier
  // first-earning date wins; earned beats locked). Pure.
  if (!snap || !Array.isArray(snap.milestones)) return null;
  const mine = wallMilestoneDatesStreakMilestones(history);
  return snap.milestones.map((m, i) => {
    const a = mine ? mine[i] : null;
    if (a && a.earned && m.earned && a.earnedDate && m.earnedDate)
      return a.earnedDate < m.earnedDate ? "mine" :
        a.earnedDate > m.earnedDate ? "snap" : "tie";
    if (!!(a && a.earned) !== m.earned)
      return (a && a.earned) ? "mine" : "snap";
    return "tie";
  });
}
function wallMilestoneDatesStreakMilestonesCompareHistoryAdd(
    history, datesHistory, snap, dateStr) {
  // NEW history array (newest first, max 20) with this
  // milestones comparison prepended. Pure: inputs not
  // mutated, malformed prior entries dropped, invalid
  // snapshot leaves prior intact.
  const prior = (Array.isArray(history) ? history : []).filter(e =>
    e && typeof e === "object" && Number.isFinite(e.mineEarned) &&
    Number.isFinite(e.snapEarned) && Number.isFinite(e.ahead) &&
    Number.isFinite(e.behind));
  const verdicts =
    wallMilestoneDatesStreakMilestonesVerdicts(datesHistory, snap);
  if (!verdicts) return prior.slice(0, 20);
  const mine = wallMilestoneDatesStreakMilestones(datesHistory);
  const entry = {date: typeof dateStr === "string" ? dateStr.slice(0, 10) : "",
    exported: snap.exported || "",
    mineEarned: mine ? mine.filter(m => m.earned).length : 0,
    snapEarned: snap.earned,
    ahead: verdicts.filter(v => v === "mine").length,
    behind: verdicts.filter(v => v === "snap").length,
    tied: verdicts.filter(v => v === "tie").length,
    verdicts};
  return [entry, ...prior].slice(0, 20);
}
function wallMilestoneDatesStreakMilestonesCompareHistoryText(history) {
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.mineEarned) && Number.isFinite(e.snapEarned));
  if (!list.length)
    return "🗂️ سجل مقارنات معالم سلسلة الأسبقية فارغ بعد: استورد " +
      "ملف معالم سلسلة أسبقية زميل وستُحفظ المقارنة هنا محليا " +
      "(آخر 20 مقارنة).";
  const ahead = list.reduce((s, e) => s + (e.ahead || 0), 0);
  const behind = list.reduce((s, e) => s + (e.behind || 0), 0);
  const tied = list.reduce((s, e) => s + (e.tied || 0), 0);
  const lines = list.map((e, i) =>
    (i + 1) + ". " + (e.date || "—") + ": معالمك " + e.mineEarned +
    " من 3 مقابل " + e.snapEarned + " من 3 — أسبق في " +
    (e.ahead || 0) + "، زميلك أسبق في " + (e.behind || 0) +
    "، تعادل " + (e.tied || 0));
  const streak =
    wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak(list);
  return "🗂️ سجل مقارنات معالم سلسلة الأسبقية المحلي (" +
    list.length + " مقارنة: أسبق في " + ahead +
    " معلما، زميلك أسبق في " + behind + "، تعادل " + tied +
    "):\n" + lines.join("\n") +
    "\n🔥 أطول سلسلة تقدم: " + streak.best +
    " مقارنة متتالية كنت فيها أسبق في معالم أكثر" +
    (streak.current ? "، وسلسلتك الحالية " + streak.current :
      "، ولا سلسلة حالية") +
    "\nسجل محلي على هذا الجهاز فقط، لا ترتيب عالمي.";
}
function wallMilestoneDatesStreakMilestonesCompareHistoryShareText(
    history, count) {
  // Shareable summary; empty history returns "" for the guard.
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.mineEarned) && Number.isFinite(e.snapEarned));
  if (!list.length) return "";
  return wallMilestoneDatesStreakMilestonesCompareHistoryText(list) +
    "\n" + count + " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function wallMilestoneDatesStreakMilestonesCompareHistoryClear(history) {
  // New empty array; input never mutated, progress untouched.
  return [];
}
// --- v5.5: dates streak milestones compare history poster ---
function posterWallMilestoneDatesStreakMilestonesCompareHistoryData(
    count, history) {
  // One-sheet printable poster of the local last-20 dates
  // streak milestones comparison history (latest 8).
  // Local-only, no global ranking; decorative non-QR
  // pattern. Empty/invalid history returns null so the
  // handler can explain how to start.
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.mineEarned) &&
    Number.isFinite(e.snapEarned));
  if (!list.length) return null;
  const ahead = list.reduce((s, e) => s + (e.ahead || 0), 0);
  const behind = list.reduce((s, e) => s + (e.behind || 0), 0);
  const tied = list.reduce((s, e) => s + (e.tied || 0), 0);
  const base = posterData(count);
  const features = ["🗂️ " + list.length + " مقارنة محفوظة: أسبق في " +
      ahead + " معلما، زميلك أسبق في " + behind + "، تعادل " + tied];
  list.slice(0, 8).forEach(e => {
    features.push((e.date || "—") + ": معالمك " + e.mineEarned +
      " من 3 مقابل " + e.snapEarned + " من 3 — أسبق في " +
      (e.ahead || 0) + "، زميلك أسبق في " + (e.behind || 0) +
      "، تعادل " + (e.tied || 0));
  });
  if (list.length > 8)
    features.push("و" + (list.length - 8) + " مقارنات أقدم في السجل");
  const streak =
    wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak(list);
  features.push("🔥 أطول سلسلة تقدم: " + streak.best +
    " مقارنة متتالية كنت فيها أسبق في معالم أكثر" +
    (streak.current ? "، والحالية " + streak.current : ""));
  features.push("🏅 الأسبق تاريخا في تحقيق معلم سلسلة 3/5/10 لأول مرة يتقدم");
  features.push("سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي");
  features.push(count + " كودا مشروحا بالعربية، يعمل دون إنترنت");
  return {...base,
    variant: "wall-milestone-dates-streak-milestones-compare-history",
    history: list,
    tagline: "🗂️ سجل مقارنات معالم سلسلة الأسبقية — أسبق في " +
      ahead + " معلما عبر " + list.length + " مقارنة",
    features,
    pattern: posterPattern(
      "poster-wall-milestone-dates-streak-milestones-" +
      "compare-history-" + list.length + "-" + ahead + "-" +
      behind + "-" + tied, 12)};
}
// --- v5.6: dates streak milestones compare history best streak ---
function wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak(
    history) {
  // Longest run of consecutive milestones comparisons where
  // you were ahead in more milestones than your classmate
  // (ahead > behind), plus the current run from the newest
  // entry backwards. History is stored newest first, so
  // chronological order is the reverse; a tie or loss
  // breaks the run. Pure; empty/invalid history returns
  // null. Local-only, no global ranking.
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.mineEarned) &&
    Number.isFinite(e.snapEarned) && Number.isFinite(e.ahead) &&
    Number.isFinite(e.behind));
  if (!list.length) return null;
  let best = 0, run = 0;
  [...list].reverse().forEach(e => {
    run = e.ahead > e.behind ? run + 1 : 0;
    if (run > best) best = run;
  });
  let current = 0;
  for (const e of list) {
    if (!(e.ahead > e.behind)) break;
    current++;
  }
  const wins = list.filter(e => e.ahead > e.behind).length;
  return {best, current, wins, total: list.length};
}
function wallMilestoneDatesStreakMilestonesCompareHistoryStreakText(
    history) {
  const s =
    wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak(history);
  if (!s)
    return "🔥 لا سلسلة تقدم بعد: استورد ملف معالم سلسلة " +
      "أسبقية زميل وستُحفظ المقارنة في سجلك المحلي وتبدأ سلسلتك.";
  return "🔥 أطول سلسلة تقدم في سجل مقارنات معالم سلسلة " +
    "الأسبقية: " + s.best +
    " مقارنة متتالية كنت فيها أسبق في معالم أكثر" +
    (s.current ? "، وسلسلتك الحالية " + s.current :
      "، ولا سلسلة حالية") +
    " (أسبق في " + s.wins + " من " + s.total + " مقارنة).\n" +
    "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي.";
}
// --- v5.7: dates streak milestones history streak share/poster ---
function wallMilestoneDatesStreakMilestonesCompareHistoryStreakShareText(
    history, count) {
  // Shareable streak summary; empty history returns "".
  if (!wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak(
      history)) return "";
  return wallMilestoneDatesStreakMilestonesCompareHistoryStreakText(
      history) + "\n" + count +
    " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakData(
    count, history) {
  // One-sheet printable poster of the local milestones
  // comparison history streak. Local-only, no global
  // ranking; decorative non-QR pattern. Empty/invalid
  // history returns null.
  const s =
    wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak(history);
  if (!s) return null;
  const base = posterData(count);
  const features = ["🔥 أطول سلسلة تقدم: " + s.best +
      " مقارنة متتالية كنت فيها أسبق في معالم أكثر",
    s.current ? "⏳ سلسلتك الحالية: " + s.current +
      " مقارنة متتالية، واصل التقدم" :
      "⏳ لا سلسلة حالية: المقارنة التالية بداية جديدة",
    "🏆 أسبق في " + s.wins + " من " + s.total + " مقارنة محفوظة",
    "🏅 الأسبق تاريخا في تحقيق معلم سلسلة 3/5/10 لأول مرة يتقدم",
    "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي",
    count + " كودا مشروحا بالعربية، يعمل دون إنترنت"];
  return {...base,
    variant: "wall-milestone-dates-streak-milestones-compare-history-streak",
    streak: s,
    tagline: "🔥 أطول سلسلة تقدم بمعالم السلسلة: " + s.best +
      " مقارنة متتالية",
    features,
    pattern: posterPattern(
      "poster-wall-milestone-dates-streak-milestones-" +
      "compare-history-streak-" + s.best + "-" + s.current +
      "-" + s.wins + "-" + s.total, 12)};
}
// --- v5.8: milestones history streak milestones 3/5/10 ---
function wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestones(history) {
  // Milestone badges for consecutive milestones comparisons
  // where you were ahead in more milestones, based on the
  // best local streak, with the date each milestone was
  // first earned (chronological scan; entries without a
  // valid date report earnedDate ""). Pure; empty/invalid
  // history returns null. Local-only, no global ranking.
  const s =
    wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak(history);
  if (!s) return null;
  const list = (Array.isArray(history) ? history : []).filter(e =>
    e && Number.isFinite(e.mineEarned) &&
    Number.isFinite(e.snapEarned) && Number.isFinite(e.ahead) &&
    Number.isFinite(e.behind));
  const dates = {};
  let run = 0;
  [...list].reverse().forEach(e => {
    run = e.ahead > e.behind ? run + 1 : 0;
    [3, 5, 10].forEach(t => {
      if (run === t && !(t in dates))
        dates[t] = /^\d{4}-\d{2}-\d{2}$/.test(e.date || "") ?
          e.date : "";
    });
  });
  return [3, 5, 10].map(target => ({target,
    label: "سلسلة تقدم معالم " + target + " متتالية",
    earned: s.best >= target,
    earnedDate: s.best >= target ? (dates[target] || "") : "",
    remaining: Math.max(0, target - s.best),
    countdown: s.best >= target ? 0 :
      Math.max(0, target - s.current)}));
}
function wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesText(history) {
  const list = wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestones(history);
  if (!list)
    return "🏅 لا معالم سلسلة تقدم معالم بعد: استورد " +
      "ملف معالم سلسلة أسبقية زميل وستُحفظ المقارنة " +
      "في سجلك المحلي وتبدأ سلسلتك.";
  const s =
    wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak(history);
  const lines = list.map(m => (m.earned ? "🏅 " : "🔒 ") +
    m.label + (m.earned ? wallMilestoneEarnedSuffix(m) :
      " — باقي " + m.remaining + " تقدم متتالٍ لأطول سلسلة" +
      (m.countdown ? "، ومن سلسلتك الحالية " + s.current +
        " باقي " + m.countdown : "")));
  const next = list.find(m => !m.earned);
  return "🏅 معالم سلسلة التقدم في سجل مقارنات معالم " +
    "سلسلة الأسبقية (أطول سلسلة " + s.best +
    "، الحالية " + s.current + "):\n" +
    lines.join("\n") + "\n" +
    (next ? "⏳ المعلم القادم: " + next.label + " — باقي " +
      next.countdown + " تقدم متتالٍ من سلسلتك الحالية.\n" :
      "🎉 حققت كل معالم سلسلة تقدم معالم السلسلة.\n") +
    "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي.";
}
function wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesShareText(history, count) {
  // Shareable milestones summary; empty history returns "".
  if (!wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestones(history)) return "";
  return wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesText(history) + "\n" +
    count + " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesData(
    count, history) {
  // One-sheet printable milestones poster. Local-only, no
  // global ranking; decorative non-QR pattern. Empty or
  // invalid history returns null.
  const list = wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestones(history);
  if (!list) return null;
  const s =
    wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak(history);
  const earned = list.filter(m => m.earned).length;
  const base = posterData(count);
  const features = list.map(m => (m.earned ? "🏅 " : "🔒 ") +
      m.label + (m.earned ? wallMilestoneEarnedSuffix(m) :
        " — باقي " + m.remaining + " تقدم متتالٍ"))
    .concat(["🔥 أطول سلسلة تقدم: " + s.best +
        " مقارنة متتالية، والحالية " + s.current,
      "🏅 الأسبق تاريخا في تحقيق المعلم لأول مرة يتقدم",
      "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي",
      count + " كودا مشروحا بالعربية، يعمل دون إنترنت"]);
  return {...base,
    variant: "wall-milestone-dates-streak-milestones-compare-history-streak-milestones",
    milestones: list,
    tagline: "🏅 معالم سلسلة تقدم معالم السلسلة: " + earned +
      " من 3 محققة (3/5/10)",
    features,
    pattern: posterPattern(
      "poster-wall-milestone-dates-streak-milestones-" +
      "compare-history-streak-milestones-" +
      earned + "-" + s.best + "-" + s.current, 12)};
}
// --- v5.9: milestones history streak milestones export/import/compare ---
function wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesExport(history, count, dateStr) {
  // Downloadable JSON of 3/5/10 milestones-history streak
  // milestones. Pure; empty/invalid history returns "".
  // Missing earning dates stay "" with dateRecorded false,
  // never invented.
  const list = wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestones(history);
  if (!list) return "";
  const st = wallMilestoneDatesStreakMilestonesCompareHistoryBestStreak(history);
  return JSON.stringify({app: "obd-arabic",
    kind: "wall-milestone-dates-streak-milestones-compare-history-streak-milestones",
    exported: dateStr || "", codes: count, localOnly: true,
    bestStreak: st.best, currentStreak: st.current,
    wins: st.wins, comparisons: st.total,
    earned: list.filter(m => m.earned).length, total: 3,
    milestones: list.map(m => ({target: m.target,
      label: m.label, earned: !!m.earned,
      earnedDate: m.earned ? (m.earnedDate || "") : "",
      dateRecorded: !!(m.earned && m.earnedDate),
      remaining: m.remaining, countdown: m.countdown}))}, null, 2);
}
function wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesImport(text) {
  // Validate an exported milestones-history streak
  // milestones JSON file. Pure; foreign/invalid files
  // return null. Earned counts recomputed; dates never
  // invented. Read-only.
  let o; try { o = JSON.parse(text); } catch (e) { return null; }
  if (!o || o.app !== "obd-arabic" ||
      o.kind !== "wall-milestone-dates-streak-milestones-compare-history-streak-milestones" ||
      o.localOnly !== true || !Array.isArray(o.milestones))
    return null;
  const byTarget = {};
  o.milestones.forEach(m => {
    if (m && [3, 5, 10].includes(m.target)) byTarget[m.target] = m;
  });
  if (![3, 5, 10].every(x => byTarget[x])) return null;
  const milestones = [3, 5, 10].map(target => {
    const m = byTarget[target];
    const date = (typeof m.earnedDate === "string" &&
      /^\d{4}-\d{2}-\d{2}$/.test(m.earnedDate)) ? m.earnedDate : "";
    return {target, label: "سلسلة تقدم معالم " + target + " متتالية",
      earned: !!m.earned, earnedDate: m.earned ? date : "",
      dateRecorded: !!(m.earned && date),
      remaining: Math.max(0, Number(m.remaining) || 0),
      countdown: Math.max(0, Number(m.countdown) || 0)};
  });
  return {exported: typeof o.exported === "string" ? o.exported : "",
    bestStreak: Math.max(0, Number(o.bestStreak) || 0),
    currentStreak: Math.max(0, Number(o.currentStreak) || 0),
    earned: milestones.filter(m => m.earned).length, total: 3,
    milestones};
}
function wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareText(history, snap) {
  // Side-by-side milestones-history streak milestones vs
  // classmate. Earlier first-earning date wins; missing
  // dates stated, never invented. Local-only, progress
  // and history untouched.
  if (!snap) return "";
  const mine = wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestones(history);
  const lines = snap.milestones.map((m, i) => {
    const a = mine ? mine[i] : null;
    const mineTxt = !a ? "لا سجل بعد" : a.earned ?
      (a.earnedDate || "محققة (تاريخ غير مسجل)") :
      "لم تُحقق (باقي " + a.remaining + ")";
    const theirTxt = m.earned ?
      (m.earnedDate || "محققة (تاريخ غير مسجل)") :
      "لم تُحقق (باقي " + m.remaining + ")";
    let verdict = "تعادل 🤝";
    if (a && a.earned && m.earned && a.earnedDate && m.earnedDate)
      verdict = a.earnedDate < m.earnedDate ? "أنت أسبق 🏆" :
        a.earnedDate > m.earnedDate ? "زميلك أسبق 🏆" : verdict;
    else if ((a && a.earned) !== m.earned)
      verdict = (a && a.earned) ? "أنت أسبق 🏆" : "زميلك أسبق 🏆";
    return "🏅 " + m.label + ": أنت " + mineTxt +
      " | زميلك " + theirTxt + " — " + verdict;
  });
  const mineEarned = mine ? mine.filter(m => m.earned).length : 0;
  return "🏅 مقارنة معالم سلسلة تقدم معالم السلسلة جنبا إلى جنب:\n" +
    "معالم محققة: أنت " + mineEarned + " من 3 | زميلك " +
    snap.earned + " من 3\n" + lines.join("\n") +
    "\nمقارنة محلية للعرض فقط، لا ترتيب عالمي، " +
    "ولم يُمس تقدمك أو سجل مقارناتك.";
}
// --- v6.0: milestones compare share text + poster ---
function wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareShareText(history, snap, count) {
  // Shareable side-by-side comparison; no imported snapshot
  // returns "" so the handler can ask for an import first.
  // Missing dates stated, never invented. Local-only.
  if (!snap) return "";
  return wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareText(history, snap) +
    "\n" + count + " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareData(
    count, history, snap) {
  // One-sheet printable comparison poster. Local-only, no
  // global ranking; decorative non-QR pattern. No imported
  // snapshot returns null.
  if (!snap) return null;
  const mine = wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestones(history);
  const mineEarned = mine ? mine.filter(m => m.earned).length : 0;
  const lines = wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareText(history, snap)
    .split("\n").slice(2, 5);
  const base = posterData(count);
  const features = lines.concat([
    "🏅 الأسبق تاريخا في تحقيق المعلم لأول مرة يتقدم",
    "مقارنة محلية للعرض فقط، لا ترتيب عالمي، ولم يُمس تقدمك",
    count + " كودا مشروحا بالعربية، يعمل دون إنترنت"]);
  return {...base,
    variant: "wall-milestone-dates-streak-milestones-compare-history-streak-milestones-compare",
    milestones: snap.milestones,
    tagline: "🏅 مقارنة معالم سلسلة تقدم معالم السلسلة: أنت " +
      mineEarned + " من 3 | زميلك " + snap.earned + " من 3",
    features,
    pattern: posterPattern(
      "poster-wall-milestone-dates-streak-milestones-" +
      "compare-history-streak-milestones-compare-" +
      mineEarned + "-" + snap.earned, 12)};
}
function wallStreakMilestonesText(history) {
  const list = wallStreakMilestones(history);
  if (!list)
    return "🏅 لا معالم سلسلة بعد: استورد ملف جدار زميل " +
      "وستُحفظ المقارنة في سجلك المحلي وتبدأ سلسلتك.";
  const s = wallHistoryBestStreak(history);
  const lines = list.map(m => (m.earned ? "🏅 " : "🔒 ") +
    m.label + (m.earned ? wallMilestoneEarnedSuffix(m) :
      " — باقي " + m.remaining + " تقدم متتالٍ"));
  return "🏅 معالم سلسلة تقدم مقارنات الجدارين (أطول سلسلة " +
    s.best + "):\n" + lines.join("\n") + "\n" +
    wallMilestoneCountdownText(history) +
    "\nسجل محلي على هذا الجهاز فقط، لا ترتيب عالمي.";
}
// --- v3.9: wall streak milestones share text + poster ---
function wallStreakMilestonesShareText(history, count) {
  // Shareable milestones summary. Pure; empty history
  // returns "" so the handler can explain how to start.
  if (!wallStreakMilestones(history)) return "";
  return wallStreakMilestonesText(history) + "\n" + count +
    " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallStreakMilestonesData(count, history) {
  // One-sheet printable milestones poster. Local-only, no
  // global ranking; decorative non-QR pattern. Empty or
  // invalid history returns null.
  const list = wallStreakMilestones(history);
  if (!list) return null;
  const s = wallHistoryBestStreak(history);
  const earned = list.filter(m => m.earned).length;
  const base = posterData(count);
  const features = list.map(m => (m.earned ? "🏅 " : "🔒 ") +
      m.label + (m.earned ? wallMilestoneEarnedSuffix(m) :
        " — باقي " + m.remaining + " تقدم متتالٍ"))
    .concat([wallMilestoneCountdownText(history),
      "🔥 أطول سلسلة تقدم: " + s.best +
        " مقارنة متتالية تقدمت فيها",
      "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي",
      count + " كودا مشروحا بالعربية، يعمل دون إنترنت"]);
  return {...base, variant: "wall-streak-milestones",
    milestones: list, streak: s,
    tagline: "🏅 معالم محققة: " + earned + " من 3 (3/5/10)",
    features,
    pattern: posterPattern("poster-wall-streak-milestones-" +
      s.best + "-" + earned, 12)};
}
// --- v4.0: wall milestone countdown (local) ---
function wallMilestoneCountdown(history) {
  // How many consecutive comparison wins from now reach the
  // next unearned 3/5/10 milestone, counting the current run
  // (a broken run restarts the countdown). Pure; empty or
  // invalid history returns null. Local-only, no ranking.
  const s = wallHistoryBestStreak(history);
  if (!s) return null;
  const earned = [3, 5, 10].filter(t => s.best >= t).length;
  const nextTarget = [3, 5, 10].find(t => s.best < t) || null;
  return {best: s.best, current: s.current, earned,
    nextTarget, allEarned: nextTarget === null,
    needed: nextTarget === null ? 0 :
      Math.max(1, nextTarget - s.current)};
}
function wallMilestoneCountdownText(history) {
  const c = wallMilestoneCountdown(history);
  if (!c)
    return "⏳ لا عد تنازلي بعد: استورد ملف جدار زميل " +
      "وستُحفظ المقارنة في سجلك المحلي ويبدأ العد.";
  if (c.allEarned)
    return "⏳ كل معالم السلسلة محققة (3/5/10) — " +
      "أطول سلسلة " + c.best + " تقدم متتالٍ 🏆";
  return "⏳ العد التنازلي للمعلم القادم: باقي " + c.needed +
    " تقدم متتالٍ من الآن لمعلم سلسلة " + c.nextTarget +
    (c.current ? " (سلسلتك الحالية " + c.current + ")" :
      " (لا سلسلة حالية، العد يبدأ من المقارنة القادمة)") + ".";
}
// --- v4.1: milestone countdown share text + poster ---
function wallMilestoneCountdownShareText(history, count) {
  // Shareable countdown summary. Pure; empty history
  // returns "" so the handler can explain how to start.
  const c = wallMilestoneCountdown(history);
  if (!c) return "";
  return wallMilestoneCountdownText(history) + "\n" +
    "🏅 معالم محققة: " + c.earned +
    " من 3 (3/5/10 تقدم متتالٍ)، أطول سلسلة " + c.best +
    ".\nسجل محلي على هذا الجهاز فقط، لا ترتيب عالمي.\n" +
    count +
    " كودا مشروحا بالعربية، يعمل دون إنترنت: " +
    "https://anasa707.github.io/obd-arabic/";
}
function posterWallMilestoneCountdownData(count, history) {
  // One-sheet printable countdown poster. Local-only, no
  // global ranking; decorative non-QR pattern. Empty or
  // invalid history returns null.
  const c = wallMilestoneCountdown(history);
  if (!c) return null;
  const base = posterData(count);
  const features = [wallMilestoneCountdownText(history),
    "🔥 أطول سلسلة تقدم: " + c.best +
      " مقارنة متتالية تقدمت فيها",
    c.current ? "🔥 سلسلتك الحالية: " + c.current +
      " مقارنة متتالية" : "لا سلسلة حالية — المقارنة القادمة فرصتك",
    "🏅 معالم محققة: " + c.earned + " من 3 (3/5/10 تقدم متتالٍ)",
    "سجل محلي على هذا الجهاز فقط، لا ترتيب عالمي",
    count + " كودا مشروحا بالعربية، يعمل دون إنترنت"];
  return {...base, variant: "wall-milestone-countdown",
    countdown: c,
    tagline: c.allEarned ?
      "⏳ كل معالم السلسلة محققة (3/5/10) 🏆" :
      "⏳ باقي " + c.needed + " تقدم متتالٍ لمعلم سلسلة " +
        c.nextTarget,
    features,
    pattern: posterPattern("poster-wall-milestone-countdown-" +
      c.best + "-" + c.current + "-" + c.needed, 12)};
}
function wallHistoryClear(history) {
  // Returns the cleared history (always a new empty array).
  // Pure: the input array is never mutated; only the history
  // key is cleared by the handler, progress itself is untouched.
  return Array.isArray(history) ? [] : [];
}
function weeklyChallenge(dateStr) {
  const d = new Date(String(dateStr) + "T00:00:00Z");
  const monday = new Date(d);
  monday.setUTCDate(d.getUTCDate() - ((d.getUTCDay() + 6) % 7));
  const weekKey = monday.toISOString().slice(0, 10);
  let h = 2166136261;
  for (const ch of "week-" + weekKey) { h ^= ch.codePointAt(0); h = Math.imul(h, 16777619); }
  const systems = Object.keys(SYSTEMS);
  const system = systems[Math.abs(h) % systems.length];
  return {weekKey, system, systemAr: SYSTEMS[system], target: 15,
    text: "تحدي أسبوع " + weekKey + ": أجب عن 15 سؤالا وراجع أكواد نظام " +
      SYSTEMS[system] + " في مستكشف السيارة واختباره المصغر."};
}
// --- Arabic typo-tolerant (fuzzy) search ---
function foldArabic(s) {
  return norm(s).replace(/[ؤ]/g, "و").replace(/[ئ]/g, "ي")
    .replace(/[ءـ]/g, "").replace(/(.)\1{2,}/g, "$1$1");
}
function editDistance(a, b, limit) {
  if (Math.abs(a.length - b.length) > limit) return limit + 1;
  let prev = Array.from({length: b.length + 1}, (_, i) => i);
  for (let i = 1; i <= a.length; i++) {
    const cur = [i]; let rowMin = i;
    for (let j = 1; j <= b.length; j++) {
      cur[j] = Math.min(prev[j] + 1, cur[j - 1] + 1,
        prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      rowMin = Math.min(rowMin, cur[j]);
    }
    if (rowMin > limit) return limit + 1;
    prev = cur;
  }
  return prev[b.length];
}
function fuzzyWordMatch(token, word) {
  const t = foldArabic(token), w = foldArabic(word);
  if (!t || !w) return false;
  if (w.includes(t) || t.includes(w)) return true;
  const limit = t.length >= 7 ? 2 : t.length >= 4 ? 1 : 0;
  return limit > 0 && editDistance(t, w, limit) <= limit;
}
function fuzzyTokenInHay(token, hay) {
  if (hay.includes(token)) return true;
  if (token.length < 4) return false;
  return hay.split(/\s+/).some(w => w.length >= 3 && fuzzyWordMatch(token, w));
}
function searchCodes(query, system, severity, limit, offset) {
  const aliases = dialectMatches(query);
  const aliasCodes = new Set(aliases.flatMap(a => a.codes));
  let tokens = norm(query || "").split(/\s+/).filter(Boolean);
  let phrases = [];
  if (aliases.length) {
    const slangTokens = new Set(aliases.flatMap(a => norm(a.slang).split(/\s+/)));
    tokens = tokens.filter(t => !slangTokens.has(t));
    phrases = [...new Set(aliases.flatMap(a => a.terms.map(t => norm(t))))];
  }
  const aliasSystems = new Set(aliases.map(a => a.system));
  const scored = [];
  for (const r of DATA) {
    if (system && r.system !== system) continue;
    if (severity && r.severity !== severity) continue;
    const hay = r._h || norm([r.code, r.title_en, r.title_ar, r.system,
      SYSTEMS[r.system] || "", r.common_causes.join(" "),
      r.suggested_first_checks.join(" ")].join(" "));
    if (aliases.length) {
      const matched = phrases.filter(t => hay.includes(t)).length +
        tokens.filter(t => hay.includes(t)).length;
      if (aliasCodes.has(r.code)) scored.push([100 + matched, r]);
      else if (aliasSystems.has(r.system) && matched) scored.push([matched, r]);
    } else if (!tokens.length || tokens.every(t => hay.includes(t)))
      scored.push([0, r]);
  }
  let fuzzy = false;
  const codeLike = tokens.some(t => /^[pbcu][0-9a-f]{3,4}$/.test(t));
  if (!aliases.length && tokens.length && scored.length < 5 && !codeLike) {
    // Typo pass: only when exact search is nearly empty, so normal
    // searches stay fast and exact results always rank first.
    const seen = new Set(scored.map(x => x[1].code));
    for (const r of DATA) {
      if (seen.has(r.code)) continue;
      if (system && r.system !== system) continue;
      if (severity && r.severity !== severity) continue;
      const hay = r._h || norm([r.code, r.title_en, r.title_ar, r.system,
        SYSTEMS[r.system] || "", r.common_causes.join(" "),
        r.suggested_first_checks.join(" ")].join(" "));
      if (tokens.every(t => fuzzyTokenInHay(t, hay))) {
        scored.push([-1, r]); fuzzy = true;
      }
    }
  }
  const hits = scored.sort((a, b) => b[0] - a[0] ||
    a[1].code.localeCompare(b[1].code)).map(x => x[1]);
  const off = offset || 0, lim = limit || 60;
  return {total: hits.length, shown: hits.slice(off, off + lim),
    hasMore: hits.length > off + lim, aliases, fuzzy};
}


// --- Saudi workshop dialect aliases: slang -> standard terms/systems/codes ---
const DIALECT_ALIASES = [
 {slang:"بواجي", terms:["شمعات","إشعال"], system:"ignition", codes:["P0300","P0301"], note:"البواجي هي شمعات الاحتراق؛ تقطيعها يظهر غالبا أكواد اختلال P030x."},
 {slang:"كويلات", terms:["ملفات","إشعال"], system:"ignition", codes:["P0351","P0300"], note:"الكويل هو ملف الإشعال لكل أسطوانة."},
 {slang:"حساس القربة", terms:["MAF","تدفق الهواء"], system:"air_intake", codes:["P0101","P0102"], note:"حساس القربة في الورش هو حساس تدفق الهواء MAF."},
 {slang:"قربة الهواء", terms:["MAF","سحب الهواء"], system:"air_intake", codes:["P0101"], note:"قربة/علبة فلتر الهواء ومسار السحب قبل حساس MAF."},
 {slang:"بلف الحرارة", terms:["ثرموستات","حرارة"], system:"cooling", codes:["P0128","P0125"], note:"بلف الحرارة هو الثرموستات المنظم لحرارة المحرك."},
 {slang:"طرمبة بنزين", terms:["مضخة وقود","ضغط الوقود"], system:"fuel_system", codes:["P0230","P0087"], note:"طرمبة البنزين هي مضخة الوقود في الخزان غالبا."},
 {slang:"صفاية بنزين", terms:["فلتر وقود"], system:"fuel_system", codes:["P0087","P0171"], note:"الصفاية هي فلتر الوقود؛ انسدادها يضعف الضغط تحت الحمل."},
 {slang:"بخاخات", terms:["بخاخ","حقن"], system:"fuel_system", codes:["P0201","P0171"], note:"البخاخات هي حاقنات الوقود لكل أسطوانة."},
 {slang:"الثلاجة", terms:["خانق","بوابة"], system:"air_intake", codes:["P0121","P0505"], note:"الثلاجة في عامية الورش السعودية هي جسم/بوابة الخانق غالبا."},
 {slang:"دعسة بنزين", terms:["خانق","دواسة"], system:"air_intake", codes:["P0121","P0220"], note:"دعسة البنزين الإلكترونية وحساسات موضعها والخانق."},
 {slang:"حساس كرنك", terms:["كرنك","CKP"], system:"engine", codes:["P0335","P0336"], note:"حساس الكرنك يقرأ موضع وسرعة عمود المرفق."},
 {slang:"حساس كام", terms:["كام","CMP"], system:"engine", codes:["P0340","P0016"], note:"حساس الكام يقرأ موضع عمود الكامات وتوقيته."},
 {slang:"دينمو", terms:["شحن","جهد"], system:"electrical", codes:["P0562","P0620"], note:"الدينمو هو مولد الشحن؛ ضعفه يخفض جهد النظام."},
 {slang:"سلف", terms:["تدوير","تشغيل"], system:"electrical", codes:["P0615","P0562"], note:"السلف هو بادئ التشغيل الذي يدير المحرك."},
 {slang:"رديتر", terms:["تبريد","سائل التبريد"], system:"cooling", codes:["P0117","P2181"], note:"الرديتر هو مشعاع تبريد المحرك."},
 {slang:"مروحة الرديتر", terms:["مروحة","تبريد"], system:"cooling", codes:["P0480","P0691"], note:"مراوح التبريد الكهربائية ودوائر تحكمها."},
 {slang:"دبة التلوث", terms:["محول حفاز","كفاءة"], system:"emissions", codes:["P0420","P0430"], note:"دبة التلوث هي المحول الحفاز في العادم."},
 {slang:"شكمان", terms:["عادم"], system:"emissions", codes:["P0420","P0131"], note:"الشكمان هو منظومة العادم كاملة."},
 {slang:"حساس الشكمان", terms:["أكسجين","O2"], system:"emissions", codes:["P0131","P0135"], note:"حساس الشكمان هو حساس الأكسجين في العادم."},
 {slang:"قير", terms:["ملفات التبديل","زيت القير"], system:"transmission", codes:["P0700","P0894"], note:"القير هو ناقل الحركة الأوتوماتيكي/اليدوي."},
 {slang:"نتعة القير", terms:["تبديل","انزلاق"], system:"transmission", codes:["P0894","P0730"], note:"النتعة عند التبديل: ابدأ بزيت القير وأكواد المحرك والقير معا."},
 {slang:"كلتش", terms:["قابض","كلتش"], system:"transmission", codes:["P0900","P0830"], note:"الكلتش هو القابض ومشغله ودواسته."},
 {slang:"لمبة المكينة", terms:["فحص المحرك","MIL"], system:"engine", codes:["P0300"], note:"لمبة المكينة/تشيك إنجن تعني كودا مخزنا يجب قراءته لا تخمينه."},
 {slang:"تشيك انجن", terms:["فحص المحرك"], system:"engine", codes:["P0300"], note:"تشيك إنجن هي لمبة فحص المحرك؛ اقرأ الكود أولا."},
 {slang:"تقطيع", terms:["اختلال","احتراق"], system:"ignition", codes:["P0300","P0301"], note:"التقطيع غالبا اختلال احتراق: بواجي وكويلات ووقود وهواء."},
 {slang:"تفتفة", terms:["اختلال","خمول"], system:"ignition", codes:["P0300","P0505"], note:"التفتفة عند الوقوف: اختلال أو تسرب هواء أو خانق متسخ."},
 {slang:"صرفية بنزين", terms:["خليط","استهلاك"], system:"fuel_system", codes:["P0172","P0128"], note:"صرفية عالية: خليط غني أو محرك لا يسخن أو حساس هواء."},
 {slang:"ضعف عزم", terms:["عزم","MAF"], system:"air_intake", codes:["P0101","P0299"], note:"ضعف العزم/الخنقة: هواء ووقود وعادم وتوقيت."},
 {slang:"خنقة", terms:["خانق","هواء"], system:"air_intake", codes:["P0121","P0101"], note:"الخنقة عند الدعس: خانق وهواء ووقود وعادم مسدود."},
 {slang:"ريحة بنزين", terms:["بخار الوقود","EVAP"], system:"emissions", codes:["P0442","P0455"], note:"رائحة بنزين: تسرب EVAP أو غطاء خزان أو خط وقود؛ عالج التسرب الظاهر فورا."},
 {slang:"غطاء التانكي", terms:["غطاء الوقود","EVAP"], system:"emissions", codes:["P0442","P0457"], note:"غطاء التانكي غير المحكم سبب شائع لأكواد EVAP."},
 {slang:"حساس الكفرات", terms:["ضغط الإطارات","TPMS"], system:"chassis", codes:["C0750","C0755"], note:"حساس الكفرات يراقب ضغط الإطار لاسلكيا."},
 {slang:"فحمات", terms:["فرامل","مكابح"], system:"chassis", codes:["C0035"], note:"الفحمات هي وسائد/أقمشة الفرامل؛ لا كود مباشر لتآكلها غالبا، افحصها بصريا."},
 {slang:"هوبات", terms:["فرامل","أقراص"], system:"chassis", codes:["C0035"], note:"الهوبات هي أقراص الفرامل؛ اهتزازها عند الفرملة فحص ميكانيكي لا كود."},
 {slang:"ايرباق", terms:["وسائد","SRS"], system:"body", codes:["B0001","B0010"], note:"الإيرباق هو الوسائد الهوائية SRS؛ دوائرها لفني مؤهل فقط."},
 {slang:"دركسون", terms:["توجيه","EPS"], system:"chassis", codes:["C0569"], note:"الدركسون هو عجلة/منظومة التوجيه المعزز كهربائيا."},
 {slang:"توربو", terms:["شحن","ضغط الشحن"], system:"air_intake", codes:["P0299","P0045"], note:"التوربو يشحن الهواء؛ راقب ضغط الشحن المطلوب والفعلي."},
 {slang:"سخانات الديزل", terms:["سخان","ديزل"], system:"electrical", codes:["P0670","P0671","P0380"], note:"سخانات/شمعات توهج الديزل تساعد التشغيل البارد."},
 {slang:"ما تشتغل", terms:["تشغيل","كرنك"], system:"electrical", codes:["P0335","P0562"], note:"لا يعمل: بطارية وسلف وإشارة كرنك ووقود وشرارة بترتيب."},
 {slang:"حرارة ترتفع", terms:["حرارة","تبريد"], system:"cooling", codes:["P0117","P0217"], note:"حرارة مرتفعة: توقف بأمان ولا تفتح غطاء الرديتر ساخنا أبدا."},
 {slang:"زيت القير", terms:["زيت ناقل","حرارة الزيت"], system:"transmission", codes:["P0710","P0897"], note:"زيت القير مستوى وحالة وحرارة قبل إدانة الملفات."}
];
function dialectMatches(query) {
  const q = norm(query || "");
  if (!q) return [];
  return DIALECT_ALIASES.filter(a => {
    const slang = norm(a.slang);
    if (q.includes(slang) || (q.length >= 3 && slang.includes(q))) return true;
    // Typo in the slang itself, e.g. بواجيي or طرمبه بنزينن.
    // Every slang word must match a query token, so بنزينن alone
    // does not pull in every alias containing بنزين.
    const qTokens = q.split(/\s+/).filter(t => t.length >= 3);
    return slang.split(/\s+/).every(w => qTokens.some(t =>
      fuzzyWordMatch(t, w) &&
      editDistance(foldArabic(t), foldArabic(w), 2) <=
        (Math.max(t.length, w.length) >= 7 ? 2 : 1)));
  });
}
// --- Spaced repetition (SM-2 lite) for flashcards ---
function srsAddDays(dateStr, days) {
  const d = new Date(Date.parse(dateStr + "T00:00:00Z") + days * 86400000);
  return d.toISOString().slice(0, 10);
}
function gradeSrs(card, quality, todayStr) {
  card = card || {};
  const q = Math.max(0, Math.min(5, Math.round(quality)));
  let reps = card.reps || 0, ease = card.ease || 2.5,
      interval = card.intervalDays || 0, lapses = card.lapses || 0;
  if (q < 3) { reps = 0; interval = 1; lapses++; ease = Math.max(1.3, ease - 0.2); }
  else {
    reps++;
    interval = reps === 1 ? 1 : reps === 2 ? 6 :
      Math.max(1, Math.round(interval * ease));
    ease = Math.max(1.3, ease + (0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)));
  }
  return {code: card.code, reps, ease: Math.round(ease * 100) / 100,
    intervalDays: interval, lapses, due: srsAddDays(todayStr, interval),
    lastGrade: q, lastReview: todayStr};
}
function srsDueQueue(state, todayStr, limit) {
  return Object.values(state || {})
    .filter(c => c && c.code && c.due && c.due <= todayStr)
    .sort((a, b) => a.due.localeCompare(b.due) || (b.lapses || 0) - (a.lapses || 0))
    .slice(0, limit || 20).map(c => c.code);
}
function srsStats(state, todayStr) {
  const cards = Object.values(state || {}).filter(c => c && c.code);
  const due = cards.filter(c => c.due && c.due <= todayStr).length;
  const learned = cards.filter(c => (c.reps || 0) >= 2).length;
  const nextDue = cards.filter(c => c.due && c.due > todayStr)
    .map(c => c.due).sort()[0] || "";
  return {total: cards.length, due, learned, nextDue};
}
function flashcardFor(code) {
  const rec = DATA.find(r => r.code === code);
  if (!rec) return null;
  return {code: rec.code, front: rec.code + " — ما معناه وأول فحص له؟",
    back: rec.title_ar + " | أول فحص: " + rec.suggested_first_checks[0] +
      " | سبب شائع: " + rec.common_causes[0]};
}
// --- Local progress export / import / reset (whitelisted keys only) ---
const PROGRESS_KEYS = ["obd-favs","obd-history","obd-report","obd-quiz",
  "obd-streak","obd-flash","obd-lessons","obd-lesson-quiz","obd-sessions",
  "obd-garage-board","obd-theme","obd-srs","obd-snapshot","obd-guess",
  "obd-duel","obd-daily-guess","obd-daily-history","obd-tournament",
  "obd-champions","obd-wall-compare-history",
  "obd-milestone-dates-compare-history",
  "obd-dates-streak-milestones-compare-history"];
function exportProgress(data, dateStr) {
  const out = {};
  for (const k of PROGRESS_KEYS)
    if (data && data[k] !== undefined) out[k] = data[k];
  return {app: "obd-arabic-progress", version: 1,
    exportedAt: dateStr || "", data: out};
}
function validateProgress(obj) {
  const errors = [];
  if (!obj || typeof obj !== "object" || Array.isArray(obj))
    return {ok: false, data: {}, errors: ["الملف ليس كائن JSON صالحا"]};
  if (obj.app !== "obd-arabic-progress")
    errors.push("هذا ليس ملف تقدم من OBD Arabic");
  if (!obj.data || typeof obj.data !== "object" || Array.isArray(obj.data))
    errors.push("لا توجد بيانات تقدم داخل الملف");
  const data = {};
  if (!errors.length) {
    const arrayKeys = ["obd-favs","obd-history","obd-report","obd-lessons",
      "obd-sessions","obd-garage-board","obd-daily-history","obd-champions",
      "obd-wall-compare-history","obd-milestone-dates-compare-history",
      "obd-dates-streak-milestones-compare-history"];
    for (const k of PROGRESS_KEYS) {
      if (obj.data[k] === undefined) continue;
      if (arrayKeys.includes(k) && !Array.isArray(obj.data[k])) {
        errors.push(k + " يجب أن يكون قائمة"); continue;
      }
      if (k === "obd-theme" && !["dark","light",""].includes(obj.data[k])) {
        errors.push("قيمة المظهر غير صالحة"); continue;
      }
      data[k] = obj.data[k];
    }
    if (!Object.keys(data).length) errors.push("الملف لا يحوي أي تقدم معروف");
  }
  return {ok: !errors.length, data, errors};
}
// --- Teacher / classroom printable exam ---
function makeExam(opts) {
  opts = opts || {};
  const rand = opts.rand || Math.random;
  const count = Math.max(5, Math.min(30, opts.count || 10));
  let pool = [], title = opts.title || "";
  if (opts.lessonId) {
    const lesson = LESSONS.find(l => l.id === opts.lessonId);
    if (!lesson) return null;
    const seedRecs = lesson.codes.map(c => DATA.find(r => r.code === c)).filter(Boolean);
    const systems = [...new Set(seedRecs.map(r => r.system))];
    pool = DATA.filter(r => systems.includes(r.system));
    title = title || ("اختبار درس: " + lesson.title);
  } else if (opts.system && SYSTEMS[opts.system]) {
    pool = DATA.filter(r => r.system === opts.system);
    title = title || ("اختبار أكواد نظام " + SYSTEMS[opts.system]);
  } else return null;
  if (pool.length < 4) return null;
  const types = ["meaning", "check", "cause"];
  const questions = [], used = new Set();
  let guard = 0;
  while (questions.length < Math.min(count, pool.length) && guard++ < 2000) {
    const rec = pool[Math.floor(rand() * pool.length)];
    if (used.has(rec.code)) continue;
    used.add(rec.code);
    const type = types[questions.length % types.length];
    const pick = r => type === "meaning" ? r.title_ar :
      type === "check" ? r.suggested_first_checks[0] : r.common_causes[0];
    const answer = pick(rec), options = [answer];
    let g2 = 0;
    while (options.length < 4 && g2++ < 600) {
      const candRec = pool[Math.floor(rand() * pool.length)];
      const cand = pick(candRec);
      // Quality pass: same-code-family near-duplicates (e.g. low vs high
      // titles sharing almost every word) make ambiguous questions.
      if (cand && candRec.code !== rec.code && !options.includes(cand) &&
          !options.some(o => tooSimilar(o, cand))) options.push(cand);
    }
    if (options.length < 4) continue;
    for (let i = options.length - 1; i > 0; i--) {
      const j = Math.floor(rand() * (i + 1));
      [options[i], options[j]] = [options[j], options[i]];
    }
    questions.push({code: rec.code, type,
      question: type === "meaning" ? "ما معنى الكود " + rec.code + "؟" :
        type === "check" ? "ما أول فحص مقترح للكود " + rec.code + " (" + rec.title_ar + ")؟" :
        "ما سبب شائع للكود " + rec.code + " (" + rec.title_ar + ")؟",
      options, answer,
      explanation: rec.code + " — " + rec.title_ar + ". سبب شائع: " +
        rec.common_causes[0] + ". أول فحص مقترح: " +
        rec.suggested_first_checks[0] + "."});
  }
  return {title, count: questions.length, questions,
    disclaimer: "اختبار تدريب صفي ودراسة ذاتية مولّد من موقع OBD Arabic، وليس اختبارا رسميا ولا معتمدا من SJAHI أو أي جهة."};
}
function examAnswerKey(exam) {
  if (!exam) return [];
  return exam.questions.map((q, i) => ({n: i + 1, code: q.code,
    answer: q.answer, letter: "أبجد"[q.options.indexOf(q.answer)] || "?"}));
}


// --- Exam quality: reject ambiguous (near-duplicate) distractors ---
function textSimilarity(a, b) {
  const toks = t => new Set(norm(String(t || "")).split(/\s+/).filter(w => w.length > 1));
  const A = toks(a), B = toks(b);
  if (!A.size || !B.size) return 0;
  let both = 0;
  for (const w of A) if (B.has(w)) both++;
  return both / Math.min(A.size, B.size);
}
function tooSimilar(a, b) {
  const na = norm(String(a || "")), nb = norm(String(b || ""));
  if (!na || !nb) return true;
  if (na === nb || na.includes(nb) || nb.includes(na)) return true;
  return textSimilarity(a, b) >= 0.6;
}
function examExplanations(exam) {
  if (!exam) return [];
  return exam.questions.map((q, i) => ({n: i + 1, code: q.code,
    answer: q.answer, explanation: q.explanation || ""}));
}
// --- Illustrative diagnostic case studies (training fiction, labelled) ---
const CASES = [
 {id:"lean-vacuum", title:"تقطيع عند الوقوف وخليط فقير في الصفين", vehicle:"سيدان V6 تدريبية",
  complaint:"العميل: المحرك يهتز عند الوقوف ويتحسن مع السرعة، ولمبة فحص المحرك مضيئة.",
  codes:["P0171","P0174"],
  steps:[
   {h:"الأكواد", t:"P0171 وP0174 معا: الخليط فقير في الصفين. سبب مشترك قبل الصفين أرجح من عطلين منفصلين: هواء غير مقاس، ضغط وقود، أو قراءة MAF."},
   {h:"الفحوصات", t:"تصحيح الوقود الطويل +18٪ عند الخمول وينخفض إلى +4٪ عند 2500 دورة. النمط يصرخ تسرب هواء: عند الخمول نسبة التسرب أكبر. فحص الدخان أظهر تسربا من خرطوم تهوية علبة المرافق المتشقق."},
   {h:"السبب الجذري", t:"خرطوم PCV متشقق يدخل هواء غير مقاس بعد حساس MAF. استُبدل الخرطوم، وعاد التصحيح قرب الصفر، ولم تعد الأكواد بعد رحلة اختبار."},
   {h:"الدرس", t:"قارن تصحيح الوقود عند الخمول والحمل قبل استبدال الحساسات؛ اتجاه التغير يفرّق تسرب الهواء عن ضعف الوقود."}]},
 {id:"misfire-coil", title:"اهتزاز ووميض لمبة: اختلال أسطوانة واحدة", vehicle:"هاتشباك 4 أسطوانات تدريبية",
  complaint:"العميل: اهتزاز واضح وفقدان عزم، ولمبة فحص المحرك تومض أحيانا.",
  codes:["P0302"],
  steps:[
   {h:"الأكواد", t:"P0302 اختلال في الأسطوانة 2 فقط، والوميض يعني اختلالا شديدا يهدد المحفز: خفف الحمل وتوقف بأمان."},
   {h:"الفحوصات", t:"عدادات الاختلال تتراكم في الأسطوانة 2 فقط. بُدّل ملف الإشعال 2 مع 3 فانتقل الاختلال إلى الأسطوانة 3، فثبت أن الملف هو المتهم لا الشمعة ولا البخاخ."},
   {h:"السبب الجذري", t:"ملف إشعال ضعيف تحت الحمل. استُبدل مع فحص الشمعة، واختفى الاختلال وعداداته."},
   {h:"الدرس", t:"التبديل بين الأسطوانات أرخص اختبار تأكيد: إن انتقل العطل مع القطعة فقد وجدتها دون تخمين."}]},
 {id:"thermostat", title:"حرارة لا تصل للطبيعي وصرفية مرتفعة", vehicle:"بيك أب تدريبي",
  complaint:"العميل: مؤشر الحرارة منخفض دائما في الشتاء والمدفأة ضعيفة.",
  codes:["P0128"],
  steps:[
   {h:"الأكواد", t:"P0128: حرارة سائل التبريد أقل من حرارة تنظيم الثرموستات بعد زمن كافٍ."},
   {h:"الفحوصات", t:"البيانات الحية: الحرارة تستقر عند 64°م في الطريق السريع وتنخفض مع السرعة، والمراوح لا تعمل. الحساس يقرأ بسلاسة فليس مقطوعا."},
   {h:"السبب الجذري", t:"ثرموستات عالق مفتوحا جزئيا. استُبدل مع سائل تبريد مطابق، واستقرت الحرارة قرب 90°م."},
   {h:"الدرس", t:"الحرارة المنخفضة عطل أيضا: ترفع الصرفية والانبعاثات وتؤخر دخول الحلقة المغلقة."}]},
 {id:"evap-cap", title:"لمبة بعد تعبئة الوقود", vehicle:"سيدان تدريبية",
  complaint:"العميل: ظهرت اللمبة بعد يوم من تعبئة الوقود، ولا أعراض قيادة.",
  codes:["P0455"],
  steps:[
   {h:"الأكواد", t:"P0455 تسرب كبير في نظام تبخر الوقود EVAP. أبسط سبب وأشهره: غطاء خزان غير محكم."},
   {h:"الفحوصات", t:"الغطاء وُجد غير مغلق حتى النقرة وحشوته متشققة. أُحكم الغطاء ومسح الكود بعد توثيقه، ثم أكملت المركبة دورات قيادة دون عودة."},
   {h:"السبب الجذري", t:"حشوة غطاء خزان تالفة. استُبدل الغطاء بمطابق، ولم يحتج النظام فكّا."},
   {h:"الدرس", t:"ابدأ بالأرخص والأسهل في EVAP: الغطاء أولا، ثم فحص الدخان إن عاد الكود."}]},
 {id:"catalyst", title:"كفاءة محفز منخفضة بعد إهمال تقطيع", vehicle:"SUV تدريبي",
  complaint:"العميل: لمبة مضيئة منذ أشهر، وقبلها كان تقطيع أُصلح متأخرا.",
  codes:["P0420","P0300"],
  steps:[
   {h:"الأكواد", t:"P0420 كفاءة محفز الصف 1 دون الحد، وفي السجل اختلال سابق P0300. الوقود غير المحترق يسخّن المحفز ويدمره."},
   {h:"الفحوصات", t:"لا تسرب عادم، والحساس الخلفي يتذبذب كالأمامي تقريبا بدل الثبات، وتصحيحات الوقود طبيعية: المحفز نفسه فقد قدرته."},
   {h:"السبب الجذري", t:"محفز تالف من اختلال مهمل. أُصلح سبب الاختلال أولا ثم استُبدل المحفز، وإلا تلف الجديد أيضا."},
   {h:"الدرس", t:"لا تستبدل المحفز قبل إصلاح ما قتله: تقطيع، خليط غني، أو زيت يحترق."}]},
 {id:"no-start-crank", title:"يدور ولا يشتغل فجأة", vehicle:"سيدان تدريبية",
  complaint:"العميل: المحرك يدور بالمبدئ ولا يشتغل، وكان سليما أمس.",
  codes:["P0335"],
  steps:[
   {h:"الأكواد", t:"P0335 دائرة حساس موضع عمود المرفق. دون إشارته لا تعرف وحدة التحكم موضع المحرك فلا إشعال ولا حقن."},
   {h:"الفحوصات", t:"أثناء التدوير سرعة المحرك في البيانات الحية صفر رغم دوران المحرك فعليا. الفيش سليم والتغذية موجودة، ومقاومة الحساس مفتوحة."},
   {h:"السبب الجذري", t:"حساس عمود مرفق تالف داخليا. استُبدل واشتغل المحرك فورا."},
   {h:"الدرس", t:"في عدم التشغيل راقب RPM أثناء التدوير: صفر مع دوران فعلي يوجهك لحساس الكرنك ودائرته."}]},
 {id:"charging", title:"أضواء تخفت وبطارية تفرغ", vehicle:"بيك أب تدريبي",
  complaint:"العميل: البطارية تفرغ كل يومين رغم أنها جديدة.",
  codes:["P0562"],
  steps:[
   {h:"الأكواد", t:"P0562 جهد نظام منخفض. البطارية الجديدة ضحية غالبا لا متهم."},
   {h:"الفحوصات", t:"جهد الشحن 12.1 فولت والمحرك يعمل بدل نحو 14. سير الملحقات مرتخٍ ومتشقق وينزلق تحت الحمل."},
   {h:"السبب الجذري", t:"سير منزلق لا يدير الدينمو بكفاءة. استُبدل السير والشداد، وعاد الشحن طبيعيا."},
   {h:"الدرس", t:"قس جهد الشحن قبل الحكم على البطارية، وافحص السير والشداد والأرضي."}]},
 {id:"trans-solenoid", title:"نتعة قوية وبقاء في غيار واحد", vehicle:"سيدان أوتوماتيك تدريبية",
  complaint:"العميل: نتعة عند التعشيق والقير لا يبدل فوق الثالث.",
  codes:["P0755","P0700"],
  steps:[
   {h:"الأكواد", t:"P0700 طلب لمبة من وحدة القير، وP0755 ملف تبديل B. الوضع الطارئ يثبّت غيارا لحماية القير."},
   {h:"الفحوصات", t:"مستوى الزيت وحالته سليمان. مقاومة ملف B مفتوحة مقارنة بمواصفة الدليل وبقية الملفات."},
   {h:"السبب الجذري", t:"ملف تبديل B تالف كهربائيا. استُبدل مع فلتر وزيت مطابق، وعاد التبديل طبيعيا."},
   {h:"الدرس", t:"P0700 وحده لا يشخص؛ اقرأ أكواد وحدة القير نفسها وافحص الزيت قبل فك أي شيء."}]},
 {id:"abs-wheel", title:"لمبة ABS بعد تغيير إطار", vehicle:"هاتشباك تدريبية",
  complaint:"العميل: لمبة ABS ظهرت بعد تركيب إطارات جديدة.",
  codes:["C0035"],
  steps:[
   {h:"الأكواد", t:"C0035 دائرة حساس سرعة العجلة الأمامية اليسرى. توقيت الظهور بعد عمل قرب العجلة دليل مهم."},
   {h:"الفحوصات", t:"سرعة العجلة اليسرى صفر في البيانات الحية والبقية متساوية. سلك الحساس مضغوط ومقطوع جزئيا قرب المساعد."},
   {h:"السبب الجذري", t:"سلك حساس تضرر أثناء العمل السابق. أُصلح السلك وثُبّت مساره، واختفت اللمبة."},
   {h:"الدرس", t:"اسأل دائما: ما آخر عمل أُجري على المركبة؟ كثير من الأعطال تبدأ من آخر يد لمستها."}]},
 {id:"maf-dirty", title:"ضعف عزم وخليط فقير تحت الحمل", vehicle:"SUV تدريبي",
  complaint:"العميل: ضعف تسارع في الطلوع وصرفية مرتفعة.",
  codes:["P0101","P0171"],
  steps:[
   {h:"الأكواد", t:"P0101 أداء حساس تدفق الهواء خارج النطاق مع خليط فقير: الهواء المقاس أقل من الحقيقي غالبا."},
   {h:"الفحوصات", t:"قراءة MAF عند الخمول معقولة لكنها لا تصعد بما يكفي مع الحمل، وعنصر الحساس مغطى بطبقة زيت من فلتر هواء مزيّت."},
   {h:"السبب الجذري", t:"حساس MAF ملوث. نُظّف بمنظف مخصص أو استُبدل حسب الدليل، وعادت القراءات والتصحيحات طبيعية."},
   {h:"الدرس", t:"قارن MAF المتوقع بحجم المحرك والدورات؛ قراءة خمول سليمة لا تبرئ الحساس تحت الحمل."}]},
 {id:"overheat-fan", title:"حرارة ترتفع في الزحام فقط", vehicle:"سيدان تدريبية",
  complaint:"العميل: الحرارة طبيعية في السريع وترتفع عند الوقوف في الزحام.",
  codes:["P0480"],
  steps:[
   {h:"الأكواد", t:"P0480 دائرة مرحل مروحة التبريد. النمط (زحام فقط) يشير لتدفق هواء لا لمضخة أو ثرموستات."},
   {h:"الفحوصات", t:"الحرارة 108°م والمروحة لا تدور. التغذية تصل للمرحل وأمر التشغيل موجود، لكن المرحل لا يمرر التيار للمروحة."},
   {h:"السبب الجذري", t:"مرحل مروحة تالف. استُبدل بمطابق، وعملت المروحة واستقرت الحرارة. تحذير: لا تفتح غطاء الرديتر والمحرك ساخن أبدا."},
   {h:"الدرس", t:"ظرف ظهور الحرارة نصف التشخيص: زحام فقط هواء، سريع فقط سائل أو انسداد غالبا."}]},
 {id:"network-battery", title:"أكواد شبكة كثيرة بعد بطارية ضعيفة", vehicle:"سيدان حديثة تدريبية",
  complaint:"العميل: لمبات كثيرة ظهرت معا بعد تشغيل بوصلة خارجية.",
  codes:["U0100","P0562"],
  steps:[
   {h:"الأكواد", t:"U0100 فقدان اتصال بوحدة المحرك مع جهد منخفض P0562. أكواد شبكة متزامنة كثيرة تشير لسبب مشترك: الجهد."},
   {h:"الفحوصات", t:"البطارية 10.8 فولت وأطرافها متأكسدة. بعد شحنها وتنظيف الأطراف ومسح الأكواد الموثقة لم يعد أي كود شبكة."},
   {h:"السبب الجذري", t:"جهد منخفض أسقط وحدات عن الشبكة لحظيا. البطارية استُبدلت لضعفها في اختبار الحمل."},
   {h:"الدرس", t:"قبل مطاردة أكواد U افحص البطارية والشحن والأرضي؛ الجهد الضعيف يصنع أشباحا شبكية."}]}
];
function caseById(id) { return CASES.find(c => c.id === id) || null; }
// --- Live-data simulator with fault injection (educational, deterministic) ---
const SIM_SCENARIOS = [
 {id:"normal", title:"سليم (مرجع)", note:"قيم مرجعية تقريبية لمحرك بنزين ساخن عند الخمول: دورات ثابتة، حرارة قرب 90، تصحيح وقود قرب الصفر.",
  base:{rpm:750, coolant:90, maf:3.2, stft:1, ltft:2}},
 {id:"vacuum-leak", title:"تسرب هواء سحب", note:"تصحيح وقود موجب كبير عند الخمول ودورات مرتفعة متذبذبة: هواء غير مقاس. قارن بسيناريو ضعف الوقود تحت الحمل في الحالات التدريبية.",
  base:{rpm:920, coolant:90, maf:2.6, stft:16, ltft:14}},
 {id:"misfire", title:"اختلال احتراق", note:"الدورات تهبط بانتظام مع كل اختلال، وتصحيح الوقود يرتفع لأن أكسجين غير محترق يصل للحساس. الوميض الحقيقي يستدعي التوقف بأمان.",
  base:{rpm:700, coolant:91, maf:3.0, stft:9, ltft:5}},
 {id:"rich", title:"خليط غني", note:"تصحيح وقود سالب كبير: وحدة التحكم تسحب وقودا. فكر في ضغط وقود زائد أو بخاخ يسرب أو قراءة هواء مبالغ فيها.",
  base:{rpm:730, coolant:89, maf:3.6, stft:-17, ltft:-13}},
 {id:"thermostat-open", title:"ثرموستات عالق مفتوحا", note:"الحرارة تستقر منخفضة ولا تصل لحرارة التشغيل: صرفية أعلى ومدفأة ضعيفة، كما في حالة P0128.",
  base:{rpm:760, coolant:64, maf:3.3, stft:3, ltft:4}},
 {id:"overheating", title:"سخونة زائدة (مروحة لا تعمل)", note:"الحرارة تصعد باستمرار فوق 105: في الحقيقة أوقف بأمان ولا تفتح غطاء الرديتر ساخنا أبدا.",
  base:{rpm:800, coolant:112, maf:3.4, stft:2, ltft:3}}
];
function simScenario(id) { return SIM_SCENARIOS.find(x => x.id === id) || SIM_SCENARIOS[0]; }
function simulateLive(id, tick) {
  const sc = simScenario(id), t = Number(tick) || 0, b = sc.base;
  const wob = Math.sin(t / 3);
  let rpm = b.rpm + wob * 18;
  if (sc.id === "misfire" && t % 8 < 2) rpm -= 130;
  if (sc.id === "vacuum-leak") rpm += Math.sin(t / 1.7) * 45;
  const coolant = sc.id === "overheating"
    ? Math.min(121, b.coolant + t * 0.15)
    : b.coolant + Math.sin(t / 9) * 1.5;
  return {scenario: sc.id, tick: t,
    rpm: Math.round(rpm),
    coolant: Math.round(coolant * 10) / 10,
    maf: Math.round((b.maf + wob * 0.15) * 100) / 100,
    stft: Math.round((b.stft + Math.sin(t / 2.3) * 2.5) * 10) / 10,
    ltft: b.ltft,
    warn: coolant >= 105 ? "حرارة خطرة: أوقف بأمان" :
      (sc.id === "misfire" ? "اختلال: خفف الحمل" : "")};
}


// --- Case-linked quiz, freeze snapshot, guess game, Arabic TTS text ---
function shuffleWith(options, rand) {
  const out = options.slice();
  for (let i = out.length - 1; i > 0; i--) {
    const j = Math.floor(rand() * (i + 1));
    [out[i], out[j]] = [out[j], out[i]];
  }
  return out;
}
function pickOptions(answer, candidates, rand) {
  const options = [answer];
  for (const cand of shuffleWith(candidates, rand)) {
    if (options.length >= 4) break;
    if (cand && !options.includes(cand) &&
        !options.some(o => tooSimilar(o, cand))) options.push(cand);
  }
  return shuffleWith(options, rand);
}
function makeCaseQuiz(caseId, rand) {
  const c = caseById(caseId);
  if (!c) return null;
  rand = rand || Math.random;
  const others = CASES.filter(x => x.id !== c.id);
  const first = DATA.find(r => r.code === c.codes[0]);
  const root = c.steps.find(st => st.h === "السبب الجذري") || c.steps[2];
  const lesson = c.steps[c.steps.length - 1];
  const questions = [
    {question: "في حالة «" + c.title + "»، ما مجموعة الأكواد المتوقعة؟",
     answer: c.codes.join(" + "),
     options: pickOptions(c.codes.join(" + "),
       others.map(x => x.codes.join(" + ")), rand),
     explanation: c.steps[0].t},
    {question: "ما أسلم فحص أول للكود " + c.codes[0] + " قبل استبدال أي قطعة؟",
     answer: first ? first.suggested_first_checks[0] : "",
     options: pickOptions(first ? first.suggested_first_checks[0] : "",
       DATA.filter(r => r.system === (first || {}).system)
         .map(r => r.suggested_first_checks[0]), rand),
     explanation: root ? root.t : ""},
    {question: "ما الدرس التشخيصي الأهم من هذه الحالة؟",
     answer: lesson.t,
     options: pickOptions(lesson.t,
       others.map(x => x.steps[x.steps.length - 1].t), rand),
     explanation: lesson.t}
  ].filter(q => q.answer && q.options.length >= 2);
  return {caseId: c.id, title: c.title, questions, passPercent: 70};
}
function scoreCaseQuiz(quiz, answers) {
  if (!quiz) return {correct: 0, total: 0, percent: 0, passed: false};
  const total = quiz.questions.length;
  const correct = quiz.questions.filter((q, i) =>
    answers && answers[i] === q.answer).length;
  const percent = total ? Math.round(correct * 100 / total) : 0;
  return {correct, total, percent, passed: percent >= (quiz.passPercent || 70)};
}
const SIM_CODES = {normal: [], "vacuum-leak": ["P0171"], misfire: ["P0300"],
  rich: ["P0172"], "thermostat-open": ["P0128"], overheating: ["P0217"]};
function freezeSnapshot(scenarioId, tick) {
  const sc = simScenario(scenarioId);
  const v = simulateLive(sc.id, tick);
  const lines = [
    "سرعة المحرك RPM: " + v.rpm,
    "حرارة سائل التبريد: " + v.coolant + " °C",
    "تدفق الهواء MAF: " + v.maf + " g/s",
    "تصحيح وقود قصير STFT: " + v.stft + "٪",
    "تصحيح وقود طويل LTFT: " + v.ltft + "٪"];
  return {scenario: sc.id, title: sc.title, tick: v.tick, values: v,
    codes: (SIM_CODES[sc.id] || []).slice(), lines,
    warn: v.warn || "",
    note: "لقطة إطار مجمد من محاكاة تعليمية بقيم نموذجية، ليست قراءة من مركبة حقيقية.",
    text: "لقطة إطار مجمد (محاكاة تعليمية) — سيناريو: " + sc.title +
      " | " + lines.join(" | ") +
      (v.warn ? " | تحذير: " + v.warn : "")};
}
function snapshotToJob(snap) {
  if (!snap) return {complaint: "", codes: "", checks: ""};
  return {complaint: "محاكاة تعليمية: " + snap.title,
    codes: snap.codes.join(" "),
    checks: snap.text};
}
const CASE_SIM = {"lean-vacuum": "vacuum-leak", "misfire-coil": "misfire",
  thermostat: "thermostat-open", "overheat-fan": "overheating",
  "maf-dirty": "vacuum-leak", catalyst: "rich"};
const GUESS_LEVELS = {
  easy: {id: "easy", label: "سهل", points: 10, seconds: 60, clues: "full"},
  medium: {id: "medium", label: "متوسط", points: 15, seconds: 45, clues: "no-vehicle"},
  hard: {id: "hard", label: "صعب", points: 25, seconds: 30, clues: "complaint-only"}
};
function guessLevel(id) { return GUESS_LEVELS[id] || GUESS_LEVELS.easy; }
function makeGuessRound(rand, levelId) {
  rand = rand || Math.random;
  const level = guessLevel(levelId);
  const c = CASES[Math.floor(rand() * CASES.length)];
  const simId = CASE_SIM[c.id] || "normal";
  const snap = freezeSnapshot(simId, 6);
  const answer = c.codes.join(" + ");
  const options = pickOptions(answer,
    CASES.filter(x => x.id !== c.id).map(x => x.codes.join(" + ")), rand);
  const first = DATA.find(r => r.code === c.codes[0]);
  const allClues = [c.complaint, "المركبة: " + c.vehicle,
    "بيانات حية (محاكاة): " + snap.lines.join(" | ")];
  const clues = level.clues === "complaint-only" ? [allClues[0]] :
    level.clues === "no-vehicle" ? [allClues[0], allClues[2]] : allClues;
  return {caseId: c.id, title: c.title, level: level.id,
    levelLabel: level.label, points: level.points, seconds: level.seconds,
    clues, hint: level.id === "easy" && first ?
      "تلميح: الكود الرئيسي من نظام " + (SYSTEMS[first.system] || first.system) : "",
    options, answer,
    explanation: (c.steps.find(st => st.h === "السبب الجذري") || {}).t || "",
    lesson: c.steps[c.steps.length - 1].t};
}
function scoreGuess(state, correct, opts) {
  state = state || {score: 0, streak: 0, best: 0, rounds: 0};
  opts = opts || {};
  const streak = correct ? (state.streak || 0) + 1 : 0;
  const base = opts.points || 10;
  const timeBonus = correct && opts.timed ?
    Math.min(10, Math.ceil(Math.max(0, opts.secondsLeft || 0) / 5)) : 0;
  const gained = correct ?
    base + Math.min(10, (streak - 1) * 2) + timeBonus : 0;
  return {...state, score: (state.score || 0) + gained, streak,
    best: Math.max(state.best || 0, streak),
    rounds: (state.rounds || 0) + 1, gained, timeBonus,
    timedOut: !!opts.timedOut};
}
function speechTextForCode(rec) {
  if (!rec) return "";
  return "الكود " + rec.code.split("").join(" ") + ". " + rec.title_ar +
    ". أسباب شائعة: " + rec.common_causes.join("، ") +
    ". فحوصات أولية مقترحة: " + rec.suggested_first_checks.join("، ") +
    ". تنبيه: الكود يحدد الدائرة المشتبه بها ولا يعني أن القطعة تالفة حتما.";
}
function speechTextForLesson(lesson) {
  if (!lesson) return "";
  const codeText = (lesson.codes || []).map(code => {
    const rec = DATA.find(r => r.code === code);
    return rec ? "الكود " + code.split("").join(" ") + ": " + rec.title_ar : code;
  }).join(". ");
  return "درس: " + lesson.title + ". ملخص الدرس ودليله: " + lesson.goal +
    ". أكواد للتجربة: " + codeText +
    ". نقطة اختبار لنفسك: " + lesson.checkpoint +
    ". تنبيه: هذا ملخص صوتي تعليمي، والدليل المكتوب في المستودع هو المرجع، ولا يغني عن دليل الصانع وإجراءات السلامة.";
}
function pickArabicVoice(voices) {
  const list = voices || [];
  return list.find(v => /^ar([-_]|$)/i.test(v.lang || "")) || null;
}


// --- v1.6: daily seeded guess round, did-you-mean, 2-player duel ---
function seededRandom(seedStr) {
  let h = 2166136261;
  for (const ch of String(seedStr)) { h ^= ch.codePointAt(0); h = Math.imul(h, 16777619); }
  return () => {
    h = Math.imul(h ^ (h >>> 15), 2246822519);
    h ^= h >>> 13;
    return ((h >>> 0) % 100000) / 100000;
  };
}
function dailyGuessRound(dateStr) {
  // Same case/options for everyone on that date: seed is the date only,
  // level fixed to medium so scores are comparable between friends.
  const round = makeGuessRound(seededRandom("guess-daily-" + dateStr), "medium");
  return {...round, daily: true, date: String(dateStr)};
}
function dailyGuessStatus(state, dateStr) {
  if (!state || state.date !== dateStr) return {played: false, correct: false};
  return {played: true, correct: !!state.correct};
}
let _vocabCache = null;
function searchVocabulary() {
  if (_vocabCache) return _vocabCache;
  const freq = new Map();
  const addText = (text, weight) => norm(text || "")
    .split(/[^a-z0-9\u0621-\u064A\u066E-\u06D3]+/)
    .forEach(w => { if (w.length >= 3 && !w.includes("ـ"))
      freq.set(w, (freq.get(w) || 0) + (weight || 1)); });
  for (const r of DATA) {
    addText(r.title_ar, 3);
    r.common_causes.forEach(c => addText(c, 1));
    r.suggested_first_checks.forEach(c => addText(c, 1));
  }
  Object.values(SYSTEMS).forEach(t => addText(t, 5));
  for (const a of DIALECT_ALIASES) {
    addText(a.slang, 20); a.terms.forEach(t => addText(t, 10));
  }
  for (const g of GLOSSARY) { addText(g.ar, 10); addText(g.term, 10); }
  _vocabCache = [...freq.entries()].map(([word, count]) => ({word, count}));
  return _vocabCache;
}
function didYouMean(query, limit) {
  const tokens = norm(query || "").split(/\s+/).filter(Boolean);
  if (!tokens.length || tokens.some(t => /^[pbcu][0-9a-f]{3,4}$/.test(t)))
    return [];
  const vocab = searchVocabulary();
  const out = [], seen = new Set();
  tokens.forEach((token, idx) => {
    if (token.length < 3) return;
    const folded = foldArabic(token);
    const maxDist = token.length >= 7 ? 2 : 1;
    const cands = [];
    for (const entry of vocab) {
      const word = entry.word;
      if (Math.abs(word.length - token.length) > maxDist + 1) continue;
      const fw = foldArabic(word);
      if (fw === folded || fw.endsWith(folded)) continue;
      const d = editDistance(folded, fw, maxDist);
      if (d <= maxDist)
        cands.push([d, -entry.count, Math.abs(word.length - token.length), word]);
    }
    cands.sort((a, b) => a[0] - b[0] || a[1] - b[1] || a[2] - b[2] ||
      a[3].localeCompare(b[3]));
    for (const cand of cands.slice(0, 3)) {
      const fixed = tokens.slice(); fixed[idx] = cand[3];
      const fixedQuery = fixed.join(" ");
      if (seen.has(fixedQuery)) continue;
      seen.add(fixedQuery);
      out.push({label: cand[3], query: fixedQuery, distance: cand[0]});
    }
  });
  return out.sort((a, b) => a.distance - b.distance).slice(0, limit || 5);
}
function makeDuel(nameA, nameB, roundsPerPlayer, system, series, format) {
  const rounds = Math.max(1, Math.min(20, Math.round(roundsPerPlayer) || 5));
  const clean = (name, fallback) => String(name || "").trim().slice(0, 24) || fallback;
  const sys = SYSTEMS[system] ? system : "";
  const ser = series && Array.isArray(series.wins) ?
    {wins: [series.wins[0] || 0, series.wins[1] || 0],
     ties: series.ties || 0, played: series.played || 0} :
    {wins: [0, 0], ties: 0, played: 0};
  const fmt = format === "best3" ? "best3" : "single";
  return {players: [
      {name: clean(nameA, "اللاعب الأول"), score: 0, correct: 0, answered: 0},
      {name: clean(nameB, "اللاعب الثاني"), score: 0, correct: 0, answered: 0}],
    turn: 0, roundsPerPlayer: rounds, totalQuestions: rounds * 2,
    system: sys, series: ser, format: fmt, targetWins: fmt === "best3" ? 3 : 1,
    seriesWinner: null,
    answeredTotal: 0, finished: false, winner: null, tie: false};
}
function duelRematch(state) {
  // New match, same players/rounds/system/format; series carries over
  // unless the best-of series is already decided, then a fresh series.
  if (!state || !state.players) return makeDuel("", "", 5, "");
  const decided = state.format === "best3" && state.seriesWinner;
  return makeDuel(state.players[0].name, state.players[1].name,
    state.roundsPerPlayer, state.system,
    decided ? null : state.series, state.format);
}
function duelQuestionFor(state, rand) {
  // System picker: questions (and their codes) stay inside the system.
  if (state && state.system) {
    const q = makeQuizForSystem(state.system, rand);
    if (q) return q;
  }
  return makeQuiz(rand);
}
function duelAnswer(state, correct) {
  if (!state || state.finished) return state;
  const players = state.players.map(pl => ({...pl}));
  const current = players[state.turn];
  current.answered++;
  if (correct) { current.correct++; current.score += 10; }
  const answeredTotal = state.answeredTotal + 1;
  const finished = answeredTotal >= state.totalQuestions;
  let winner = null, tie = false;
  const series = state.series ?
    {wins: [...state.series.wins], ties: state.series.ties || 0,
     played: state.series.played || 0} : {wins: [0, 0], ties: 0, played: 0};
  let seriesWinner = state.seriesWinner || null;
  if (finished) {
    series.played++;
    if (players[0].score === players[1].score) { tie = true; series.ties++; }
    else {
      const wi = players[0].score > players[1].score ? 0 : 1;
      winner = players[wi].name; series.wins[wi]++;
      if (state.format === "best3" && series.wins[wi] >= (state.targetWins || 3))
        seriesWinner = winner;  // first to 3 match wins takes the series
    }
  }
  return {...state, players, answeredTotal, finished, winner, tie, series,
    seriesWinner,
    turn: finished ? state.turn : 1 - state.turn};
}

// --- v1.7: daily streak/share, printable poster/share card ---
function recordDailyGuess(history, dateStr, correct) {
  // One entry per date; replaying a date never overwrites the first result.
  const list = (Array.isArray(history) ? history : [])
    .filter(h => h && h.date).map(h => ({date: h.date, correct: !!h.correct}));
  if (!list.some(h => h.date === dateStr))
    list.push({date: String(dateStr), correct: !!correct});
  return list.sort((a, b) => a.date.localeCompare(b.date)).slice(-90);
}
function dailyStreak(history, todayStr) {
  // Consecutive correct days ending today, or yesterday if today unplayed.
  const byDate = {};
  for (const h of (Array.isArray(history) ? history : []))
    if (h && h.date) byDate[h.date] = !!h.correct;
  const dayMs = 86400000;
  let cursor = Date.parse(todayStr + "T00:00:00Z");
  if (Number.isNaN(cursor)) return {streak: 0, played: 0, correctDays: 0};
  if (!(todayStr in byDate)) cursor -= dayMs;  // today not played yet
  let streak = 0;
  while (true) {
    const key = new Date(cursor).toISOString().slice(0, 10);
    if (!byDate[key]) break;
    streak++; cursor -= dayMs;
  }
  const dates = Object.keys(byDate);
  return {streak, played: dates.length,
    correctDays: dates.filter(d => byDate[d]).length};
}
function dailyShareText(dateStr, correct, streak) {
  // Spoiler-free: never includes the answer, so friends can still play today.
  return "🎯 جولة اليوم في «خمّن العطل» — OBD Arabic (" + dateStr + ")\n" +
    (correct ? "✅ خمّنت مجموعة الأكواد صح" : "❌ لم أخمّنها اليوم") +
    (streak > 1 ? "\n🔥 سلسلة إجابات صحيحة: " + streak + " أيام" : "") +
    "\nنفس الحالة عند الجميع اليوم، جرّبها: https://anasa707.github.io/obd-arabic/";
}
const SITE_URL = "https://anasa707.github.io/obd-arabic/";
function posterShareText(count) {
  return "🔧 OBD Arabic — أكواد أعطال OBD-II بالعربية\n" +
    count + " كودا مشروحا: المعنى والأسباب والفحوصات الأولية الآمنة، " +
    "معالج أعراض، فك ردود ELM327، مسار تعلم وألعاب مذاكرة — يعمل دون إنترنت.\n" +
    SITE_URL;
}
function posterPattern(seedStr, size) {
  // Decorative deterministic squares ONLY: not a QR code, carries no data.
  const n = Math.max(4, Math.min(24, Math.round(size) || 12));
  const rand = seededRandom("poster-" + String(seedStr || "obd-arabic"));
  return Array.from({length: n * n}, () => rand() < 0.42);
}
function posterData(count) {
  return {title: "OBD Arabic", count,
    tagline: "أكواد أعطال OBD-II مشروحة بالعربية",
    features: ["المعنى والأسباب والفحوصات الأولية الآمنة لكل كود",
      "معالج أعراض وفك ردود ELM327 داخل المتصفح",
      "مسار تعلم وألعاب مذاكرة لطلاب وفنيي السيارات",
      "يعمل دون إنترنت بعد أول فتح — ثبّته كتطبيق"],
    url: SITE_URL, pattern: posterPattern("obd-arabic-" + count, 12),
    note: "النقشة المربعة زخرفية فقط وليست رمز QR؛ اكتب الرابط كما هو."};
}

// --- v1.8: poster code-of-the-day variant, weekly tournament bracket ---
function posterDailyData(count, dateStr) {
  // Daily variant: same code of the day for everyone (date-seeded).
  const rec = codeOfDay(String(dateStr));
  const base = posterData(count);
  return {...base, variant: "daily", date: String(dateStr),
    tagline: "كود اليوم " + dateStr + ": " + rec.code,
    dailyCode: {code: rec.code, title_ar: rec.title_ar,
      system: SYSTEMS[rec.system] || rec.system,
      severity: SEVERITY[rec.severity] || rec.severity,
      firstCheck: rec.suggested_first_checks[0]},
    features: [rec.code + " — " + rec.title_ar,
      "النظام: " + (SYSTEMS[rec.system] || rec.system) +
        " | الخطورة: " + (SEVERITY[rec.severity] || rec.severity),
      "أول فحص آمن: " + rec.suggested_first_checks[0],
      count + " كودا مشروحا بالعربية، يعمل دون إنترنت"],
    pattern: posterPattern("poster-daily-" + dateStr + "-" + rec.code, 12)};
}
function posterDailyShareText(count, dateStr) {
  const d = posterDailyData(count, dateStr);
  return "📅 كود اليوم في OBD Arabic (" + dateStr + "): " + d.dailyCode.code +
    " — " + d.dailyCode.title_ar + "\nأول فحص آمن: " +
    d.dailyCode.firstCheck + "\n" + count +
    " كودا مشروحا بالعربية، يعمل دون إنترنت:\n" + SITE_URL;
}
// --- v1.9: week codes archive poster, 8-player tournament ---
const WEEKDAYS_AR = ["الأحد","الاثنين","الثلاثاء","الأربعاء","الخميس",
  "الجمعة","السبت"];
function weekCodes(dateStr) {
  // Archive of the week's daily codes: Monday..Sunday, same for everyone
  // (each day is the date-seeded codeOfDay for that date).
  const weekKey = tournamentWeekKey(dateStr);
  const monday = Date.parse(weekKey + "T00:00:00Z");
  return Array.from({length: 7}, (_, i) => {
    const d = new Date(monday + i * 86400000);
    const date = d.toISOString().slice(0, 10);
    const rec = codeOfDay(date);
    return {date, weekday: WEEKDAYS_AR[d.getUTCDay()], code: rec.code,
      title_ar: rec.title_ar, system: SYSTEMS[rec.system] || rec.system,
      severity: SEVERITY[rec.severity] || rec.severity,
      firstCheck: rec.suggested_first_checks[0]};
  });
}
function posterWeekData(count, dateStr) {
  const weekKey = tournamentWeekKey(dateStr);
  const days = weekCodes(dateStr);
  const base = posterData(count);
  return {...base, variant: "week", weekKey, days,
    tagline: "أكواد أسبوع " + weekKey + " — سبعة أكواد للمذاكرة",
    features: days.map(d => d.weekday + " " + d.date + ": " + d.code +
      " — " + d.title_ar).concat(
      [count + " كودا مشروحا بالعربية، يعمل دون إنترنت"]),
    pattern: posterPattern("poster-week-" + weekKey, 12)};
}
function posterWeekShareText(count, dateStr) {
  const d = posterWeekData(count, dateStr);
  return "🗓️ أكواد أسبوع " + d.weekKey + " في OBD Arabic:\n" +
    d.days.map(x => x.weekday + ": " + x.code + " — " + x.title_ar)
      .join("\n") +
    "\n" + count + " كودا مشروحا بالعربية، يعمل دون إنترنت:\n" + SITE_URL;
}
function tournamentWeekKey(dateStr) {
  return weeklyChallenge(dateStr).weekKey;  // Monday of that week
}
function makeTournament(names, dateStr, system, size) {
  // 4 players: semifinals -> final. 8 players: quarterfinals -> semis ->
  // final. Invalid size falls back to 4 (or 8 when 8 names are given).
  const wanted = Number(size) === 8 || (size == null && (names || []).length > 4)
    ? 8 : 4;
  const clean = (name, i) => String(name || "").trim().slice(0, 24) ||
    "اللاعب " + (i + 1);
  const players = Array.from({length: wanted},
    (_, i) => clean((names || [])[i], i));
  const pair = i => ({a: players[i], b: players[i + 1], winner: null});
  const quarters = wanted === 8 ? [pair(0), pair(2), pair(4), pair(6)] : [];
  const semis = wanted === 8
    ? [{a: null, b: null, winner: null}, {a: null, b: null, winner: null}]
    : [pair(0), pair(2)];
  return {weekKey: tournamentWeekKey(dateStr), players, size: wanted,
    system: SYSTEMS[system] ? system : "",
    quarters, semis, final: null, champion: null};
}
function tournamentMatch(t) {
  // Next unplayed match: quarters (8-player), semifinals, then the final.
  if (!t || t.champion) return null;
  const quarters = t.quarters || [];
  for (let i = 0; i < quarters.length; i++)
    if (!quarters[i].winner)
      return {stage: "quarter", index: i, a: quarters[i].a,
        b: quarters[i].b, label: "ربع النهائي " + (i + 1)};
  for (let i = 0; i < 2; i++)
    if (t.semis[i].a && t.semis[i].b && !t.semis[i].winner)
      return {stage: "semi", index: i, a: t.semis[i].a, b: t.semis[i].b,
        label: "نصف النهائي " + (i + 1)};
  if (t.final && !t.final.winner)
    return {stage: "final", index: 0, a: t.final.a, b: t.final.b,
      label: "النهائي 🏆"};
  return null;
}
function recordTournamentMatch(t, winnerName) {
  // Only the current match's players can win it; ties are replayed, so a
  // draw (null/unknown name) records nothing.
  const m = tournamentMatch(t);
  if (!m || (winnerName !== m.a && winnerName !== m.b)) return t;
  const next = {...t,
    quarters: (t.quarters || []).map(s => ({...s})),
    semis: t.semis.map(s => ({...s})),
    final: t.final ? {...t.final} : null};
  if (m.stage === "quarter") {
    next.quarters[m.index].winner = winnerName;
    // Quarter winners 1+2 meet in semi 1, winners 3+4 in semi 2.
    const semi = next.semis[Math.floor(m.index / 2)];
    if (m.index % 2 === 0) semi.a = winnerName; else semi.b = winnerName;
  } else if (m.stage === "semi") {
    next.semis[m.index].winner = winnerName;
    if (next.semis[0].winner && next.semis[1].winner)
      next.final = {a: next.semis[0].winner, b: next.semis[1].winner,
        winner: null};
  } else {
    next.final.winner = winnerName;
    next.champion = winnerName;
  }
  return next;
}

// --- v2.0: champion history across weeks, month codes calendar poster ---
function recordChampion(history, t) {
  // Archive a finished weekly tournament champion, one entry per week
  // (first recorded result for that week stands), newest last, cap 52.
  const list = Array.isArray(history) ? history.filter(h => h && h.weekKey && h.champion) : [];
  if (!t || !t.champion || !t.weekKey) return list.slice(-52);
  if (list.some(h => h.weekKey === t.weekKey)) return list.slice(-52);
  return list.concat([{weekKey: t.weekKey, champion: String(t.champion),
    size: t.size === 8 ? 8 : 4, players: (t.players || []).slice()}])
    .sort((a, b) => a.weekKey < b.weekKey ? -1 : 1).slice(-52);
}
function championStats(history) {
  const list = Array.isArray(history) ? history.filter(h => h && h.champion) : [];
  const titles = {};
  for (const h of list) titles[h.champion] = (titles[h.champion] || 0) + 1;
  const ranked = Object.entries(titles)
    .map(([name, count]) => ({name, count}))
    .sort((a, b) => b.count - a.count || (a.name < b.name ? -1 : 1));
  return {weeks: list.length, titles, ranked,
    mostTitles: ranked.length ? ranked[0] : null,
    latest: list.length ? list[list.length - 1] : null};
}
const MONTHS_AR = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو",
  "أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"];
function monthCodes(dateStr) {
  // Calendar archive: every day of dateStr's month with its date-seeded
  // code of the day (same for everyone), Monday-first blank offset.
  const m = /^(\d{4})-(\d{2})-\d{2}$/.exec(String(dateStr));
  if (!m) return null;
  const year = Number(m[1]), month = Number(m[2]);
  if (month < 1 || month > 12) return null;
  const daysInMonth = new Date(Date.UTC(year, month, 0)).getUTCDate();
  const firstDow = new Date(Date.UTC(year, month - 1, 1)).getUTCDay();
  const days = Array.from({length: daysInMonth}, (_, i) => {
    const date = year + "-" + String(month).padStart(2, "0") + "-" +
      String(i + 1).padStart(2, "0");
    const rec = codeOfDay(date);
    return {date, day: i + 1,
      weekday: WEEKDAYS_AR[new Date(Date.UTC(year, month - 1, i + 1)).getUTCDay()],
      code: rec.code, title_ar: rec.title_ar,
      system: SYSTEMS[rec.system] || rec.system,
      severity: SEVERITY[rec.severity] || rec.severity,
      firstCheck: rec.suggested_first_checks[0]};
  });
  return {monthKey: year + "-" + String(month).padStart(2, "0"),
    monthName: MONTHS_AR[month - 1], year, daysInMonth,
    firstOffset: (firstDow + 6) % 7, days};
}
function posterMonthData(count, dateStr) {
  const cal = monthCodes(dateStr);
  if (!cal) return null;
  const base = posterData(count);
  return {...base, variant: "month", monthKey: cal.monthKey, calendar: cal,
    tagline: "تقويم أكواد " + cal.monthName + " " + cal.year +
      " — كود لكل يوم",
    features: cal.days.map(d => d.day + " " + cal.monthName + " (" +
      d.weekday + "): " + d.code + " — " + d.title_ar).concat(
      [count + " كودا مشروحا بالعربية، يعمل دون إنترنت"]),
    pattern: posterPattern("poster-month-" + cal.monthKey, 12)};
}
function posterMonthShareText(count, dateStr) {
  const d = posterMonthData(count, dateStr);
  if (!d) return "";
  return "📆 تقويم أكواد " + d.calendar.monthName + " " + d.calendar.year +
    " في OBD Arabic:\n" +
    d.calendar.days.map(x => x.day + ": " + x.code + " — " + x.title_ar)
      .join("\n") +
    "\n" + count + " كودا مشروحا بالعربية، يعمل دون إنترنت:\n" + SITE_URL;
}

// --- v2.1: season standings, year codes calendar poster ---
function seasonStandings(history, year) {
  // Local season table from archived weekly champions of one calendar
  // year (weekKey prefix): 10 points per title + 1 per appearance in
  // that week's bracket (players list). Local-only, no global ranking.
  const y = String(year || "");
  const list = (Array.isArray(history) ? history : [])
    .filter(h => h && h.champion && h.weekKey &&
      (!y || String(h.weekKey).slice(0, 4) === y));
  const byName = {};
  const row = name => byName[name] ||
    (byName[name] = {name, titles: 0, appearances: 0, points: 0});
  for (const h of list) {
    row(String(h.champion)).titles++;
    const players = Array.isArray(h.players) && h.players.length ?
      h.players : [h.champion];
    for (const name of new Set(players.map(String))) row(name).appearances++;
  }
  const ranked = Object.values(byName).map(r =>
    ({...r, points: r.titles * 10 + r.appearances}))
    .sort((a, b) => b.points - a.points || b.titles - a.titles ||
      b.appearances - a.appearances || (a.name < b.name ? -1 : 1));
  return {year: y, weeks: list.length, ranked,
    leader: ranked.length ? ranked[0] : null};
}
function yearCodes(dateStr) {
  // Whole-year archive: 12 month calendars, each day its date-seeded
  // code of the day (same for everyone), leap-year correct.
  const m = /^(\d{4})-\d{2}-\d{2}$/.exec(String(dateStr));
  if (!m) return null;
  const year = Number(m[1]);
  const months = Array.from({length: 12}, (_, i) =>
    monthCodes(year + "-" + String(i + 1).padStart(2, "0") + "-01"));
  return {year, months,
    totalDays: months.reduce((n, cal) => n + cal.daysInMonth, 0)};
}
function posterYearData(count, dateStr) {
  const cal = yearCodes(dateStr);
  if (!cal) return null;
  const base = posterData(count);
  return {...base, variant: "year", year: cal.year, calendar: cal,
    tagline: "تقويم أكواد سنة " + cal.year + " — كود لكل يوم",
    features: cal.months.map(mo => mo.monthName + ": " +
      mo.days.map(d => d.day + "=" + d.code).join(" ")).concat(
      [count + " كودا مشروحا بالعربية، يعمل دون إنترنت"]),
    pattern: posterPattern("poster-year-" + cal.year, 12)};
}
function posterYearShareText(count, dateStr) {
  const d = posterYearData(count, dateStr);
  if (!d) return "";
  return "🗓️ تقويم أكواد سنة " + d.year + " في OBD Arabic (" +
    d.calendar.totalDays + " يوما):\n" +
    d.calendar.months.map(mo => mo.monthName + ": " +
      mo.days.map(x => x.day + "=" + x.code).join(" ")).join("\n") +
    "\n" + count + " كودا مشروحا بالعربية، يعمل دون إنترنت:\n" + SITE_URL;
}

// --- v2.2: season standings share text ---
function seasonShareText(history, year, daily) {
  // Spoiler-free local season table as shareable text: ranked players
  // with points/titles/appearances. Local-only, no global ranking.
  const season = seasonStandings(history, year);
  if (!season.weeks) return "";
  let text = "🏆 ترتيب موسم " + season.year + " في OBD Arabic (" +
    season.weeks + " أسبوعا، 10 نقاط للقب ونقطة للمشاركة):\n" +
    season.ranked.map((r, i) => (i + 1) + ". " + r.name + " — " +
      r.points + " نقطة (" + r.titles + " لقبا، " + r.appearances +
      " مشاركة)").join("\n");
  if (daily && daily.correctDays)
    text += "\nأيامي الصحيحة في جولة اليوم: " + daily.correctDays +
      " (سلسلة حالية " + daily.streak + ")";
  return text + "\nترتيب محلي على جهازي فقط، لا ترتيب عالمي. " +
    "العب بطولة الأسبوع وتحدَّ أصدقاءك:\n" + SITE_URL;
}

// --- v2.3: season standings printable poster ---
function posterSeasonData(count, history, year, daily) {
  // Printable one-sheet season poster from the local champion history.
  // Returns null for an empty season. Local-only, no global ranking;
  // the square pattern stays decorative and explicitly not a QR code.
  const season = seasonStandings(history, year);
  if (!season.weeks) return null;
  const base = posterData(count);
  const features = season.ranked.map((r, i) => (i + 1) + ". " + r.name +
    " — " + r.points + " نقطة (" + r.titles + " لقبا، " +
    r.appearances + " مشاركة)");
  if (daily && daily.correctDays)
    features.push("أيامي الصحيحة في جولة اليوم: " + daily.correctDays +
      " (سلسلة حالية " + daily.streak + ")");
  features.push("ترتيب محلي على هذا الجهاز فقط، لا ترتيب عالمي");
  features.push(count + " كودا مشروحا بالعربية، يعمل دون إنترنت");
  return {...base, variant: "season", year: season.year,
    weeks: season.weeks, ranked: season.ranked,
    tagline: "ترتيب موسم " + season.year + " — " + season.weeks +
      " أسبوعا من بطولة الأسبوع",
    features,
    pattern: posterPattern("poster-season-" + season.year + "-" +
      season.weeks, 12)};
}


// --- v2.4: champion poster variant ---
function posterChampionData(count, history, year) {
  // One-sheet poster honouring the season champion (season points
  // leader this year). Returns null when no weekly
  // tournament has finished this year. Local-only, no global ranking;
  // the square pattern stays decorative and explicitly not a QR code.
  const season = seasonStandings(history, year);
  if (!season.weeks || !season.ranked.length) return null;
  const champ = season.ranked[0];
  const base = posterData(count);
  const features = ["👑 بطل موسم " + season.year + ": " + champ.name,
    champ.titles + " لقبا أسبوعيا في " + season.weeks + " أسبوعا، " +
      champ.appearances + " مشاركة، " + champ.points + " نقطة"];
  if (season.ranked[1])
    features.push("الوصيف: " + season.ranked[1].name + " — " +
      season.ranked[1].points + " نقطة");
  features.push("ترتيب محلي على هذا الجهاز فقط، لا ترتيب عالمي");
  features.push(count + " كودا مشروحا بالعربية، يعمل دون إنترنت");
  return {...base, variant: "champion", year: season.year,
    weeks: season.weeks, champion: champ,
    tagline: "👑 بطل موسم " + season.year + ": " + champ.name,
    features,
    pattern: posterPattern("poster-champion-" + season.year + "-" +
      champ.name, 12)};
}
function posterChampionShareText(count, history, year) {
  const d = posterChampionData(count, history, year);
  if (!d) return "";
  return "👑 بطل موسم " + d.year + " في OBD Arabic: " + d.champion.name +
    " — " + d.champion.titles + " لقبا، " + d.champion.points +
    " نقطة في " + d.weeks + " أسبوعا.\nترتيب محلي على جهازي فقط، " +
    "لا ترتيب عالمي. تحدَّ البطل في بطولة الأسبوع:\n" + SITE_URL;
}

// __PURE_END__

if (typeof document !== "undefined") {
const $ = id => document.getElementById(id);
const byCode = {};
DATA.forEach(r => { byCode[r.code] = r;
  r._h = norm([r.code, r.title_en, r.title_ar, r.system, SYSTEMS[r.system] || "",
    r.common_causes.join(" "), r.suggested_first_checks.join(" ")].join(" ")); });
const store = {
  get(k, d) { try { return JSON.parse(localStorage.getItem(k)) || d; } catch (e) { return d; } },
  set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
};
let favs = store.get("obd-favs", []), hist = store.get("obd-history", []),
    report = store.get("obd-report", []);

function badge(r) {
  return '<span class="badge">' + esc(SYSTEMS[r.system] || r.system) + '</span>' +
    '<span class="badge sev-' + esc(r.severity) + '">خطورة ' + esc(SEVERITY[r.severity] || r.severity) + "</span>";
}
function cardHtml(r) {
  return '<button type="button" class="card" data-code="' + esc(r.code) + '">' +
    '<span class="code">' + esc(r.code) + "</span>" +
    '<div class="title">' + esc(r.title_ar) + "</div>" +
    '<div class="en">' + esc(r.title_en) + "</div>" +
    '<div class="badges">' + badge(r) + "</div></button>";
}
function showDetail(r, pushHash) {
  const cl = CHECKLISTS[r.code];
  let clHtml = "";
  if (cl) {
    clHtml = "<h3>قائمة فحص الإطار المجمد والبيانات الحية</h3><ul>" +
      cl.record_pids.map(p => "<li>سجل PID <span class='mono'>" + esc(p.pid) + "</span> (" +
        esc(p.name_ar) + "): " + esc(p.interpret_ar) + "</li>").join("") + "</ul>" +
      "<p><strong>فخاخ شائعة:</strong> " + cl.traps_ar.map(esc).join("؛ ") + "</p>";
  }
  $("detail").innerHTML =
    '<p><span class="code">' + esc(r.code) + "</span></p>" +
    "<h2>" + esc(r.title_ar) + "</h2>" +
    '<p class="en">' + esc(r.title_en) + "</p>" +
    '<div class="badges">' + badge(r) + "</div>" +
    "<h3>أسباب شائعة</h3><ul>" + r.common_causes.map(c => "<li>" + esc(c) + "</li>").join("") + "</ul>" +
    "<h3>فحوصات أولية مقترحة</h3><ul>" + r.suggested_first_checks.map(c => "<li>" + esc(c) + "</li>").join("") + "</ul>" +
    clHtml +
    (glossaryTermsForRecord(r).length ?
      "<h3>مصطلحات في هذا الكود (اضغط للشرح)</h3><p>" +
      glossaryTermsForRecord(r).map(g =>
        '<button type="button" class="chip term-chip" data-term="' + esc(g.term) + '">' +
        esc(g.term) + " — " + esc(g.ar) + "</button>").join("") + "</p>" : "") +
    '<p><button class="btn" id="favBtn" type="button">' + (favs.includes(r.code) ? "إزالة من المفضلة" : "أضف للمفضلة") + "</button>" +
    '<button class="btn" id="repBtn" type="button">' + (report.includes(r.code) ? "في التقرير" : "أضف للتقرير") + "</button>" +
    '<button class="btn ghost" id="shareBtn" type="button">نسخ رابط الكود</button>' +
    '<button class="btn ghost" id="speakBtn" type="button">🔊 استمع للشرح بالعربية</button>' +
    '<button class="btn ghost" id="speakStop" type="button">إيقاف الصوت</button>' +
    '<span id="speakMsg" aria-live="polite"></span>' +
    '<button class="btn ghost" id="closeBtn" type="button">إغلاق</button></p>';
  $("detail").classList.add("open");
  if (pushHash !== false) history.replaceState(null, "", "#" + r.code);
  hist = [r.code, ...hist.filter(c => c !== r.code)].slice(0, 8);
  store.set("obd-history", hist); renderChips();
  $("closeBtn").onclick = () => { $("detail").classList.remove("open"); history.replaceState(null, "", " "); };
  $("favBtn").onclick = () => {
    favs = favs.includes(r.code) ? favs.filter(c => c !== r.code) : [...favs, r.code];
    store.set("obd-favs", favs); renderChips(); showDetail(r, false);
  };
  $("repBtn").onclick = () => {
    if (!report.includes(r.code)) report = [...report, r.code];
    store.set("obd-report", report); renderReport(); showDetail(r, false);
  };
  $("speakBtn").onclick = () => {
    if (!("speechSynthesis" in window)) {
      $("speakMsg").textContent = " النطق الصوتي غير مدعوم في هذا المتصفح؛ اقرأ الشرح نصيا أعلاه.";
      return;
    }
    window.speechSynthesis.cancel();
    const utter = new SpeechSynthesisUtterance(speechTextForCode(r));
    utter.lang = "ar-SA";
    const voice = pickArabicVoice(window.speechSynthesis.getVoices());
    if (voice) utter.voice = voice;
    else $("speakMsg").textContent = " لا يوجد صوت عربي مثبت؛ سيحاول المتصفح بصوته الافتراضي وقد لا ينطق العربية جيدا.";
    window.speechSynthesis.speak(utter);
  };
  $("speakStop").onclick = () => {
    if ("speechSynthesis" in window) window.speechSynthesis.cancel();
  };
  $("shareBtn").onclick = ev => {
    const url = location.origin + location.pathname + "#" + r.code;
    if (navigator.share) { navigator.share({title: r.code + " — " + r.title_ar, url}).catch(() => {}); }
    else if (navigator.clipboard) { navigator.clipboard.writeText(url); ev.target.textContent = "تم نسخ الرابط"; }
  };
  $("detail").querySelectorAll(".term-chip").forEach(ch => {
    ch.onclick = () => { openTab("glossary"); $("glossQ").value = ch.dataset.term; renderGlossary(); };
  });
  $("detail").scrollIntoView({behavior: "smooth", block: "start"});
}
document.addEventListener("click", ev => {
  const card = ev.target.closest(".card");
  if (card && byCode[card.dataset.code]) showDetail(byCode[card.dataset.code]);
});
function chipRow(el, label, codes) {
  el.innerHTML = codes.length ? "<p>" + label + " " + codes.filter(c => byCode[c]).map(c =>
    '<button type="button" class="chip" data-code="' + esc(c) + '"><span class="code">' + esc(c) + "</span></button>").join("") + "</p>" : "";
  el.querySelectorAll(".chip").forEach(ch => ch.onclick = () => showDetail(byCode[ch.dataset.code]));
}
function renderChips() {
  chipRow($("favRow"), "المفضلة:", favs);
  chipRow($("histRow"), "آخر ما فتحته:", hist);
}
// Tabs
document.querySelectorAll("nav.tabs button").forEach(btn => {
  btn.onclick = () => {
    document.querySelectorAll("nav.tabs button").forEach(b => b.classList.toggle("active", b === btn));
    document.querySelectorAll("section.tab").forEach(s =>
      s.classList.toggle("open", s.id === "tab-" + btn.dataset.tab));
  };
});
function openTab(name) {
  document.querySelector('nav.tabs button[data-tab="' + name + '"]').click();
}
// Search
const q = $("q"), systemSel = $("system"), severitySel = $("severity");
for (const [key, name] of Object.entries(SYSTEMS)) {
  const o = document.createElement("option"); o.value = key; o.textContent = name; systemSel.appendChild(o);
}
for (const [key, name] of Object.entries(SEVERITY)) {
  const o = document.createElement("option"); o.value = key; o.textContent = "خطورة " + name; severitySel.appendChild(o);
}
let shownLimit = 60;
function render(resetLimit) {
  if (resetLimit !== false) shownLimit = 60;
  const res = searchCodes(q.value, systemSel.value, severitySel.value, shownLimit, 0);
  $("count").textContent = "النتائج: " + res.total + " من " + DATA.length + " كودا" +
    (res.hasMore ? " (يعرض أول " + res.shown.length + ")" : "");
  $("aliasNote").textContent = (res.aliases && res.aliases.length ?
    res.aliases.map(a => "«" + a.slang + "»: " + a.note).join(" ") : "") +
    (res.fuzzy ? " نتائج تقريبية: صحّحنا احتمال خطأ إملائي في بحثك، تأكد من الكود قبل أي فحص." : "");
  const suggestions = (q.value.trim() && res.total < 5) ?
    didYouMean(q.value) : [];
  $("didYouMean").innerHTML = suggestions.length ?
    "هل تقصد: " + suggestions.map(sg =>
      '<button type="button" class="chip dym-chip" data-q="' + esc(sg.query) +
      '">' + esc(sg.query) + "</button>").join("") : "";
  $("didYouMean").querySelectorAll(".dym-chip").forEach(ch => {
    ch.onclick = () => { q.value = ch.dataset.q; render(); };
  });
  $("empty").hidden = res.total > 0;
  $("moreBtn").hidden = !res.hasMore;
  $("results").innerHTML = res.shown.map(cardHtml).join("");
}
$("moreBtn").onclick = () => { shownLimit += 60; render(false); };
let searchTimer = null;
q.addEventListener("input", () => {
  clearTimeout(searchTimer); searchTimer = setTimeout(() => render(), 120);
});
[systemSel, severitySel].forEach(el => el.addEventListener("input", () => render()));
render(); renderChips();
// Symptoms
const chosenSymptoms = new Set();
$("symptomChips").innerHTML = SYMPTOMS.map(s =>
  '<button type="button" class="chip" data-id="' + s.id + '">' + esc(s.label) + "</button>").join("");
$("symptomChips").querySelectorAll(".chip").forEach(ch => {
  ch.onclick = () => {
    chosenSymptoms.has(ch.dataset.id) ? chosenSymptoms.delete(ch.dataset.id) : chosenSymptoms.add(ch.dataset.id);
    ch.classList.toggle("on");
    const res = symptomResult([...chosenSymptoms]);
    $("symptomOut").innerHTML = !chosenSymptoms.size ? "" :
      "<h3>أسلم الفحوصات الأولى</h3><ul>" + res.checks.map(c => "<li>" + esc(c) + "</li>").join("") + "</ul>" +
      "<h3>عائلات أكواد قريبة (إرشاد لا تشخيص)</h3>" +
      '<div class="grid">' + res.codes.map(cardHtml).join("") + "</div>";
  };
});
// Multi-code
$("multiBtn").onclick = () => {
  const codes = [...new Set(($("multiIn").value.toUpperCase().match(/[PBCU][0-9A-F]{4}/g) || []))];
  if (codes.length < 2) { $("multiOut").innerHTML = "<p>أدخل كودين على الأقل بصيغة مثل P0171.</p>"; return; }
  const hints = multiHints(codes);
  $("multiOut").innerHTML = "<h3>تلميحات السبب المشترك</h3><ul>" +
    hints.map(h => "<li>" + esc(h) + "</li>").join("") + "</ul>" +
    '<div class="grid">' + codes.filter(c => byCode[c]).map(c => cardHtml(byCode[c])).join("") + "</div>" +
    (codes.some(c => !byCode[c]) ? "<p>أكواد غير موجودة في القاعدة القياسية (قد تكون خاصة بالصانع): " +
      codes.filter(c => !byCode[c]).map(esc).join("، ") + "</p>" : "");
};
// ELM327 decoder
function renderElm() {
  const out = decodeElm($("elmIn").value);
  let html = "";
  for (const [label, codes] of Object.entries(out.dtcs)) {
    if (!codes.length) continue;
    html += "<h3>أكواد " + esc(label) + "</h3>" + '<div class="grid">' +
      codes.map(c => byCode[c] ? cardHtml(byCode[c]) :
        '<div class="card"><span class="code">' + esc(c) + '</span><div class="title">غير موجود في القاعدة القياسية</div></div>').join("") + "</div>";
  }
  if (out.pids.length) html += "<h3>بيانات حية</h3><ul>" + out.pids.map(p =>
    "<li>PID <span class='mono'>" + esc(p.pid) + "</span> " + esc(p.name) +
    (p.value !== "" ? ": <strong>" + esc(p.value) + " " + esc(p.unit) + "</strong>" : "") + "</li>").join("") + "</ul>";
  if (out.mode06.length) html += "<h3>نتائج Mode 06</h3><ul>" +
    out.mode06.map(m => "<li>" + esc(m.text) + "</li>").join("") + "</ul>" +
    "<p>القيم الخام بلا تحجيم هنا؛ استخدم أمر decode في أداة سطر الأوامر للتحجيم الكامل بالوحدات.</p>";
  if (out.calIds.length) html += "<p>معرف المعايرة CAL ID: <span class='mono'>" + out.calIds.map(esc).join(", ") + "</span></p>";
  if (out.cvns.length) html += "<p>رقم التحقق CVN: <span class='mono'>" + out.cvns.map(esc).join(", ") + "</span> (يقارن بمرجع الصانع)</p>";
  if (out.vin) html += "<p>رقم الهيكل VIN (مخفي جزئيا): <span class='mono'>" + esc(out.vin) + "</span></p>";
  if (out.unparsed.length) html += "<p>أسطر لم تُفك: <span class='mono'>" + out.unparsed.map(esc).join("؛ ") + "</span></p>";
  $("elmOut").innerHTML = html || "<p>لم نتعرف على رد صالح. الصق أسطر الست عشري كما خرجت من المحول.</p>";
}
$("elmBtn").onclick = renderElm;
$("elmSample").onclick = () => {
  $("elmIn").value = "43 01 71 03 00 00 00\n41 0C 1A F8\n41 05 7B\n46 21 80 05 25 24 20 05 FF FF\n49 06 01 1A 2B 3C 4D";
  renderElm();
};
// Quiz
let quiz = store.get("obd-quiz", {right: 0, total: 0}), currentQuiz = null;
function renderQuizScore() {
  $("quizScore").textContent = quiz.total ?
    "نتيجتك: " + quiz.right + " من " + quiz.total + " (" + Math.round(quiz.right * 100 / quiz.total) + "٪)" : "";
}
$("quizStart").onclick = () => {
  currentQuiz = makeQuiz();
  $("quizBox").innerHTML = "<h3>" + esc(currentQuiz.question) + "</h3>" +
    currentQuiz.options.map((o, i) =>
      '<button type="button" class="btn ghost quiz-opt" data-i="' + i + '">' + esc(o) + "</button>").join("") +
    '<p id="quizFb"></p>';
  $("quizBox").querySelectorAll(".quiz-opt").forEach(btn => {
    btn.onclick = () => {
      const picked = currentQuiz.options[Number(btn.dataset.i)];
      const right = picked === currentQuiz.answer;
      quiz.total++; if (right) quiz.right++;
      store.set("obd-quiz", quiz); renderQuizScore();
      $("quizBox").querySelectorAll(".quiz-opt").forEach(b => {
        b.disabled = true;
        if (currentQuiz.options[Number(b.dataset.i)] === currentQuiz.answer) b.classList.add("right");
        else if (b === btn) b.classList.add("wrong");
      });
      $("quizFb").innerHTML = (right ? "إجابة صحيحة. " : "ليست الإجابة الصحيحة. ") +
        '<button type="button" class="chip" id="quizOpen">افتح صفحة ' + esc(currentQuiz.code) + "</button>";
      $("quizOpen").onclick = () => showDetail(byCode[currentQuiz.code]);
    };
  });
};
renderQuizScore();
// Dashboard
(function renderDash() {
  const counts = dashboardCounts();
  const bars = (obj, labels) => {
    const max = Math.max(...Object.values(obj));
    return Object.entries(obj).sort((a, b) => b[1] - a[1]).map(([k, v]) =>
      '<div class="bar-row"><span>' + esc(labels[k] || k) + '</span><span class="bar"><i style="width:' +
      Math.round(v * 100 / max) + '%"></i></span><span>' + v + "</span></div>").join("");
  };
  $("dashSystems").innerHTML = bars(counts.systems, SYSTEMS);
  $("dashSeverity").innerHTML = bars(counts.severity,
    Object.fromEntries(Object.entries(SEVERITY).map(([k, v]) => [k, "خطورة " + v])));
  $("dashFamilies").innerHTML = Object.entries(counts.families).sort().map(([fam, v]) =>
    '<button type="button" class="chip" data-fam="' + esc(fam) + '"><span class="code">' +
    esc(fam) + "xx</span> (" + v + ")</button>").join("");
  $("dashFamilies").querySelectorAll(".chip").forEach(ch => {
    ch.onclick = () => { openTab("search"); q.value = ch.dataset.fam; render(); };
  });
})();
// Report + print
function renderReport() {
  const recs = report.filter(c => byCode[c]).map(c => byCode[c]);
  $("reportList").innerHTML = recs.length ?
    '<div class="grid">' + recs.map(cardHtml).join("") + "</div>" :
    "<p>التقرير فارغ. افتح أي كود واضغط «أضف للتقرير».</p>";
  $("printReport").innerHTML =
    "<h1>تقرير تشخيصي — OBD Arabic</h1>" +
    "<p>تاريخ الإنشاء: " + new Date().toLocaleDateString("ar") + " | عدد الأكواد: " + recs.length + "</p>" +
    (recs.length > 1 ? "<h2>تلميحات السبب المشترك</h2><ul>" +
      multiHints(recs.map(r => r.code)).map(h => "<li>" + esc(h) + "</li>").join("") + "</ul>" : "") +
    (store.get("obd-snapshot", null) ?
      "<h2>لقطة إطار مجمد مرفقة</h2><p>" +
      esc(store.get("obd-snapshot", {}).text || "") + "</p><p>" +
      esc(store.get("obd-snapshot", {}).note || "") + "</p>" : "") +
    recs.map(r => '<div class="rep-code"><p><span class="code">' + esc(r.code) + "</span> — " +
      esc(r.title_ar) + " (" + esc(SYSTEMS[r.system] || r.system) + "، خطورة " +
      esc(SEVERITY[r.severity] || r.severity) + ")</p>" +
      "<p><strong>أسباب شائعة:</strong> " + r.common_causes.map(esc).join("؛ ") + "</p>" +
      "<p><strong>فحوصات أولية:</strong> " + r.suggested_first_checks.map(esc).join("؛ ") + "</p></div>").join("") +
    "<p><strong>تنبيه:</strong> معلومات تعليمية عامة عن الأكواد القياسية، لا تغني عن دليل الصيانة الرسمي للصانع وإجراءات السلامة المعتمدة.</p>";
}
$("printBtn").onclick = () => { renderReport(); window.print(); };
$("reportClear").onclick = () => { report = []; store.set("obd-report", report); renderReport(); };
renderReport();

// Code of the day + compare + voice
(function dailyAndCompare() {
  const today = new Date().toISOString().slice(0, 10);
  const rec = codeOfDay(today);
  $("dailyCode").innerHTML = '<div class="grid">' + cardHtml(rec) + "</div>" +
    "<p>كود " + esc(today) + " — افتحه، وجرّب تحدي اليوم في تبويب المذاكرة.</p>";
  $("cmpBtn").onclick = () => {
    const a = $("cmpA").value.trim().toUpperCase(), b = $("cmpB").value.trim().toUpperCase();
    const cmp = compareCodes(a, b);
    if (!cmp) { $("cmpOut").innerHTML = "<p>أدخل كودين موجودين في القاعدة بصيغة مثل P0171.</p>"; return; }
    const row = (label, va, vb) => "<tr><th>" + esc(label) + "</th><td>" + esc(va) + "</td><td>" + esc(vb) + "</td></tr>";
    $("cmpOut").innerHTML = '<table class="cmp-t"><tr><th></th><th><span class="code">' + esc(a) +
      '</span></th><th><span class="code">' + esc(b) + "</span></th></tr>" +
      row("المعنى", cmp.a.title_ar, cmp.b.title_ar) +
      row("النظام", SYSTEMS[cmp.a.system] || cmp.a.system, SYSTEMS[cmp.b.system] || cmp.b.system) +
      row("الخطورة", SEVERITY[cmp.a.severity], SEVERITY[cmp.b.severity]) +
      row("أسباب شائعة", cmp.a.common_causes.join("؛ "), cmp.b.common_causes.join("؛ ")) +
      row("أول فحص", cmp.a.suggested_first_checks[0], cmp.b.suggested_first_checks[0]) +
      "</table><p>" + (cmp.sameSystem ? "نفس النظام. " : "نظامان مختلفان. ") +
      cmp.hints.map(esc).join(" ") + "</p>";
  };
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  $("voiceBtn").onclick = () => {
    if (!SR) { $("voiceMsg").textContent = "البحث الصوتي غير مدعوم في هذا المتصفح؛ اكتب الكود أو الكلمة يدويا."; return; }
    const rec2 = new SR(); rec2.lang = "ar-SA"; rec2.interimResults = false;
    $("voiceMsg").textContent = "استمع… قل كودا أو كلمة مثل «ثرموستات».";
    rec2.onresult = ev => {
      const text = ev.results[0][0].transcript;
      const m = text.toUpperCase().replace(/\s+/g, "").match(/[PBCU][0-9A-F]{4}/);
      q.value = m ? m[0] : text; render();
      $("voiceMsg").textContent = "سمعت: " + text;
    };
    rec2.onerror = () => { $("voiceMsg").textContent = "تعذر التعرف الصوتي؛ جرّب الكتابة."; };
    rec2.start();
  };
})();
// Car explorer
document.querySelectorAll("svg.car .zone").forEach(zone => {
  zone.addEventListener("click", () => {
    document.querySelectorAll("svg.car .zone").forEach(z => z.classList.toggle("on", z === zone));
    const sys = zone.dataset.system;
    const recs = DATA.filter(r => r.system === sys);
    const sevRank = {critical:0, high:1, medium:2, low:3};
    const top = [...recs].sort((a,b) => sevRank[a.severity] - sevRank[b.severity]).slice(0, 6);
    $("exploreOut").innerHTML = "<h3>" + esc(SYSTEMS[sys] || sys) + " — " + recs.length + " كودا</h3>" +
      "<p>" + esc(SYSTEM_GUIDES[sys] || "") + "</p>" +
      '<div class="grid">' + top.map(cardHtml).join("") + "</div>" +
      '<p><button class="btn" id="exploreFilter" type="button">عرض كل أكواد هذا النظام في البحث</button>' +
      '<button class="btn ghost" id="exploreQuiz" type="button">اختبار مصغر في هذا النظام</button></p>' +
      '<div id="exploreQuizBox"></div>';
    $("exploreFilter").onclick = () => { openTab("search"); systemSel.value = sys; q.value = ""; render(); };
    $("exploreQuiz").onclick = () => {
      const qz = makeQuizForSystem(sys);
      if (!qz) return;
      $("exploreQuizBox").innerHTML = "<h4>اختبار مصغر: " + esc(SYSTEMS[sys] || sys) + "</h4><p>" +
        esc(qz.question) + "</p>" + qz.options.map((o, i) =>
        '<button type="button" class="btn ghost quiz-opt" data-i="' + i + '">' + esc(o) + "</button>").join("") +
        '<p id="exploreQuizFb"></p>';
      $("exploreQuizBox").querySelectorAll(".quiz-opt").forEach(btn => {
        btn.onclick = () => {
          const right = qz.options[Number(btn.dataset.i)] === qz.answer;
          $("exploreQuizBox").querySelectorAll(".quiz-opt").forEach(b => {
            b.disabled = true;
            if (qz.options[Number(b.dataset.i)] === qz.answer) b.classList.add("right");
            else if (b === btn) b.classList.add("wrong");
          });
          $("exploreQuizFb").textContent = right ? "إجابة صحيحة." : "ليست الصحيحة؛ الصحيحة مظللة بالأخضر.";
        };
      });
    };
  });
});
// Daily challenge streak + flashcards
let streakState = store.get("obd-streak", {last:"", streak:0, best:0});
let flashState = store.get("obd-flash", {known:0, total:0}), currentFlash = null;
function renderStreak() {
  $("streakLine").textContent = streakState.streak ?
    "سلسلة تحدي اليوم: " + streakState.streak + " يوم (الأفضل " + streakState.best + ")" :
    "أكمل تحدي اليوم لبدء سلسلة المذاكرة.";
  $("flashScore").textContent = flashState.total ?
    "بطاقات عرفتها: " + flashState.known + " من " + flashState.total : "";
}
function seededRand(seedStr) {
  let h = 2166136261;
  for (const ch of seedStr) { h ^= ch.codePointAt(0); h = Math.imul(h, 16777619); }
  return () => { h = Math.imul(h ^ (h >>> 15), 2246822519); return ((h >>> 0) % 100000) / 100000; };
}
$("dailyQuizBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  currentQuiz = makeQuiz(seededRand("daily-" + today));
  $("quizBox").innerHTML = "<h3>تحدي " + esc(today) + ": " + esc(currentQuiz.question) + "</h3>" +
    currentQuiz.options.map((o, i) =>
      '<button type="button" class="btn ghost quiz-opt" data-i="' + i + '">' + esc(o) + "</button>").join("") +
    '<p id="quizFb"></p>';
  $("quizBox").querySelectorAll(".quiz-opt").forEach(btn => {
    btn.onclick = () => {
      const right = currentQuiz.options[Number(btn.dataset.i)] === currentQuiz.answer;
      streakState = updateStreak(streakState, today);
      store.set("obd-streak", streakState); renderStreak();
      $("quizBox").querySelectorAll(".quiz-opt").forEach(b => {
        b.disabled = true;
        if (currentQuiz.options[Number(b.dataset.i)] === currentQuiz.answer) b.classList.add("right");
        else if (b === btn) b.classList.add("wrong");
      });
      $("quizFb").textContent = right ? "صحيح! سلسلتك الآن " + streakState.streak + " يوم." :
        "ليست الصحيحة، لكن إكمال التحدي يحسب في السلسلة: " + streakState.streak + " يوم.";
    };
  });
};
$("flashBtn").onclick = () => {
  currentFlash = makeFlashcard();
  $("flashCard").classList.remove("flipped");
  $("flashFront").innerHTML = '<span class="code">' + esc(currentFlash.code) + "</span><p>ما معناه وأول فحص له؟ اضغط البطاقة لقلبها</p>";
  $("flashBack").textContent = currentFlash.back;
};
$("flashCard").onclick = () => $("flashCard").classList.toggle("flipped");
function flashAnswer(known) {
  if (!currentFlash) return;
  flashState.total++; if (known) flashState.known++;
  store.set("obd-flash", flashState); renderStreak();
  srsState[currentFlash.code] = gradeSrs(
    srsState[currentFlash.code] || {code: currentFlash.code},
    known ? 4 : 1, new Date().toISOString().slice(0, 10));
  store.set("obd-srs", srsState); renderSrsStats();
  $("flashBtn").click();
}
$("flashKnow").onclick = () => flashAnswer(true);
$("flashMiss").onclick = () => flashAnswer(false);
renderStreak();
// ELM327 demo simulator (sample data only, no real connection)
$("demoBtn").onclick = () => {
  const log = $("demoLog"); log.textContent = "";
  $("demoGauges").innerHTML = "";
  DEMO_LINES.forEach((line, i) => {
    setTimeout(() => {
      log.textContent += (i % 2 === 0 ? "> " : "") + line + "\n";
      if (i === DEMO_LINES.length - 1) {
        const out = decodeElm(demoElmText());
        $("demoGauges").innerHTML =
          out.pids.map(p => '<span class="gauge"><b>' + esc(p.value) + " " + esc(p.unit) +
            "</b>" + esc(p.name) + "</span>").join("") +
          "<p>أكواد المحاكاة: " + Object.values(out.dtcs).flat().map(esc).join("، ") +
          " — بيانات نموذجية للتعليم فقط.</p>";
      }
    }, 350 * (i + 1));
  });
};
// Dark mode toggle (persisted; default follows the system)
(function theme() {
  const saved = store.get("obd-theme", "");
  if (saved === "dark" || saved === "light") document.documentElement.dataset.theme = saved;
  const btn = $("themeBtn");
  function label() {
    const dark = document.documentElement.dataset.theme === "dark" ||
      (!document.documentElement.dataset.theme &&
       window.matchMedia("(prefers-color-scheme: dark)").matches);
    btn.textContent = dark ? "☀ الوضع النهاري" : "🌙 الوضع الليلي";
    btn.setAttribute("aria-pressed", dark ? "true" : "false");
  }
  btn.onclick = () => {
    const dark = document.documentElement.dataset.theme === "dark" ||
      (!document.documentElement.dataset.theme &&
       window.matchMedia("(prefers-color-scheme: dark)").matches);
    document.documentElement.dataset.theme = dark ? "light" : "dark";
    store.set("obd-theme", document.documentElement.dataset.theme);
    label();
  };
  label();
})();
// Printable flashcard deck + study sheet
for (const [key, name] of Object.entries(SYSTEMS)) {
  const o = document.createElement("option"); o.value = key; o.textContent = name;
  $("deckSystem").appendChild(o);
}
function deckRecords() {
  return flashcardDeck($("deckSource").value, favs, $("deckSystem").value, hist, 24);
}
$("printDeckBtn").onclick = () => {
  const deck = deckRecords();
  if (!deck.length) { $("deckMsg").textContent = "لا بطاقات: أضف أكوادا للمفضلة أولا أو اختر نظاما."; return; }
  $("deckMsg").textContent = "";
  $("printReport").innerHTML = "<h1>بطاقات مذاكرة OBD Arabic — قصّ على الخطوط المتقطعة</h1>" +
    '<div class="deck">' + deck.map(c =>
      '<div class="print-card"><p><span class="code">' + esc(c.code) + "</span></p>" +
      "<p>ما معناه وأول فحص له؟</p>" +
      '<div class="back"><p><strong>' + esc(c.title_ar) + "</strong></p>" +
      "<p>أول فحص: " + esc(c.firstCheck) + "</p><p>سبب شائع: " + esc(c.cause) + "</p></div></div>"
    ).join("") + "</div>" +
    "<p>معلومات تعليمية عامة، لا تغني عن دليل الصانع وإجراءات السلامة.</p>";
  window.print();
};
$("printStudyBtn").onclick = () => {
  const deck = deckRecords();
  if (!deck.length) { $("deckMsg").textContent = "لا أكواد لورقة المذاكرة: أضف مفضلة أو اختر نظاما."; return; }
  $("deckMsg").textContent = "";
  $("printReport").innerHTML = "<h1>ورقة مذاكرة OBD Arabic</h1>" +
    "<table><tr><th>الكود</th><th>المعنى</th><th>سبب شائع</th><th>أول فحص</th></tr>" +
    deck.map(c => "<tr><td><span class='code'>" + esc(c.code) + "</span></td><td>" +
      esc(c.title_ar) + "</td><td>" + esc(c.cause) + "</td><td>" + esc(c.firstCheck) +
      "</td></tr>").join("") + "</table>" +
    "<p>معلومات تعليمية عامة، لا تغني عن دليل الصانع وإجراءات السلامة.</p>";
  window.print();
};
// Learning path
function speakArabic(text, msgEl) {
  if (!("speechSynthesis" in window)) {
    if (msgEl) msgEl.textContent =
      " النطق الصوتي غير مدعوم في هذا المتصفح؛ اقرأ النص أعلاه.";
    return false;
  }
  window.speechSynthesis.cancel();
  const utter = new SpeechSynthesisUtterance(text);
  utter.lang = "ar-SA";
  const voice = pickArabicVoice(window.speechSynthesis.getVoices());
  if (voice) utter.voice = voice;
  else if (msgEl) msgEl.textContent =
    " لا يوجد صوت عربي مثبت؛ سيحاول المتصفح بصوته الافتراضي وقد لا ينطق العربية جيدا.";
  window.speechSynthesis.speak(utter);
  return true;
}
let lessonsDone = store.get("obd-lessons", []);
let lessonResults = store.get("obd-lesson-quiz", {});
function renderLessons() {
  const prog = lessonProgress(lessonsDone);
  $("learnBar").style.width = prog.percent + "%";
  $("learnBarWrap").setAttribute("aria-valuenow", prog.percent);
  $("learnProgress").textContent = "أنجزت " + prog.done + " من " + prog.total +
    " دروس (" + prog.percent + "٪)";
  $("lessonList").innerHTML = LESSONS.map((l, i) => {
    const done = lessonsDone.includes(l.id);
    return '<div class="lesson' + (done ? " done" : "") + '"><h3>' + (i + 1) + ". " +
      esc(l.title) + (done ? " ✓" : "") + "</h3><p>" + esc(l.goal) + "</p>" +
      "<p>الدليل: <span class='mono'>" + esc(l.guide) + "</span> في المستودع</p>" +
      "<p>أكواد للتجربة: " + l.codes.filter(c => byCode[c]).map(c =>
        '<button type="button" class="chip" data-code="' + esc(c) + '"><span class="code">' +
        esc(c) + "</span></button>").join("") + "</p>" +
      "<p><strong>نقطة اختبار:</strong> " + esc(l.checkpoint) + "</p>" +
      (lessonResults[l.id] ? "<p>اختبار الدرس: " + lessonResults[l.id].percent +
        "٪ " + (lessonResults[l.id].passed ? "(ناجح ✓)" : "(لم يصل لحد النجاح 70٪ بعد)") + "</p>" : "") +
      '<button type="button" class="btn' + (done ? " ghost" : "") + '" data-lesson="' +
      esc(l.id) + '">' + (done ? "إلغاء الإنجاز" : "علّمه منجزا") + "</button>" +
      '<button type="button" class="btn ghost" data-lesson-quiz="' + esc(l.id) +
      '">اختبار الدرس (النجاح من 70٪)</button>' +
      '<button type="button" class="btn ghost" data-lesson-speak="' + esc(l.id) +
      '">🔊 استمع لملخص الدرس والدليل</button>' +
      '<button type="button" class="btn ghost" data-speak-stop="1">إيقاف الصوت</button>' +
      '<span class="lesson-speak-msg" aria-live="polite"></span></div>';
  }).join("");
  $("lessonList").querySelectorAll("[data-lesson]").forEach(btn => {
    btn.onclick = () => {
      lessonsDone = toggleLesson(lessonsDone, btn.dataset.lesson);
      store.set("obd-lessons", lessonsDone); renderLessons();
    };
  });
  $("lessonList").querySelectorAll(".chip[data-code]").forEach(ch => {
    ch.onclick = () => showDetail(byCode[ch.dataset.code]);
  });
  $("lessonList").querySelectorAll("[data-lesson-quiz]").forEach(btn => {
    btn.onclick = () => startLessonQuiz(btn.dataset.lessonQuiz);
  });
  $("lessonList").querySelectorAll("[data-lesson-speak]").forEach(btn => {
    btn.onclick = () => {
      const lesson = LESSONS.find(l => l.id === btn.dataset.lessonSpeak);
      speakArabic(speechTextForLesson(lesson),
        btn.parentElement.querySelector(".lesson-speak-msg"));
    };
  });
  $("lessonList").querySelectorAll("[data-speak-stop]").forEach(btn => {
    btn.onclick = () => {
      if ("speechSynthesis" in window) window.speechSynthesis.cancel();
    };
  });
  renderCertSummary();
}
function startLessonQuiz(lessonId) {
  const quiz = makeLessonQuiz(lessonId);
  if (!quiz) return;
  const picks = new Array(quiz.questions.length).fill("");
  $("lessonQuizBox").innerHTML = '<div class="panel"><h3>اختبار درس: ' + esc(quiz.title) +
    "</h3><p>حد النجاح " + quiz.passPercent + "٪. النجاح يعلّم الدرس منجزا تلقائيا.</p>" +
    quiz.questions.map((qq, qi) => "<h4>" + (qi + 1) + ". " + esc(qq.question) + "</h4>" +
      qq.options.map(o => '<button type="button" class="btn ghost quiz-opt" data-q="' + qi +
        '" data-opt="' + esc(o) + '">' + esc(o) + "</button>").join("")).join("") +
    '<p><button class="btn" id="lessonQuizSubmit" type="button">سلّم الاختبار</button></p>' +
    '<p id="lessonQuizFb" aria-live="polite"></p></div>';
  $("lessonQuizBox").querySelectorAll(".quiz-opt").forEach(btn => {
    btn.onclick = () => {
      picks[Number(btn.dataset.q)] = btn.dataset.opt;
      $("lessonQuizBox").querySelectorAll('[data-q="' + btn.dataset.q + '"]').forEach(b =>
        b.classList.toggle("right", b === btn));
    };
  });
  $("lessonQuizSubmit").onclick = () => {
    const score = scoreLessonQuiz(quiz, picks);
    lessonResults[lessonId] = {percent: score.percent, right: score.right,
      total: score.total, passed: score.passed, date: new Date().toISOString().slice(0, 10)};
    store.set("obd-lesson-quiz", lessonResults);
    if (score.passed && !lessonsDone.includes(lessonId)) {
      lessonsDone = toggleLesson(lessonsDone, lessonId);
      store.set("obd-lessons", lessonsDone);
    }
    $("lessonQuizFb").textContent = "نتيجتك " + score.right + " من " + score.total +
      " (" + score.percent + "٪) — " + (score.passed ?
        "ناجح ✓ وعُلّم الدرس منجزا." : "لم تصل لحد النجاح 70٪؛ راجع الدليل وأعد المحاولة.");
    renderLessons(); renderGarage();
  };
  $("lessonQuizBox").scrollIntoView({behavior: "smooth"});
}
function certHtml(summary) {
  return '<div class="cert"><h2>ملخص إتمام دراسة ذاتية — OBD Arabic</h2>' +
    "<p>أتمّ <strong>" + esc(summary.name) + "</strong> اجتياز " + summary.passedCount +
    " من " + summary.total + " دروس في مسار تعلم تشخيص OBD-II بالعربية.</p>" +
    (summary.lessons.length ? "<ul>" + summary.lessons.map(t =>
      "<li>" + esc(t) + "</li>").join("") + "</ul>" : "") +
    "<p>التاريخ: " + esc(summary.date) + "</p><p>" + esc(summary.disclaimer) + "</p></div>";
}
function renderCertSummary() {
  const summary = completionSummary($("certName") ? $("certName").value : "",
    lessonResults, new Date().toISOString().slice(0, 10));
  $("certOut").innerHTML = "<p>اجتزت اختبارات " + summary.passedCount + " من " +
    summary.total + " دروس" + (summary.complete ? " — المسار كامل 🎓" : "") + ".</p>";
}
$("certBtn").onclick = () => {
  const summary = completionSummary($("certName").value, lessonResults,
    new Date().toISOString().slice(0, 10));
  $("printReport").innerHTML = certHtml(summary);
  window.print();
};
renderLessons();
// Diagnostic decision trees
let treeState = null;
let sessions = store.get("obd-sessions", []);
$("treeChips").innerHTML = Object.entries(TREES).map(([id, t]) =>
  '<button type="button" class="chip" data-tree="' + esc(id) + '">' + esc(t.title) + "</button>").join("");
function renderTree() {
  if (!treeState) { $("treeBox").innerHTML = "<p>اختر سيناريو للبدء.</p>"; return; }
  const node = treeNode(treeState.id, treeState.node);
  if (!node) { $("treeBox").innerHTML = ""; return; }
  if (node.result) {
    $("treeBox").innerHTML = "<h3>" + esc(node.result) + "</h3>" +
      (node.safety ? '<p class="warn"><strong>سلامة:</strong> ' + esc(node.safety) + "</p>" : "") +
      "<p>أسلم فحص تالٍ (إرشاد لا تشخيص نهائي):</p><ul>" +
      node.checks.map(c => "<li>" + esc(c) + "</li>").join("") + "</ul>" +
      '<div class="grid">' + (node.codes || []).filter(c => byCode[c])
        .map(c => cardHtml(byCode[c])).join("") + "</div>" +
      '<p><button class="btn" id="treeSave" type="button">حفظ الجلسة</button>' +
      '<button class="btn" id="treeToJob" type="button">إرسال النتيجة لبطاقة العمل</button>' +
      '<button class="btn ghost" id="treeToReport" type="button">إضافة أكوادها لتقريري</button>' +
      '<button class="btn ghost" id="treeRestart" type="button">ابدأ من جديد</button></p>' +
      '<p id="treeMsg" aria-live="polite"></p>';
  } else {
    $("treeBox").innerHTML = "<h3>" + esc(node.q) + "</h3>" +
      node.options.map((o, i) => '<button type="button" class="btn ghost tree-opt" data-i="' +
        i + '">' + esc(o.label) + "</button>").join("") +
      (treeState.path.length ? '<p><button class="btn ghost" id="treeBack" type="button">رجوع خطوة</button></p>' : "");
    $("treeBox").querySelectorAll(".tree-opt").forEach(btn => {
      btn.onclick = () => {
        treeState.path.push(treeState.node);
        treeState.node = node.options[Number(btn.dataset.i)].next;
        renderTree();
      };
    });
    const back = $("treeBack");
    if (back) back.onclick = () => { treeState.node = treeState.path.pop(); renderTree(); };
  }
  const saveBtn = $("treeSave");
  if (saveBtn) saveBtn.onclick = () => {
    const session = makeSession(treeState.id, treeState.path, treeState.node, Date.now());
    if (!session) return;
    sessions = [session, ...sessions].slice(0, 20);
    store.set("obd-sessions", sessions); renderSessions(); renderGarage();
    $("treeMsg").textContent = "حُفظت الجلسة على جهازك؛ يمكنك استئنافها من القائمة أسفل.";
  };
  const toJob = $("treeToJob");
  if (toJob) toJob.onclick = () => {
    const session = makeSession(treeState.id, treeState.path, treeState.node, Date.now());
    const job = sessionToJob(session);
    if (!job) return;
    $("jobComplaint").value = job.complaint; $("jobCodes").value = job.codes;
    $("jobChecks").value = job.checks; $("jobResult").value = job.result;
    openTab("job");
  };
  const toReport = $("treeToReport");
  if (toReport) toReport.onclick = () => {
    (node.codes || []).forEach(c => { if (byCode[c] && !report.includes(c)) report.push(c); });
    store.set("obd-report", report); renderReport();
    $("treeMsg").textContent = "أُضيفت أكواد النتيجة إلى تقريرك.";
  };
  const restart = $("treeRestart");
  if (restart) restart.onclick = () => {
    treeState = {id: treeState.id, node: TREES[treeState.id].start, path: []};
    renderTree();
  };
}
$("treeChips").querySelectorAll(".chip").forEach(ch => {
  ch.onclick = () => {
    $("treeChips").querySelectorAll(".chip").forEach(c => c.classList.toggle("on", c === ch));
    treeState = {id: ch.dataset.tree, node: TREES[ch.dataset.tree].start, path: []};
    renderTree();
  };
});
renderTree();
function renderSessions() {
  $("sessionList").innerHTML = sessions.length ? sessions.map((sn, i) =>
    '<div class="lesson"><h4>' + esc(sn.title) + " — " + esc(sn.result) + "</h4>" +
    "<p>" + new Date(sn.ts).toLocaleString("ar") + " | أكواد: " +
    esc(sn.codes.join("، ") || "لا أكواد") + "</p>" +
    '<button type="button" class="btn ghost" data-resume="' + i + '">استئناف</button>' +
    '<button type="button" class="btn ghost" data-session-job="' + i + '">لبطاقة العمل</button>' +
    '<button type="button" class="btn ghost" data-session-del="' + i + '">حذف</button></div>'
  ).join("") : "<p>لا جلسات محفوظة بعد. أكمل شجرة تشخيص واضغط «حفظ الجلسة».</p>";
  $("sessionList").querySelectorAll("[data-resume]").forEach(btn => {
    btn.onclick = () => {
      const sn = sessions[Number(btn.dataset.resume)];
      treeState = {id: sn.treeId, node: sn.node, path: sn.path.slice()};
      renderTree();
    };
  });
  $("sessionList").querySelectorAll("[data-session-job]").forEach(btn => {
    btn.onclick = () => {
      const job = sessionToJob(sessions[Number(btn.dataset.sessionJob)]);
      $("jobComplaint").value = job.complaint; $("jobCodes").value = job.codes;
      $("jobChecks").value = job.checks; $("jobResult").value = job.result;
      openTab("job");
    };
  });
  $("sessionList").querySelectorAll("[data-session-del]").forEach(btn => {
    btn.onclick = () => {
      sessions.splice(Number(btn.dataset.sessionDel), 1);
      store.set("obd-sessions", sessions); renderSessions(); renderGarage();
    };
  });
}
renderSessions();
// Workshop job card
function jobFields() {
  return {vehicle: $("jobVehicle").value, vin: $("jobVin").value,
    complaint: $("jobComplaint").value, codes: $("jobCodes").value,
    checks: $("jobChecks").value, result: $("jobResult").value,
    tech: $("jobTech").value, odo: $("jobOdo").value};
}
function jobHtml(card) {
  const row = (k, v) => v ? "<tr><th>" + esc(k) + "</th><td>" + esc(v) + "</td></tr>" : "";
  return "<h1>بطاقة عمل ورشة — OBD Arabic</h1>" +
    "<p>التاريخ: " + new Date().toLocaleDateString("ar") + "</p><table>" +
    row("المركبة", card.vehicle) + row("رقم الهيكل (مخفي جزئيا)", card.vinMasked) +
    row("عداد الكيلومترات", card.odo) + row("شكوى العميل", card.complaint) +
    row("الأكواد المقروءة", card.codes.join("، ")) +
    row("فحوصات منفذة", card.checks) + row("النتيجة / التوصية", card.result) +
    row("الفني", card.tech) + "</table>" +
    (card.codes.length ? "<h2>معاني الأكواد</h2>" + card.codes.map(c => byCode[c] ?
      '<div class="rep-code"><p><span class="code">' + esc(c) + "</span> — " +
      esc(byCode[c].title_ar) + "</p><p><strong>أول فحص:</strong> " +
      esc(byCode[c].suggested_first_checks[0]) + "</p></div>" :
      '<div class="rep-code"><p><span class="code">' + esc(c) +
      "</span> — غير موجود في القاعدة القياسية (قد يكون خاصا بالصانع)</p></div>").join("") : "") +
    (card.hints.length ? "<h2>تلميحات السبب المشترك</h2><ul>" +
      card.hints.map(h => "<li>" + esc(h) + "</li>").join("") + "</ul>" : "") +
    '<div class="sign"><p>توقيع الفني: ______________</p><p>توقيع العميل: ______________</p></div>' +
    "<p>معلومات تعليمية عامة عن الأكواد القياسية، لا تغني عن دليل الصيانة الرسمي للصانع وإجراءات السلامة المعتمدة. لا يشارك رقم VIN كاملا علنا.</p>";
}
$("jobFromReport").onclick = () => { $("jobCodes").value = report.join(" "); };
$("printJobBtn").onclick = () => {
  const card = jobCard(jobFields());
  $("jobPreview").innerHTML = '<div class="panel">' + jobHtml(card) + "</div>";
  $("printReport").innerHTML = jobHtml(card);
  window.print();
};
// Gamified garage (local only)
function renderGarage() {
  const stats = garageStats({lessonsDone: lessonsDone.length, quizRight: quiz.right,
    flashKnown: flashState.known, streakBest: streakState.best,
    sessions: sessions.length, favs: favs.length});
  $("garageOut").innerHTML = "<p>المستوى <strong>" + stats.level + "</strong> — " +
    esc(stats.title) + " | نقاط الخبرة <strong>" + stats.xp + "</strong> (المستوى التالي عند " +
    stats.nextLevelXp + ")</p>" +
    '<div class="progress"><i style="width:' +
    Math.min(100, Math.round(stats.xp * 100 / stats.nextLevelXp)) + '%"></i></div>' +
    "<h3>الشارات (" + stats.earnedCount + " من " + stats.badges.length + ")</h3>" +
    stats.badges.map(b => '<span class="badge-card ' + (b.earned ? "earned" : "locked") +
      '">' + b.icon + " " + esc(b.label) + (b.earned ? " ✓" : "") + "</span>").join("");
  const todayHall = new Date().toISOString().slice(0, 10);
  const hallInput = {garage: {lessonsDone: lessonsDone.length,
      quizRight: quiz.right, flashKnown: flashState.known,
      streakBest: streakState.best, sessions: sessions.length,
      favs: favs.length},
    champions: store.get("obd-champions", []),
    daily: dailyStreak(store.get("obd-daily-history", []), todayHall),
    year: todayHall.slice(0, 4)};
  const hall = hallOfFame(hallInput);
  const wall = achievementWall(hallInput);
  $("wallOut").innerHTML = "<p><strong>اكتمل " + wall.percent +
    "٪ من الجدار</strong> (" + wall.earnedCount + "/" + wall.total + ")" +
    (wall.nextLocked ? " — الهدف التالي: " + esc(wall.nextLocked) :
      " — الجدار مكتمل 🎉") + "</p><p>" + wall.tiles.map(t =>
      '<span class="badge-card ' + (t.earned ? "earned" : "locked") +
      '">' + t.icon + " " + esc(t.label) + "<br><small>" +
      esc(t.detail) + "</small></span>").join("") + "</p>";
  $("hallOut").innerHTML = "<p><strong>" + esc(hall.rank) +
    "</strong> — نقاط القاعة <strong>" + hall.score + "</strong> | المستوى " +
    hall.level + " (" + esc(hall.title) + ") | الشارات " +
    hall.badgesEarned + " من " + hall.badgesTotal + "</p><p>" +
    (hall.earnedBadges.length ? esc(hall.earnedBadges.join("، ")) :
      "لا شارات بعد — أكمل درسا أو تحديا لتبدأ.") + "</p><p>" +
    "أبطال الأسابيع: " + hall.championWeeks +
    (hall.mostTitles ? " | الأكثر تتويجا: <strong>" +
      esc(hall.mostTitles.name) + "</strong> (" + hall.mostTitles.count +
      " لقبا)" : "") +
    (hall.seasonLeader ? " | متصدر الموسم: <strong>" +
      esc(hall.seasonLeader.name) + "</strong> (" +
      hall.seasonLeader.points + " نقطة)" : "") + "</p><p>" +
    "جولة اليوم: " + hall.dailyCorrect + " يوما صحيحا من " +
    hall.dailyPlayed + "، سلسلة حالية " + hall.dailyStreak +
    " | أفضل سلسلة دراسة " + hall.studyStreakBest + " يوم</p>";
  const wk = weeklyChallenge(new Date().toISOString().slice(0, 10));
  $("weeklyOut").innerHTML = "<p>" + esc(wk.text) + "</p>" +
    '<button type="button" class="btn ghost" id="weeklyGo">افتح مستكشف السيارة</button>';
  $("weeklyGo").onclick = () => openTab("explore");
  renderBoard();
}
function renderBoard() {
  const board = store.get("obd-garage-board", []);
  $("boardOut").innerHTML = board.length ?
    "<table class='cmp-t'><tr><th>الاسم</th><th>النقاط</th><th>التاريخ</th></tr>" +
    board.map(e => "<tr><td>" + esc(e.name) + "</td><td>" + e.xp + "</td><td>" +
      esc(e.date) + "</td></tr>").join("") + "</table>" :
    "<p>لا سجلات محلية بعد.</p>";
}
$("boardBtn").onclick = () => {
  const name = $("playerName").value.trim() || "فني الكراج";
  const stats = garageStats({lessonsDone: lessonsDone.length, quizRight: quiz.right,
    flashKnown: flashState.known, streakBest: streakState.best,
    sessions: sessions.length, favs: favs.length});
  const board = store.get("obd-garage-board", [])
    .filter(e => e.name !== name)
    .concat([{name, xp: stats.xp, date: new Date().toISOString().slice(0, 10)}])
    .sort((a, b) => b.xp - a.xp).slice(0, 10);
  store.set("obd-garage-board", board); renderBoard();
};
renderGarage();
$("hallShareBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const hall = hallOfFame({garage: {lessonsDone: lessonsDone.length,
      quizRight: quiz.right, flashKnown: flashState.known,
      streakBest: streakState.best, sessions: sessions.length,
      favs: favs.length},
    champions: store.get("obd-champions", []),
    daily: dailyStreak(store.get("obd-daily-history", []), today),
    year: today.slice(0, 4)});
  const text = hallShareText(hall, DATA.length);
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("hallMsg").textContent = "نُسخ نص قاعة المشاهير ✓ الصقه لأصدقائك.";
    }).catch(() => { $("hallMsg").textContent = text; });
  else $("hallMsg").textContent = text;
};
$("wallShareBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const wall = achievementWall({garage: {lessonsDone: lessonsDone.length,
      quizRight: quiz.right, flashKnown: flashState.known,
      streakBest: streakState.best, sessions: sessions.length,
      favs: favs.length},
    champions: store.get("obd-champions", []),
    daily: dailyStreak(store.get("obd-daily-history", []), today),
    year: today.slice(0, 4)});
  const text = achievementWallShareText(wall, DATA.length);
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent = "نُسخ نص جدار الإنجازات ✓ الصقه لأصدقائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};

$("wallPosterBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const wall = achievementWall({garage: {lessonsDone: lessonsDone.length,
      quizRight: quiz.right, flashKnown: flashState.known,
      streakBest: streakState.best, sessions: sessions.length,
      favs: favs.length},
    champions: store.get("obd-champions", []),
    daily: dailyStreak(store.get("obd-daily-history", []), today),
    year: today.slice(0, 4)});
  printPoster(posterAchievementData(DATA.length, wall));
};
$("wallExportBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const wall = achievementWall({garage: {lessonsDone: lessonsDone.length,
      quizRight: quiz.right, flashKnown: flashState.known,
      streakBest: streakState.best, sessions: sessions.length,
      favs: favs.length},
    champions: store.get("obd-champions", []),
    daily: dailyStreak(store.get("obd-daily-history", []), today),
    year: today.slice(0, 4)});
  const text = wallProgressExport(wall, DATA.length, today);
  try {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([text],
      {type: "application/json"}));
    a.download = "obd-arabic-wall-" + today + ".json";
    a.click(); URL.revokeObjectURL(a.href);
    $("wallMsg").textContent = "نُزّل ملف تقدم الجدار JSON ✓ محلي فقط.";
  } catch (e) { $("wallMsg").textContent = text; }
};
$("wallImportBtn").onclick = () => { $("wallImportFile").click(); };
$("wallImportFile").onchange = (ev) => {
  const file = ev.target.files && ev.target.files[0];
  ev.target.value = "";
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    const snap = wallProgressImport(reader.result);
    if (!snap) {
      $("wallMsg").textContent =
        "ملف غير صالح: اختر ملف تقدم جدار JSON صدّرته من OBD Arabic.";
      return;
    }
    const today = new Date().toISOString().slice(0, 10);
    const mine = achievementWall({garage: {lessonsDone: lessonsDone.length,
        quizRight: quiz.right, flashKnown: flashState.known,
        streakBest: streakState.best, sessions: sessions.length,
        favs: favs.length},
      champions: store.get("obd-champions", []),
      daily: dailyStreak(store.get("obd-daily-history", []), today),
      year: today.slice(0, 4)});
    lastWallCompare = {mine, snap};
    const wallHistory = wallCompareHistoryAdd(
      store.get("obd-wall-compare-history", []), mine, snap, today);
    store.set("obd-wall-compare-history", wallHistory);
    $("wallCompareShareBtn").hidden = false;
    $("wallComparePosterBtn").hidden = false;
    $("wallMsg").textContent = wallImportSummary(snap) + "\n" +
      wallCompareText(mine, snap) +
      "\n🗂️ حُفظت المقارنة في سجلك المحلي (" + wallHistory.length +
      " من 20).";
  };
  reader.onerror = () => {
    $("wallMsg").textContent = "تعذرت قراءة الملف؛ حاول مجددا.";
  };
  reader.readAsText(file);
};
let lastWallCompare = null;
$("wallCompareShareBtn").onclick = () => {
  if (!lastWallCompare) {
    $("wallMsg").textContent = "استورد ملف جدار زميل أولا لتظهر المقارنة.";
    return;
  }
  const text = wallCompareShareText(lastWallCompare.mine,
    lastWallCompare.snap, DATA.length);
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent = "نُسخ نص مقارنة الجدارين ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallComparePosterBtn").onclick = () => {
  if (!lastWallCompare) {
    $("wallMsg").textContent = "استورد ملف جدار زميل أولا لتظهر المقارنة.";
    return;
  }
  printPoster(posterWallCompareData(DATA.length,
    lastWallCompare.mine, lastWallCompare.snap));
};
$("wallHistoryBtn").onclick = () => {
  $("wallMsg").textContent = wallCompareHistoryText(
    store.get("obd-wall-compare-history", []));
};
$("wallHistoryShareBtn").onclick = () => {
  const text = wallHistoryShareText(
    store.get("obd-wall-compare-history", []), DATA.length);
  if (!text) {
    $("wallMsg").textContent = wallCompareHistoryText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent = "نُسخ نص سجل المقارنات ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallHistoryClearBtn").onclick = () => {
  const history = store.get("obd-wall-compare-history", []);
  if (!Array.isArray(history) || !history.length) {
    $("wallMsg").textContent = wallCompareHistoryText([]);
    return;
  }
  if (!confirm("مسح سجل مقارنات الجدارين المحلي (" + history.length +
      " مقارنة)؟ تقدمك نفسه لن يتأثر.")) return;
  store.set("obd-wall-compare-history", wallHistoryClear(history));
  $("wallMsg").textContent =
    "مُسح سجل مقارنات الجدارين ✓ تقدمك المحلي كما هو.";
};
$("wallHistoryPosterBtn").onclick = () => {
  const poster = posterWallHistoryData(DATA.length,
    store.get("obd-wall-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent = wallCompareHistoryText([]);
    return;
  }
  printPoster(poster);
};
$("wallHistoryStreakBtn").onclick = () => {
  $("wallMsg").textContent = wallHistoryStreakText(
    store.get("obd-wall-compare-history", []));
};
$("wallHistoryStreakShareBtn").onclick = () => {
  const text = wallHistoryStreakShareText(
    store.get("obd-wall-compare-history", []), DATA.length);
  if (!text) {
    $("wallMsg").textContent = wallHistoryStreakText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent = "نُسخ نص سلسلة التقدم ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallHistoryStreakPosterBtn").onclick = () => {
  const poster = posterWallStreakData(DATA.length,
    store.get("obd-wall-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent = wallHistoryStreakText([]);
    return;
  }
  printPoster(poster);
};
$("wallHistoryStreakMilestonesBtn").onclick = () => {
  $("wallMsg").textContent = wallStreakMilestonesText(
    store.get("obd-wall-compare-history", []));
};
$("wallStreakMilestonesShareBtn").onclick = () => {
  const text = wallStreakMilestonesShareText(
    store.get("obd-wall-compare-history", []), DATA.length);
  if (!text) {
    $("wallMsg").textContent = wallStreakMilestonesText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent = "نُسخ نص معالم السلسلة ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallStreakMilestonesPosterBtn").onclick = () => {
  const poster = posterWallStreakMilestonesData(DATA.length,
    store.get("obd-wall-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent = wallStreakMilestonesText([]);
    return;
  }
  printPoster(poster);
};
$("wallMilestoneCountdownBtn").onclick = () => {
  $("wallMsg").textContent = wallMilestoneCountdownText(
    store.get("obd-wall-compare-history", []));
};
$("wallMilestoneCountdownShareBtn").onclick = () => {
  const text = wallMilestoneCountdownShareText(
    store.get("obd-wall-compare-history", []), DATA.length);
  if (!text) {
    $("wallMsg").textContent = wallMilestoneCountdownText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent = "نُسخ نص العد التنازلي ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneCountdownPosterBtn").onclick = () => {
  const poster = posterWallMilestoneCountdownData(DATA.length,
    store.get("obd-wall-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent = wallMilestoneCountdownText([]);
    return;
  }
  printPoster(poster);
};
$("wallMilestoneDatesBtn").onclick = () => {
  $("wallMsg").textContent = wallMilestoneDatesText(
    store.get("obd-wall-compare-history", []));
};
$("wallMilestoneDatesShareBtn").onclick = () => {
  const text = wallMilestoneDatesShareText(
    store.get("obd-wall-compare-history", []), DATA.length);
  if (!text) {
    $("wallMsg").textContent = wallMilestoneDatesText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent = "نُسخ نص تواريخ المعالم ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneDatesPosterBtn").onclick = () => {
  const poster = posterWallMilestoneDatesData(DATA.length,
    store.get("obd-wall-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent = wallMilestoneDatesText([]);
    return;
  }
  printPoster(poster);
};
$("wallMilestoneDatesExportBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const text = wallMilestoneDatesExport(
    store.get("obd-wall-compare-history", []), DATA.length,
    today);
  if (!text) {
    $("wallMsg").textContent = wallMilestoneDatesText([]);
    return;
  }
  try {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([text],
      {type: "application/json"}));
    a.download = "obd-arabic-milestone-dates-" + today + ".json";
    a.click(); URL.revokeObjectURL(a.href);
    $("wallMsg").textContent =
      "نُزّل ملف تواريخ المعالم JSON ✓ محلي فقط، لا ترتيب عالمي.";
  } catch (e) { $("wallMsg").textContent = text; }
};
$("wallMilestoneDatesImportBtn").onclick = () => {
  $("wallMilestoneDatesImportFile").click();
};
$("wallMilestoneDatesImportFile").onchange = (ev) => {
  const file = ev.target.files && ev.target.files[0];
  ev.target.value = "";
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    const snap = wallMilestoneDatesImport(reader.result);
    if (!snap) {
      $("wallMsg").textContent =
        "ملف غير صالح: اختر ملف تواريخ معالم JSON صدّره زميلك من OBD Arabic.";
      return;
    }
    lastMilestoneDatesCompare = {
      history: store.get("obd-wall-compare-history", []), snap};
    const datesHistory = wallMilestoneDatesHistoryAdd(
      store.get("obd-milestone-dates-compare-history", []),
      lastMilestoneDatesCompare.history, snap,
      new Date().toISOString().slice(0, 10));
    store.set("obd-milestone-dates-compare-history", datesHistory);
    $("wallMsg").textContent = wallMilestoneDatesCompareText(
      lastMilestoneDatesCompare.history, snap) +
      "\n🗂️ حُفظت المقارنة في سجل مقارنات التواريخ المحلي (" +
      datesHistory.length + " مقارنة محفوظة).";
  };
  reader.onerror = () => {
    $("wallMsg").textContent = "تعذرت قراءة الملف؛ حاول مجددا.";
  };
  reader.readAsText(file);
};
let lastMilestoneDatesCompare = null;
$("wallMilestoneDatesCompareShareBtn").onclick = () => {
  if (!lastMilestoneDatesCompare) {
    $("wallMsg").textContent =
      "استورد ملف تواريخ معالم زميل أولا لتظهر المقارنة.";
    return;
  }
  const text = wallMilestoneDatesCompareShareText(
    lastMilestoneDatesCompare.history,
    lastMilestoneDatesCompare.snap, DATA.length);
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent =
        "نُسخ نص مقارنة تواريخ المعالم ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneDatesComparePosterBtn").onclick = () => {
  if (!lastMilestoneDatesCompare) {
    $("wallMsg").textContent =
      "استورد ملف تواريخ معالم زميل أولا لتظهر المقارنة.";
    return;
  }
  printPoster(posterWallMilestoneDatesCompareData(DATA.length,
    lastMilestoneDatesCompare.history,
    lastMilestoneDatesCompare.snap));
};
$("wallMilestoneDatesHistoryBtn").onclick = () => {
  $("wallMsg").textContent = wallMilestoneDatesHistoryText(
    store.get("obd-milestone-dates-compare-history", []));
};
$("wallMilestoneDatesHistoryShareBtn").onclick = () => {
  const text = wallMilestoneDatesHistoryShareText(
    store.get("obd-milestone-dates-compare-history", []), DATA.length);
  if (!text) {
    $("wallMsg").textContent = wallMilestoneDatesHistoryText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent =
        "نُسخ نص سجل مقارنات التواريخ ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneDatesHistoryClearBtn").onclick = () => {
  const history = store.get("obd-milestone-dates-compare-history", []);
  if (!Array.isArray(history) || !history.length) {
    $("wallMsg").textContent = wallMilestoneDatesHistoryText([]);
    return;
  }
  if (!confirm("مسح سجل مقارنات تواريخ المعالم المحلي (" +
      history.length + " مقارنة)؟ تقدمك نفسه لن يُمس."))
    return;
  store.set("obd-milestone-dates-compare-history",
    wallMilestoneDatesHistoryClear(history));
  $("wallMsg").textContent =
    "مُسح سجل مقارنات التواريخ ✓ تقدمك ومعالمك لم تُمس.";
};
$("wallMilestoneDatesHistoryPosterBtn").onclick = () => {
  const poster = posterWallMilestoneDatesHistoryData(DATA.length,
    store.get("obd-milestone-dates-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent = wallMilestoneDatesHistoryText([]);
    return;
  }
  printPoster(poster);
};
$("wallMilestoneDatesHistoryStreakBtn").onclick = () => {
  $("wallMsg").textContent = wallMilestoneDatesHistoryStreakText(
    store.get("obd-milestone-dates-compare-history", []));
};
$("wallMilestoneDatesHistoryStreakShareBtn").onclick = () => {
  const text = wallMilestoneDatesHistoryStreakShareText(
    store.get("obd-milestone-dates-compare-history", []), DATA.length);
  if (!text) {
    $("wallMsg").textContent = wallMilestoneDatesHistoryStreakText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent =
        "نُسخ نص سلسلة الأسبقية بالتواريخ ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneDatesHistoryStreakPosterBtn").onclick = () => {
  const poster = posterWallMilestoneDatesHistoryStreakData(DATA.length,
    store.get("obd-milestone-dates-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent = wallMilestoneDatesHistoryStreakText([]);
    return;
  }
  printPoster(poster);
};
$("wallMilestoneDatesStreakMilestonesBtn").onclick = () => {
  $("wallMsg").textContent =
    wallMilestoneDatesStreakMilestonesText(
      store.get("obd-milestone-dates-compare-history", []));
};
$("wallMilestoneDatesStreakMilestonesShareBtn").onclick = () => {
  const text = wallMilestoneDatesStreakMilestonesShareText(
    store.get("obd-milestone-dates-compare-history", []),
    DATA.length);
  if (!text) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent =
        "نُسخ نص معالم سلسلة الأسبقية بالتواريخ ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneDatesStreakMilestonesPosterBtn").onclick = () => {
  const poster = posterWallMilestoneDatesStreakMilestonesData(
    DATA.length,
    store.get("obd-milestone-dates-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesText([]);
    return;
  }
  printPoster(poster);
};

$("wallMilestoneDatesStreakMilestonesExportBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const text = wallMilestoneDatesStreakMilestonesExport(
    store.get("obd-milestone-dates-compare-history", []),
    DATA.length, today);
  if (!text) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesText([]);
    return;
  }
  try {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([text],
      {type: "application/json"}));
    a.download = "obd-arabic-dates-streak-milestones-" +
      today + ".json";
    a.click(); URL.revokeObjectURL(a.href);
    $("wallMsg").textContent =
      "نُزّل ملف معالم سلسلة الأسبقية JSON ✓ محلي فقط، لا ترتيب عالمي.";
  } catch (e) { $("wallMsg").textContent = text; }
};
$("wallMilestoneDatesStreakMilestonesImportBtn").onclick = () => {
  $("wallMilestoneDatesStreakMilestonesImportFile").click();
};
$("wallMilestoneDatesStreakMilestonesImportFile").onchange = (ev) => {
  const file = ev.target.files && ev.target.files[0];
  ev.target.value = "";
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    const snap = wallMilestoneDatesStreakMilestonesImport(
      reader.result);
    if (!snap) {
      $("wallMsg").textContent =
        "ملف غير صالح: اختر ملف معالم سلسلة أسبقية JSON صدّره زميلك من OBD Arabic.";
      return;
    }
    lastMilestoneDatesStreakMilestonesCompare = {
      history: store.get("obd-milestone-dates-compare-history", []),
      snap};
    const milestonesHistory =
      wallMilestoneDatesStreakMilestonesCompareHistoryAdd(
        store.get("obd-dates-streak-milestones-compare-history", []),
        lastMilestoneDatesStreakMilestonesCompare.history, snap,
        new Date().toISOString().slice(0, 10));
    store.set("obd-dates-streak-milestones-compare-history",
      milestonesHistory);
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesCompareText(
        lastMilestoneDatesStreakMilestonesCompare.history,
        snap) + "\n🗂️ حُفظت المقارنة في سجلك المحلي (" +
        milestonesHistory.length + " مقارنة محفوظة).";
  };
  reader.onerror = () => {
    $("wallMsg").textContent = "تعذرت قراءة الملف؛ حاول مجددا.";
  };
  reader.readAsText(file);
};
let lastMilestoneDatesStreakMilestonesCompare = null;
$("wallMilestoneDatesStreakMilestonesCompareShareBtn").onclick = () => {
  if (!lastMilestoneDatesStreakMilestonesCompare) {
    $("wallMsg").textContent =
      "استورد أولا ملف معالم سلسلة أسبقية زميل JSON لتظهر المقارنة هنا، ثم شاركها.";
    return;
  }
  const text = wallMilestoneDatesStreakMilestonesCompareShareText(
    lastMilestoneDatesStreakMilestonesCompare.history,
    lastMilestoneDatesStreakMilestonesCompare.snap, DATA.length);
  if (!text) {
    $("wallMsg").textContent =
      "استورد أولا ملف معالم سلسلة أسبقية زميل JSON لتظهر المقارنة هنا، ثم شاركها.";
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent =
        "نُسخ نص مقارنة معالم سلسلة الأسبقية ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneDatesStreakMilestonesComparePosterBtn").onclick = () => {
  if (!lastMilestoneDatesStreakMilestonesCompare) {
    $("wallMsg").textContent =
      "استورد أولا ملف معالم سلسلة أسبقية زميل JSON لتظهر المقارنة هنا، ثم اطبع ملصقها.";
    return;
  }
  const poster = posterWallMilestoneDatesStreakMilestonesCompareData(
    DATA.length,
    lastMilestoneDatesStreakMilestonesCompare.history,
    lastMilestoneDatesStreakMilestonesCompare.snap);
  if (!poster) {
    $("wallMsg").textContent =
      "استورد أولا ملف معالم سلسلة أسبقية زميل JSON لتظهر المقارنة هنا، ثم اطبع ملصقها.";
    return;
  }
  printPoster(poster);
};

$("wallMilestoneDatesStreakMilestonesCompareHistoryBtn").onclick = () => {
  $("wallMsg").textContent =
    wallMilestoneDatesStreakMilestonesCompareHistoryText(
      store.get("obd-dates-streak-milestones-compare-history", []));
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryShareBtn").onclick = () => {
  const text =
    wallMilestoneDatesStreakMilestonesCompareHistoryShareText(
      store.get("obd-dates-streak-milestones-compare-history", []),
      DATA.length);
  if (!text) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesCompareHistoryText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent =
        "نُسخ نص سجل مقارنات معالم سلسلة الأسبقية ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryClearBtn").onclick = () => {
  const history =
    store.get("obd-dates-streak-milestones-compare-history", []);
  if (!history.length) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesCompareHistoryText([]);
    return;
  }
  if (!confirm("مسح سجل مقارنات معالم سلسلة الأسبقية المحلي (" +
      history.length + " مقارنة)؟ تقدمك ومعالمك لن يتأثرا."))
    return;
  store.set("obd-dates-streak-milestones-compare-history",
    wallMilestoneDatesStreakMilestonesCompareHistoryClear(history));
  $("wallMsg").textContent =
    "مُسح سجل مقارنات معالم سلسلة الأسبقية 🗑️ تقدمك ومعالمك كما هما.";
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryPosterBtn").onclick =
  () => {
  const poster =
    posterWallMilestoneDatesStreakMilestonesCompareHistoryData(
      DATA.length,
      store.get("obd-dates-streak-milestones-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesCompareHistoryText([]);
    return;
  }
  printPoster(poster);
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakBtn")
  .onclick = () => {
  $("wallMsg").textContent =
    wallMilestoneDatesStreakMilestonesCompareHistoryStreakText(
      store.get("obd-dates-streak-milestones-compare-history", []));
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakShareBtn")
  .onclick = () => {
  const text =
    wallMilestoneDatesStreakMilestonesCompareHistoryStreakShareText(
      store.get("obd-dates-streak-milestones-compare-history", []),
      DATA.length);
  if (!text) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesCompareHistoryStreakText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent =
        "نُسخ نص سلسلة تقدم معالم السلسلة ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakPosterBtn")
  .onclick = () => {
  const poster =
    posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakData(
      DATA.length,
      store.get("obd-dates-streak-milestones-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesCompareHistoryStreakText([]);
    return;
  }
  printPoster(poster);
};
let lastMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompare = null;
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesBtn")
  .onclick = () => {
  $("wallMsg").textContent =
    wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesText(
      store.get("obd-dates-streak-milestones-compare-history", []));
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesShareBtn")
  .onclick = () => {
  const text =
    wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesShareText(
      store.get("obd-dates-streak-milestones-compare-history", []),
      DATA.length);
  if (!text) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesText([]);
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent =
        "نُسخ نص معالم سلسلة تقدم معالم السلسلة ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesPosterBtn")
  .onclick = () => {
  const poster =
    posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesData(
      DATA.length,
      store.get("obd-dates-streak-milestones-compare-history", []));
  if (!poster) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesText([]);
    return;
  }
  printPoster(poster);
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesExportBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const text = wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesExport(
    store.get("obd-dates-streak-milestones-compare-history", []),
    DATA.length, today);
  if (!text) {
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesText([]);
    return;
  }
  try {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([text],
      {type: "application/json"}));
    a.download = "obd-arabic-milestones-history-streak-milestones-" +
      today + ".json";
    a.click(); URL.revokeObjectURL(a.href);
    $("wallMsg").textContent =
      "نُزّل ملف معالم سلسلة تقدم معالم السلسلة JSON ✓ محلي فقط، لا ترتيب عالمي.";
  } catch (e) { $("wallMsg").textContent = text; }
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesImportBtn").onclick = () => {
  $("wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesImportFile").click();
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesImportFile").onchange = (ev) => {
  const file = ev.target.files && ev.target.files[0];
  ev.target.value = "";
  if (!file) return;
  const reader = new FileReader();
  reader.onload = () => {
    const snap = wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesImport(
      reader.result);
    if (!snap) {
      $("wallMsg").textContent =
        "ملف غير صالح: اختر ملف معالم سلسلة تقدم معالم السلسلة JSON صدّره زميلك من OBD Arabic.";
      return;
    }
    lastMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompare = {
      history: store.get("obd-dates-streak-milestones-compare-history", []),
      snap};
    $("wallMsg").textContent =
      wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareText(
        lastMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompare.history,
        snap);
  };
  reader.onerror = () => {
    $("wallMsg").textContent = "تعذرت قراءة الملف؛ حاول مجددا.";
  };
  reader.readAsText(file);
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareShareBtn").onclick = () => {
  if (!lastMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompare) {
    $("wallMsg").textContent =
      "استورد أولا ملف معالم سلسلة تقدم زميل JSON لتظهر المقارنة هنا، ثم شاركها.";
    return;
  }
  const text = wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareShareText(
    lastMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompare.history,
    lastMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompare.snap,
    DATA.length);
  if (!text) {
    $("wallMsg").textContent =
      "استورد أولا ملف معالم سلسلة تقدم زميل JSON لتظهر المقارنة هنا، ثم شاركها.";
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("wallMsg").textContent =
        "نُسخ نص مقارنة معالم سلسلة تقدم معالم السلسلة ✓ الصقه لزملائك.";
    }).catch(() => { $("wallMsg").textContent = text; });
  else $("wallMsg").textContent = text;
};
$("wallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesComparePosterBtn").onclick = () => {
  if (!lastMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompare) {
    $("wallMsg").textContent =
      "استورد أولا ملف معالم سلسلة تقدم زميل JSON لتظهر المقارنة هنا، ثم اطبع ملصقها.";
    return;
  }
  const poster =
    posterWallMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompareData(
      DATA.length,
      lastMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompare.history,
      lastMilestoneDatesStreakMilestonesCompareHistoryStreakMilestonesCompare.snap);
  if (!poster) {
    $("wallMsg").textContent =
      "استورد أولا ملف معالم سلسلة تقدم زميل JSON لتظهر المقارنة هنا، ثم اطبع ملصقها.";
    return;
  }
  printPoster(poster);
};
$("hallPosterBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const hall = hallOfFame({garage: {lessonsDone: lessonsDone.length,
      quizRight: quiz.right, flashKnown: flashState.known,
      streakBest: streakState.best, sessions: sessions.length,
      favs: favs.length},
    champions: store.get("obd-champions", []),
    daily: dailyStreak(store.get("obd-daily-history", []), today),
    year: today.slice(0, 4)});
  printPoster(posterHallData(DATA.length, hall));
};
// Interactive glossary
function renderGlossary() {
  const terms = searchGlossary($("glossQ").value);
  $("glossOut").innerHTML = terms.length ? terms.map(g =>
    '<div class="lesson"><h3><span class="mono">' + esc(g.term) + "</span> — " +
    esc(g.ar) + "</h3><p>" + esc(g.def) + "</p></div>").join("") :
    "<p>لا مصطلح مطابق. جرّب الاختصار الإنجليزي كما يظهر في جهاز الفحص.</p>";
}
$("glossQ").addEventListener("input", renderGlossary);
renderGlossary();
// PWA install prompt helper
let deferredInstall = null;
window.addEventListener("beforeinstallprompt", ev => {
  ev.preventDefault(); deferredInstall = ev; $("installBtn").hidden = false;
});
$("installBtn").onclick = async () => {
  if (!deferredInstall) {
    $("installMsg").textContent =
      "من قائمة المتصفح اختر «إضافة إلى الشاشة الرئيسية» لتثبيته والعمل دون إنترنت.";
    return;
  }
  deferredInstall.prompt();
  const choice = await deferredInstall.userChoice;
  $("installMsg").textContent = choice.outcome === "accepted" ?
    "تم التثبيت؛ افتحه من شاشتك الرئيسية دون إنترنت." : "يمكنك تثبيته لاحقا من قائمة المتصفح.";
  deferredInstall = null; $("installBtn").hidden = true;
};
window.addEventListener("appinstalled", () => { $("installBtn").hidden = true; });


// Dialect alias chips (Saudi workshop slang examples)
$("aliasChips").innerHTML = ["بواجي","بلف الحرارة","طرمبة بنزين","دبة التلوث",
  "حساس القربة","نتعة القير","لمبة المكينة","سخانات الديزل"].map(w =>
  '<button type="button" class="chip" data-alias="' + esc(w) + '">' + esc(w) + "</button>").join("");
$("aliasChips").querySelectorAll(".chip").forEach(ch => {
  ch.onclick = () => { q.value = ch.dataset.alias; render(); };
});
// Spaced repetition review queue
let srsState = store.get("obd-srs", {});
let srsQueue = [], srsCurrent = null;
function todayStr() { return new Date().toISOString().slice(0, 10); }
function renderSrsStats() {
  const st = srsStats(srsState, todayStr());
  $("srsStats").textContent = st.total ?
    "بطاقات في جدولك: " + st.total + " | مستحقة اليوم: " + st.due +
    " | ثبتت (مراجعتان فأكثر): " + st.learned +
    (st.nextDue ? " | أقرب مراجعة قادمة: " + st.nextDue : "") :
    "لا بطاقات في جدولك بعد؛ قيّم أي بطاقة مذاكرة أو ابدأ مراجعة اليوم لتنشئ أول بطاقاتك.";
}
function showSrsCard() {
  if (!srsQueue.length) {
    srsCurrent = null;
    $("srsBox").innerHTML = "<p>انتهت مراجعة اليوم 🎉 عد غدا للبطاقات المستحقة، أو قيّم بطاقات جديدة من الأعلى.</p>";
    renderSrsStats(); return;
  }
  srsCurrent = flashcardFor(srsQueue[0]);
  $("srsBox").innerHTML = '<div class="flash" id="srsFlash"><div class="flash-inner">' +
    '<div class="flash-face"><span class="code">' + esc(srsCurrent.code) +
    "</span><p>ما معناه وأول فحص له؟ اضغط البطاقة لقلبها</p></div>" +
    '<div class="flash-face flash-back">' + esc(srsCurrent.back) + "</div></div></div>" +
    "<p style='text-align:center'>قيّم تذكّرك: " +
    [[1,"نسيت"],[3,"صعب"],[4,"جيد"],[5,"سهل"]].map(([g, label]) =>
      '<button type="button" class="btn ghost" data-grade="' + g + '">' + label + "</button>").join("") +
    "</p><p>المتبقي في جلسة اليوم: " + srsQueue.length + "</p>";
  $("srsFlash").onclick = () => $("srsFlash").classList.toggle("flipped");
  $("srsBox").querySelectorAll("[data-grade]").forEach(btn => {
    btn.onclick = () => {
      const code = srsQueue.shift();
      srsState[code] = gradeSrs(srsState[code] || {code},
        Number(btn.dataset.grade), todayStr());
      store.set("obd-srs", srsState);
      flashState.total++;
      if (Number(btn.dataset.grade) >= 3) flashState.known++;
      store.set("obd-flash", flashState); renderStreak(); renderGarage();
      showSrsCard();
    };
  });
}
$("srsStart").onclick = () => {
  srsQueue = srsDueQueue(srsState, todayStr(), 20);
  if (!srsQueue.length) {
    const fresh = [...favs.filter(c => !srsState[c]),
      ...DATA.filter(r => !srsState[r.code]).slice(0, 200)
        .map(r => r.code).filter(c => !favs.includes(c))];
    srsQueue = [...new Set(fresh)].slice(0, 10);
    if (!srsQueue.length) {
      $("srsBox").innerHTML = "<p>لا بطاقات مستحقة ولا جديدة؛ جدولك مكتمل اليوم.</p>";
      return;
    }
    $("srsBox").innerHTML = "<p>لا مستحقات اليوم؛ هذه بطاقات جديدة لجدولك:</p>";
  }
  showSrsCard();
};
renderSrsStats();
// Teacher exam generator + printing (answer key on its own page)
for (const [key, name] of Object.entries(SYSTEMS)) {
  const o = document.createElement("option"); o.value = key; o.textContent = name;
  $("examSystem").appendChild(o);
}
for (const l of LESSONS) {
  const o = document.createElement("option"); o.value = l.id; o.textContent = l.title;
  $("examLesson").appendChild(o);
}
let currentExam = null;
function examHtml(exam, withKey) {
  const letters = "أبجد";
  let html = "<h1>" + esc(exam.title) + "</h1>" +
    "<p>الاسم: " + esc($("examName").value.trim() || "________________") +
    " | التاريخ: " + new Date().toLocaleDateString("ar") +
    " | عدد الأسئلة: " + exam.count + "</p>" +
    "<p>" + esc(exam.disclaimer) + "</p>" +
    exam.questions.map((qq, i) =>
      '<div class="rep-code"><p><strong>' + (i + 1) + ". " + esc(qq.question) +
      "</strong></p>" + qq.options.map((o, j) =>
        "<p>" + letters[j] + ") " + esc(o) + "</p>").join("") + "</div>").join("");
  if (withKey) html += '<div class="page-break"></div>' + examKeyHtml(exam);
  return html;
}
function examKeyHtml(exam) {
  return "<h1>مفتاح إجابة: " + esc(exam.title) + "</h1>" +
    "<p>للمعلم فقط — لا توزع هذه الصفحة مع ورقة الأسئلة.</p>" +
    "<table><tr><th>السؤال</th><th>الكود</th><th>الإجابة</th></tr>" +
    examAnswerKey(exam).map(k => "<tr><td>" + k.n + "</td><td><span class='code'>" +
      esc(k.code) + "</span></td><td>" + esc(k.letter) + ") " + esc(k.answer) +
      "</td></tr>").join("") + "</table><p>" + esc(exam.disclaimer) + "</p>";
}
$("examGen").onclick = () => {
  const seed = $("examSeed").value.trim();
  currentExam = makeExam({
    system: $("examSource").value === "system" ? $("examSystem").value : "",
    lessonId: $("examSource").value === "lesson" ? $("examLesson").value : "",
    count: Number($("examCount").value) || 10,
    title: $("examTitle").value.trim(),
    rand: seed ? seededRand("exam-" + seed) : Math.random});
  $("examOut").innerHTML = currentExam ?
    '<div class="panel">' + examHtml(currentExam, false) + "</div>" :
    "<p>تعذر توليد الاختبار؛ اختر نظاما أو درسا صالحا.</p>";
};
$("examPrint").onclick = () => {
  if (!currentExam) $("examGen").click();
  if (!currentExam) return;
  $("printReport").innerHTML = examHtml(currentExam, false);
  window.print();
};
$("examKeyPrint").onclick = () => {
  if (!currentExam) $("examGen").click();
  if (!currentExam) return;
  $("printReport").innerHTML = examKeyHtml(currentExam);
  window.print();
};
// Local progress backup: export / import / reset (confirm before overwrite)
function collectProgress() {
  const data = {};
  for (const k of PROGRESS_KEYS) {
    try {
      const v = JSON.parse(localStorage.getItem(k));
      if (v !== null && v !== undefined) data[k] = v;
    } catch (e) {}
  }
  return data;
}
$("exportBtn").onclick = () => {
  const backup = exportProgress(collectProgress(), todayStr());
  const text = JSON.stringify(backup, null, 2);
  $("backupText").value = text;
  const blob = new Blob([text], {type: "application/json"});
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "obd-arabic-progress-" + todayStr() + ".json";
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  $("backupMsg").textContent = "صُدّر تقدمك إلى ملف JSON، ونسخته في المربع أسفل للنسخ اليدوي.";
};
function applyImport(text) {
  let parsed;
  try { parsed = JSON.parse(text); }
  catch (e) { $("backupMsg").textContent = "النص ليس JSON صالحا؛ لم يتغير تقدمك."; return; }
  const checked = validateProgress(parsed);
  if (!checked.ok) {
    $("backupMsg").textContent = "رفض الاستيراد: " + checked.errors.join("؛ ") +
      " — لم يتغير تقدمك.";
    return;
  }
  if (!confirm("سيستبدل الاستيراد تقدمك الحالي على هذا الجهاز. متابعة؟")) {
    $("backupMsg").textContent = "أُلغي الاستيراد؛ تقدمك كما هو.";
    return;
  }
  for (const k of PROGRESS_KEYS) localStorage.removeItem(k);
  for (const [k, v] of Object.entries(checked.data)) store.set(k, v);
  $("backupMsg").textContent = "استُورد التقدم؛ تعاد تحميل الصفحة لتطبيقه.";
  setTimeout(() => location.reload(), 600);
}
$("importTextBtn").onclick = () => applyImport($("backupText").value);
$("importFile").addEventListener("change", ev => {
  const file = ev.target.files[0];
  if (!file) return;
  file.text().then(applyImport).catch(() => {
    $("backupMsg").textContent = "تعذر قراءة الملف؛ لم يتغير تقدمك.";
  });
  ev.target.value = "";
});
$("resetBtn").onclick = () => {
  if (!confirm("تصفير نهائي: سيحذف مفضلتك ودروسك ونقاطك وجلساتك وبطاقاتك من هذا الجهاز. صدّرت نسخة احتياطية؟")) return;
  if (!confirm("تأكيد أخير: حذف كل التقدم المحلي الآن؟")) return;
  for (const k of PROGRESS_KEYS) localStorage.removeItem(k);
  $("backupMsg").textContent = "صُفّر التقدم؛ تعاد تحميل الصفحة.";
  setTimeout(() => location.reload(), 600);
};


function examExplainHtml(exam) {
  return "<h1>ورقة شرح: " + esc(exam.title) + "</h1>" +
    "<p>توزع بعد الاختبار فقط؛ تشرح كل إجابة بسببها الشائع وفحصها الأول.</p>" +
    examExplanations(exam).map(k =>
      '<div class="rep-code"><p><strong>' + k.n + ". <span class='code'>" +
      esc(k.code) + "</span> — " + esc(k.answer) + "</strong></p><p>" +
      esc(k.explanation) + "</p></div>").join("") +
    "<p>" + esc(exam.disclaimer) + "</p>";
}
$("examExplainPrint").onclick = () => {
  if (!currentExam) $ ("examGen").click();
  if (!currentExam) return;
  $("printReport").innerHTML = examExplainHtml(currentExam);
  window.print();
};
// Case studies: reveal steps one at a time
let caseState = {id: CASES[0].id, shown: 0};
function renderCase() {
  const c = caseById(caseState.id);
  $("caseChips").innerHTML = CASES.map(x =>
    '<button type="button" class="chip' + (x.id === c.id ? " on" : "") +
    '" data-case="' + x.id + '">' + esc(x.title) + "</button>").join("");
  $("caseChips").querySelectorAll("[data-case]").forEach(ch => {
    ch.onclick = () => { caseState = {id: ch.dataset.case, shown: 0}; renderCase(); };
  });
  let html = "<h3>" + esc(c.title) + "</h3><p><strong>المركبة:</strong> " +
    esc(c.vehicle) + "</p><p><strong>الشكوى:</strong> " + esc(c.complaint) + "</p><p>" +
    c.codes.filter(x => byCode[x]).map(x =>
      '<button type="button" class="chip" data-code="' + x +
      '"><span class="code">' + x + "</span></button>").join("") + "</p>";
  html += c.steps.slice(0, caseState.shown).map(st =>
    '<div class="case-step"><strong>' + esc(st.h) + ":</strong> " +
    esc(st.t) + "</div>").join("");
  if (caseState.shown < c.steps.length)
    html += '<p><button class="btn" id="caseNext" type="button">اكشف الخطوة التالية (' +
      (caseState.shown + 1) + " من " + c.steps.length + ")</button></p>";
  else
    html += '<p><button class="btn ghost" id="caseAgain" type="button">إعادة الحالة من البداية</button></p>';
  $("caseBox").innerHTML = html;
  $("caseBox").querySelectorAll("[data-code]").forEach(ch => {
    ch.onclick = () => showDetail(byCode[ch.dataset.code]);
  });
  const next = $("caseNext"), again = $("caseAgain");
  if (next) next.onclick = () => { caseState.shown++; renderCase(); };
  if (again) again.onclick = () => { caseState.shown = 0; renderCase(); };
}
renderCase();
// Live-data simulator gauges
for (const sc of SIM_SCENARIOS) {
  const o = document.createElement("option");
  o.value = sc.id; o.textContent = sc.title; $("simScenario").appendChild(o);
}
let simTimer = null, simTick = 0;
function renderSim() {
  const v = simulateLive($("simScenario").value, simTick);
  const gauge = (label, val, unit, pct, bad) =>
    '<div class="sim-gauge' + (bad ? " bad" : "") + '">' + label + "<b>" +
    val + " " + unit + '</b><div class="bar"><i style="width:' +
    Math.max(2, Math.min(100, pct)) + '%"></i></div></div>';
  $("simGauges").innerHTML =
    gauge("سرعة المحرك RPM", v.rpm, "rpm", v.rpm / 30, v.rpm < 600) +
    gauge("حرارة سائل التبريد", v.coolant, "°C", v.coolant / 1.3, v.coolant >= 105 || v.coolant < 75) +
    gauge("تدفق الهواء MAF", v.maf, "g/s", v.maf * 12, false) +
    gauge("تصحيح وقود قصير STFT", v.stft, "%", 50 + v.stft * 2, Math.abs(v.stft) > 10) +
    gauge("تصحيح وقود طويل LTFT", v.ltft, "%", 50 + v.ltft * 2, Math.abs(v.ltft) > 10);
  $("simNote").innerHTML = "<p>" + esc(simScenario(v.scenario).note) + "</p>" +
    (v.warn ? '<p class="warn"><strong>' + esc(v.warn) + "</strong></p>" : "");
}
$("simScenario").onchange = () => { simTick = 0; renderSim(); };
$("simStart").onclick = () => {
  if (simTimer) return;
  renderSim();
  simTimer = setInterval(() => { simTick++; renderSim(); }, 600);
};
$("simStop").onclick = () => { clearInterval(simTimer); simTimer = null; };
renderSim();


// Case quiz
let currentCaseQuiz = null;
$("caseQuizBtn").onclick = () => {
  currentCaseQuiz = makeCaseQuiz(caseState.id);
  if (!currentCaseQuiz) return;
  $("caseQuizBox").innerHTML = currentCaseQuiz.questions.map((q, i) =>
    "<div class='case-step'><p><strong>" + (i + 1) + ". " + esc(q.question) +
    "</strong></p>" + q.options.map(o =>
      '<label style="display:block"><input type="radio" name="cq' + i +
      '" value="' + esc(o) + '"> ' + esc(o) + "</label>").join("") +
    "</div>").join("") +
    '<p><button class="btn" id="caseQuizScore" type="button">صحّح الاختبار</button></p>' +
    '<div id="caseQuizResult"></div>';
  $("caseQuizScore").onclick = () => {
    const answers = currentCaseQuiz.questions.map((q, i) => {
      const picked = document.querySelector('input[name="cq' + i + '"]:checked');
      return picked ? picked.value : "";
    });
    const res = scoreCaseQuiz(currentCaseQuiz, answers);
    $("caseQuizResult").innerHTML = "<p><strong>نتيجتك: " + res.correct +
      " من " + res.total + " (" + res.percent + "٪) — " +
      (res.passed ? "ناجح 🎉" : "لم تصل لدرجة النجاح 70٪، أعد قراءة خطوات الحالة") +
      "</strong></p>" + currentCaseQuiz.questions.map((q, i) =>
        "<p>" + (i + 1) + ". الإجابة: " + esc(q.answer) + "<br>" +
        esc(q.explanation) + "</p>").join("");
  };
};
// Freeze-frame snapshot export
function currentSnapshot() {
  return freezeSnapshot($("simScenario").value, simTick);
}
$("simSnapJob").onclick = () => {
  const snap = currentSnapshot(), fields = snapshotToJob(snap);
  $("jobComplaint").value = fields.complaint;
  $("jobCodes").value = fields.codes;
  $("jobChecks").value = fields.checks;
  $("simSnapOut").innerHTML = "<p>نُقلت اللقطة إلى بطاقة عمل الورشة: " +
    esc(snap.text) + "</p><p>" + esc(snap.note) + "</p>";
  openTab("job");
};
$("simSnapReport").onclick = () => {
  const snap = currentSnapshot();
  store.set("obd-snapshot", snap);
  for (const c of snap.codes)
    if (byCode[c] && !report.includes(c)) report = [...report, c];
  store.set("obd-report", report); renderReport();
  $("simSnapOut").innerHTML = "<p>أُرفقت اللقطة بتقريرك التشخيصي وتظهر عند الطباعة: " +
    esc(snap.text) + "</p><p>" + esc(snap.note) + "</p>";
};
// Guess the fault game (local score only, optional timer)
let guessState = store.get("obd-guess", {score: 0, streak: 0, best: 0, rounds: 0});
let currentGuess = null, guessTimerId = null, guessSecondsLeft = 0;
let currentGuessDaily = false;
function stopGuessTimer() {
  if (guessTimerId) { clearInterval(guessTimerId); guessTimerId = null; }
  $("guessTimer").textContent = "";
}
function finishGuess(correct, timedOut) {
  if (!currentGuess) return;
  const round = currentGuess; currentGuess = null;
  const wasDaily = currentGuessDaily; currentGuessDaily = false;
  const timed = !wasDaily && $("guessTimed").checked;
  if (wasDaily) {
    store.set("obd-daily-guess",
      {date: round.date, correct: !!correct, answer: round.answer});
    const history = recordDailyGuess(
      store.get("obd-daily-history", []), round.date, correct);
    store.set("obd-daily-history", history);
    const streakInfo = dailyStreak(history, round.date);
    $("guessDailyNote").textContent = "لعبت جولة اليوم (" + round.date +
      "): " + (correct ? "إجابة صحيحة 🎯" : "الإجابة كانت " + round.answer) +
      ". سلسلة أيامك الصحيحة: " + streakInfo.streak +
      ". جولة جديدة غدا، ونفس جولة اليوم عند أصدقائك للمقارنة.";
    renderDailyShare(round.date, correct, streakInfo.streak);
  }
  stopGuessTimer();
  guessState = scoreGuess(guessState, correct,
    {points: round.points, timed, secondsLeft: guessSecondsLeft, timedOut});
  store.set("obd-guess", guessState);
  $("guessResult").innerHTML = "<p><strong>" +
    (timedOut ? "انتهى الوقت ⏱ الإجابة: " + esc(round.answer) :
      correct ? "صحيح 🎯 +" + guessState.gained + " نقطة" +
        (guessState.timeBonus ? " (منها مكافأة سرعة " +
          guessState.timeBonus + ")" : "") :
      "ليست هي؛ الإجابة: " + esc(round.answer)) +
    "</strong></p><p>" + esc(round.explanation) + "</p><p>" +
    esc(round.lesson) + "</p><p>مجموع نقاطك: " +
    guessState.score + " | السلسلة: " + guessState.streak + "</p>";
}
function startGuess(round, isDaily) {
  stopGuessTimer();
  currentGuess = round;
  currentGuessDaily = !!isDaily;
  const timed = !isDaily && $("guessTimed").checked;
  guessSecondsLeft = currentGuess.seconds;
  $("guessBox").innerHTML =
    "<p><strong>نقاطك: " + guessState.score + " | السلسلة الحالية: " +
    guessState.streak + " | أفضل سلسلة: " + guessState.best +
    " | الجولات: " + guessState.rounds + " | المستوى: " +
    esc(currentGuess.levelLabel) + " (" + currentGuess.points +
    " نقطة" + (timed ? "، مؤقت " + currentGuess.seconds + " ثانية" : "") +
    ")</strong></p>" +
    currentGuess.clues.map(cl => '<div class="case-step">' + esc(cl) + "</div>").join("") +
    (currentGuess.hint ? "<p>" + esc(currentGuess.hint) + "</p>" : "") +
    "<p><strong>ما مجموعة الأكواد الأرجح؟</strong></p><p>" +
    currentGuess.options.map(o =>
      '<button type="button" class="chip guess-opt" data-opt="' + esc(o) +
      '"><span class="code">' + esc(o) + "</span></button>").join("") +
    '</p><div id="guessResult"></div>';
  $("guessBox").querySelectorAll(".guess-opt").forEach(btn => {
    btn.onclick = () => finishGuess(
      btn.dataset.opt === (currentGuess || {}).answer, false);
  });
  if (timed) {
    $("guessTimer").textContent = "⏱ الوقت المتبقي: " + guessSecondsLeft + " ثانية";
    guessTimerId = setInterval(() => {
      guessSecondsLeft--;
      if (guessSecondsLeft <= 0) { finishGuess(false, true); return; }
      $("guessTimer").textContent =
        "⏱ الوقت المتبقي: " + guessSecondsLeft + " ثانية";
    }, 1000);
  }
}
function renderDailyShare(dateStr, correct, streak) {
  const text = dailyShareText(dateStr, correct, streak);
  $("guessShareRow").innerHTML =
    '<button type="button" class="btn ghost" id="guessShareBtn">' +
    "شارك نتيجة اليوم (دون كشف الإجابة)</button> " +
    '<span id="guessShareMsg" aria-live="polite"></span>';
  $("guessShareBtn").onclick = () => {
    if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
    if (navigator.clipboard)
      navigator.clipboard.writeText(text).then(() => {
        $("guessShareMsg").textContent = "نُسخ نص المشاركة ✓";
      }).catch(() => { $("guessShareMsg").textContent = text; });
    else $("guessShareMsg").textContent = text;
  };
}
$("guessBtn").onclick = () =>
  startGuess(makeGuessRound(Math.random, $("guessLevel").value), false);
$("guessDailyBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const status = dailyGuessStatus(store.get("obd-daily-guess", null), today);
  if (status.played) {
    const streakInfo = dailyStreak(store.get("obd-daily-history", []), today);
    $("guessDailyNote").textContent = "لعبت جولة اليوم (" + today +
      ") بالفعل: " + (status.correct ? "إجابة صحيحة 🎯" : "لم تكن صحيحة") +
      ". سلسلة أيامك الصحيحة: " + streakInfo.streak +
      ". محاولة واحدة محسوبة في اليوم؛ جرّب جولة عادية أو عد غدا.";
    renderDailyShare(today, status.correct, streakInfo.streak);
    return;
  }
  startGuess(dailyGuessRound(today), true);
};


// 2-player pass-and-play quiz (local only)
for (const [key, name] of Object.entries(SYSTEMS)) {
  const o = document.createElement("option"); o.value = key; o.textContent = name;
  $("duelSystem").appendChild(o);
}
let duelState = null, duelQuestion = null;
function renderDuelQuestion() {
  if (!duelState) return;
  if (duelState.finished) {
    const [a, b] = duelState.players;
    store.set("obd-duel", {players: duelState.players, winner: duelState.winner,
      tie: duelState.tie, system: duelState.system, series: duelState.series,
      format: duelState.format, seriesWinner: duelState.seriesWinner,
      date: new Date().toISOString().slice(0, 10)});
    if (tournamentPending) {
      const pending = tournamentPending; tournamentPending = null;
      if (duelState.tie) {
        $("tourBox").dataset.note = "تعادل في " + pending.label +
          " — أعد المباراة لحسم المتأهل.";
      } else {
        tournamentState = recordTournamentMatch(tournamentState,
          duelState.winner);
        store.set("obd-tournament", tournamentState);
        if (tournamentState.champion)
          store.set("obd-champions", recordChampion(
            store.get("obd-champions", []), tournamentState));
      }
      renderTournament();
    }
    $("duelBox").innerHTML = "<p><strong>انتهى التحدي 🏁 " +
      (duelState.tie ? "تعادل!" : "الفائز: " + esc(duelState.winner)) +
      "</strong></p><p>" + esc(a.name) + ": " + a.score + " نقطة (" +
      a.correct + " صحيحة) | " + esc(b.name) + ": " + b.score +
      " نقطة (" + b.correct + " صحيحة)</p>" +
      "<p>سلسلة المواجهات: " + esc(a.name) + " " + duelState.series.wins[0] +
      " — " + duelState.series.wins[1] + " " + esc(b.name) +
      (duelState.series.ties ? " (تعادل " + duelState.series.ties + ")" : "") +
      (duelState.system ? " | النظام: " + esc(SYSTEMS[duelState.system]) : "") +
      "</p>" +
      (duelState.format === "best3" ?
        "<p><strong>الأول إلى 3 انتصارات: " + duelState.series.wins[0] +
        " — " + duelState.series.wins[1] + "</strong>" +
        (duelState.seriesWinner ?
          " 🏆 بطل السلسلة: " + esc(duelState.seriesWinner) :
          " — المباراة التالية تحسم التقدم.") + "</p>" : "") +
      "<p>النتيجة محلية على هذا الجهاز فقط.</p>" +
      '<p><button type="button" class="btn" id="duelRematch">' +
      (duelState.seriesWinner ? "سلسلة جديدة 🔁" : "مباراة إعادة 🔁") +
      "</button></p>";
    $("duelRematch").onclick = () => {
      duelState = duelRematch(duelState); renderDuelQuestion();
    };
    return;
  }
  duelQuestion = duelQuestionFor(duelState);
  const current = duelState.players[duelState.turn];
  $("duelBox").innerHTML = "<p><strong>دور " + esc(current.name) +
    "</strong> — السؤال " + (duelState.answeredTotal + 1) + " من " +
    duelState.totalQuestions + " | " +
    duelState.players.map(pl => esc(pl.name) + ": " + pl.score).join(" | ") +
    (duelState.system ? " | النظام: " + esc(SYSTEMS[duelState.system]) : "") +
    "</p><h4>" + esc(duelQuestion.question) + "</h4>" +
    duelQuestion.options.map((o, i) =>
      '<button type="button" class="btn ghost duel-opt" data-i="' + i + '">' +
      esc(o) + "</button>").join("") + '<p id="duelFb"></p>';
  $("duelBox").querySelectorAll(".duel-opt").forEach(btn => {
    btn.onclick = () => {
      const right = duelQuestion.options[Number(btn.dataset.i)] ===
        duelQuestion.answer;
      duelState = duelAnswer(duelState, right);
      $("duelBox").querySelectorAll(".duel-opt").forEach(b2 => {
        b2.disabled = true;
        if (duelQuestion.options[Number(b2.dataset.i)] === duelQuestion.answer)
          b2.classList.add("right");
        else if (b2 === btn) b2.classList.add("wrong");
      });
      $("duelFb").innerHTML = (right ? "إجابة صحيحة +10. " :
        "ليست الصحيحة؛ الصحيحة مظللة بالأخضر. ") +
        '<button type="button" class="btn" id="duelNext">' +
        (duelState.finished ? "عرض النتيجة" :
          "مرّر الجهاز إلى " + esc(duelState.players[duelState.turn].name)) +
        "</button>";
      $("duelNext").onclick = renderDuelQuestion;
    };
  });
}
$("duelStart").onclick = () => {
  tournamentPending = null;
  duelState = makeDuel($("duelNameA").value, $("duelNameB").value,
    Number($("duelRounds").value), $("duelSystem").value, null,
    $("duelFormat").value);
  renderDuelQuestion();
};

// Weekly tournament bracket (4 or 8 players, local only, week-scoped)
let tournamentState = store.get("obd-tournament", null);
let tournamentPending = null;
function renderTournament() {
  const box = $("tourBox");
  const today = new Date().toISOString().slice(0, 10);
  if (!tournamentState) {
    box.innerHTML = "<p>لا بطولة جارية. أدخل أسماء اللاعبين وابدأ بطولة أسبوع " +
      tournamentWeekKey(today) + ".</p>"; return;
  }
  const t = tournamentState;
  const line = m => esc(m.a || "؟") + " × " + esc(m.b || "؟") +
    (m.winner ? " ← تأهل: <strong>" + esc(m.winner) + "</strong>" : "");
  let html = "<p>بطولة أسبوع " + esc(t.weekKey) + " (" +
    (t.size === 8 ? "8 لاعبين" : "4 لاعبين") + ")" +
    (t.weekKey !== tournamentWeekKey(today) ?
      " (أسبوع سابق — ابدأ بطولة جديدة لهذا الأسبوع)" : "") + "</p>";
  if (t.quarters && t.quarters.length)
    html += "<p>" + t.quarters.map((q, i) =>
      "ربع النهائي " + (i + 1) + ": " + line(q)).join("<br>") + "</p>";
  html += "<p>نصف النهائي 1: " + line(t.semis[0]) + "<br>نصف النهائي 2: " +
    line(t.semis[1]) + "</p>";
  if (t.final) html += "<p>النهائي: " + line(t.final) + "</p>";
  if (t.champion)
    html += "<p><strong>🏆 بطل بطولة الأسبوع: " + esc(t.champion) +
      "</strong> (محليا على هذا الجهاز)</p>";
  const m = tournamentMatch(t);
  if (box.dataset.note) { html += "<p>" + esc(box.dataset.note) + "</p>";
    box.dataset.note = ""; }
  if (m && t.weekKey === tournamentWeekKey(today))
    html += '<p><button type="button" class="btn" id="tourPlay">العب ' +
      esc(m.label) + ": " + esc(m.a) + " × " + esc(m.b) + "</button></p>";
  box.innerHTML = html;
  const play = $("tourPlay");
  if (play) play.onclick = () => {
    tournamentPending = m;
    duelState = makeDuel(m.a, m.b, Number($("duelRounds").value),
      $("duelSystem").value);
    renderDuelQuestion();
    $("duelBox").scrollIntoView({behavior: "smooth"});
  };
}
$("tourSize").onchange = () => {
  $("tourExtraNames").hidden = $("tourSize").value !== "8";
};
$("tourStart").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const size = Number($("tourSize").value) === 8 ? 8 : 4;
  const names = [1, 2, 3, 4, 5, 6, 7, 8].slice(0, size)
    .map(i => $("tourName" + i).value);
  tournamentState = makeTournament(names, today, $("duelSystem").value, size);
  tournamentPending = null;
  store.set("obd-tournament", tournamentState);
  renderTournament();
  renderChampions();
};
function seasonHtml(history) {
  const year = new Date().toISOString().slice(0, 4);
  const season = seasonStandings(history, year);
  if (!season.weeks) return "";
  const daily = dailyStreak(store.get("obd-daily-history", []),
    new Date().toISOString().slice(0, 10));
  return "<p><strong>ترتيب موسم " + esc(year) + " 🏆</strong> (" +
    season.weeks + " أسبوعا، 10 نقاط للقب ونقطة للمشاركة، " +
    "محليا على هذا الجهاز فقط، لا ترتيب عالمي)<br>" +
    season.ranked.map((r, i) => (i + 1) + ". " + esc(r.name) + " — " +
      r.points + " نقطة (" + r.titles + " لقبا، " + r.appearances +
      " مشاركة)").join("<br>") + "</p>" +
    (daily.correctDays ? "<p>أيامك الصحيحة في جولة اليوم هذا الموسم: " +
      daily.correctDays + " (سلسلة حالية " + daily.streak + ")</p>" : "");
}
function renderChampions() {
  const box = $("champBox"); if (!box) return;
  // Archive a finished bracket even if it ended before this feature.
  if (tournamentState && tournamentState.champion)
    store.set("obd-champions", recordChampion(
      store.get("obd-champions", []), tournamentState));
  const history = store.get("obd-champions", []);
  const stats = championStats(history);
  if (!stats.weeks) {
    box.innerHTML = "<p>سجل أبطال الأسابيع 🏅: لا بطل مسجل بعد — " +
      "أنهِ بطولة أسبوع وسيُحفظ بطلها هنا عبر الأسابيع (محليا فقط).</p>" +
      "<p>ترتيب الموسم 🏆: يظهر هنا بعد أول بطولة منتهية " +
      "(10 نقاط لكل لقب ونقطة لكل مشاركة، محليا فقط).</p>";
    return;
  }
  box.innerHTML = "<p><strong>سجل أبطال الأسابيع 🏅</strong> (" +
    stats.weeks + " أسبوعا مسجلا، محليا على هذا الجهاز فقط)</p><p>" +
    history.slice().reverse().map(h => "أسبوع " + esc(h.weekKey) +
      ": 🏆 " + esc(h.champion) + " (" + (h.size === 8 ? "8" : "4") +
      " لاعبين)").join("<br>") + "</p>" +
    (stats.mostTitles ? "<p>الأكثر تتويجا: <strong>" +
      esc(stats.mostTitles.name) + "</strong> (" + stats.mostTitles.count +
      " لقبا)</p>" : "") + seasonHtml(history);
}
renderTournament();
renderChampions();
$("seasonShareBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const text = seasonShareText(store.get("obd-champions", []),
    today.slice(0, 4),
    dailyStreak(store.get("obd-daily-history", []), today));
  if (!text) {
    $("seasonMsg").textContent =
      "لا ترتيب موسم بعد — أنهِ بطولة أسبوع أولا ثم شارك الترتيب.";
    return;
  }
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("seasonMsg").textContent = "نُسخ نص ترتيب الموسم ✓ الصقه لأصدقائك.";
    }).catch(() => { $("seasonMsg").textContent = text; });
  else $("seasonMsg").textContent = text;
};

$("seasonPosterBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const poster = posterSeasonData(DATA.length,
    store.get("obd-champions", []), today.slice(0, 4),
    dailyStreak(store.get("obd-daily-history", []), today));
  if (!poster) {
    $("seasonMsg").textContent =
      "لا ترتيب موسم بعد — أنهِ بطولة أسبوع أولا ثم اطبع الملصق.";
    return;
  }
  printPoster(poster);
};

$("championPosterBtn").onclick = () => {
  const today = new Date().toISOString().slice(0, 10);
  const poster = posterChampionData(DATA.length,
    store.get("obd-champions", []), today.slice(0, 4));
  if (!poster) {
    $("seasonMsg").textContent =
      "لا بطل موسم بعد — أنهِ بطولة أسبوع أولا ثم اطبع ملصق البطل.";
    return;
  }
  printPoster(poster);
};

// Printable poster / share card (decorative pattern, explicitly not QR)
$("posterBtn").onclick = () => {
  const poster = posterData(DATA.length);
  $("printReport").innerHTML = '<div class="poster"><h1>🔧 ' +
    esc(poster.title) + "</h1><p class='big'><strong>" +
    esc(poster.tagline) + "</strong></p><p class='big'>" + poster.count +
    " كودا قياسيا مشروحا</p><ul style='text-align:right;display:inline-block'>" +
    poster.features.map(f => "<li>" + esc(f) + "</li>").join("") +
    '</ul><div class="poster-pattern" aria-hidden="true">' +
    poster.pattern.map(on => '<i class="' + (on ? "on" : "") + '"></i>').join("") +
    "</div><p>" + esc(poster.note) + "</p><p class='url'>" + esc(poster.url) +
    "</p><p>مشروع مفتوح المصدر برخصة MIT — المعلومات تعليمية ولا تغني عن دليل الصانع.</p></div>";
  window.print();
};
function printPoster(poster) {
  $("printReport").innerHTML = '<div class="poster"><h1>🔧 ' +
    esc(poster.title) + "</h1><p class='big'><strong>" +
    esc(poster.tagline) + "</strong></p><p class='big'>" + poster.count +
    " كودا قياسيا مشروحا</p><ul style='text-align:right;display:inline-block'>" +
    poster.features.map(f => "<li>" + esc(f) + "</li>").join("") +
    '</ul><div class="poster-pattern" aria-hidden="true">' +
    poster.pattern.map(on => '<i class="' + (on ? "on" : "") + '"></i>').join("") +
    "</div><p>" + esc(poster.note) + "</p><p class='url'>" + esc(poster.url) +
    "</p><p>مشروع مفتوح المصدر برخصة MIT — المعلومات تعليمية ولا تغني عن دليل الصانع.</p></div>";
  window.print();
}
$("posterDailyBtn").onclick = () =>
  printPoster(posterDailyData(DATA.length,
    new Date().toISOString().slice(0, 10)));
function sharePosterText(text) {
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("posterMsg").textContent = "نُسخ نص المشاركة ✓ الصقه لأصدقائك.";
    }).catch(() => { $("posterMsg").textContent = text; });
  else $("posterMsg").textContent = text;
}
$("posterDailyCopyBtn").onclick = () =>
  sharePosterText(posterDailyShareText(DATA.length,
    new Date().toISOString().slice(0, 10)));
$("posterWeekBtn").onclick = () =>
  printPoster(posterWeekData(DATA.length,
    new Date().toISOString().slice(0, 10)));
$("posterWeekCopyBtn").onclick = () =>
  sharePosterText(posterWeekShareText(DATA.length,
    new Date().toISOString().slice(0, 10)));
$("posterMonthBtn").onclick = () =>
  printPoster(posterMonthData(DATA.length,
    new Date().toISOString().slice(0, 10)));
$("posterMonthCopyBtn").onclick = () =>
  sharePosterText(posterMonthShareText(DATA.length,
    new Date().toISOString().slice(0, 10)));
$("posterYearBtn").onclick = () =>
  printPoster(posterYearData(DATA.length,
    new Date().toISOString().slice(0, 10)));
$("posterYearCopyBtn").onclick = () =>
  sharePosterText(posterYearShareText(DATA.length,
    new Date().toISOString().slice(0, 10)));
$("posterCopyBtn").onclick = () => {
  const text = posterShareText(DATA.length);
  if (navigator.share) { navigator.share({text}).catch(() => {}); return; }
  if (navigator.clipboard)
    navigator.clipboard.writeText(text).then(() => {
      $("posterMsg").textContent = "نُسخ نص المشاركة ✓ الصقه لأصدقائك.";
    }).catch(() => { $("posterMsg").textContent = text; });
  else $("posterMsg").textContent = text;
};

// Shareable hash link: #P0300 opens that code
if (/^#[PBCU][0-9A-F]{4}$/.test(location.hash) && byCode[location.hash.slice(1)])
  showDetail(byCode[location.hash.slice(1)], false);
// Offline/PWA cache when served over HTTPS (e.g. GitHub Pages).
if ("serviceWorker" in navigator && location.protocol === "https:") {
  navigator.serviceWorker.register("sw.js").catch(() => {});
}
}
</script>
</body>
</html>
"""

ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
<rect width="512" height="512" rx="96" fill="#0b6e4f"/>
<text x="256" y="300" font-family="monospace" font-size="150" font-weight="bold"
 fill="#ffffff" text-anchor="middle">OBD</text>
<text x="256" y="400" font-family="sans-serif" font-size="72" fill="#ffffff"
 text-anchor="middle">عربي</text>
</svg>
"""

SERVICE_WORKER = """// OBD Arabic offline cache: the page embeds the full dataset and tools,
// so caching these few files makes everything work without internet.
const CACHE = "__CACHE__";
const ASSETS = ["./", "index.html", "manifest.webmanifest", "icon.svg"];
self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE).then(cache => cache.addAll(ASSETS)));
  self.skipWaiting();
});
self.addEventListener("activate", event => {
  event.waitUntil(
    caches.keys().then(keys =>
      Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
  );
  self.clients.claim();
});
self.addEventListener("fetch", event => {
  event.respondWith(
    caches.match(event.request).then(hit => hit || fetch(event.request))
  );
});
"""


def main() -> None:
    records = json.loads(DATA.read_text(encoding="utf-8"))
    checklists = {
        item["code"]: item
        for item in json.loads(CHECKLISTS.read_text(encoding="utf-8"))
    }
    html = (
        TEMPLATE.replace("__COUNT__", str(len(records)))
        .replace("__DATA__", json.dumps(records, ensure_ascii=False, separators=(",", ":")))
        .replace("__CHECKLISTS__", json.dumps(checklists, ensure_ascii=False, separators=(",", ":")))
        .replace("__SYSTEMS__", json.dumps(SYSTEMS_AR, ensure_ascii=False))
        .replace("__SEVERITY__", json.dumps(SEVERITY_AR, ensure_ascii=False))
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    manifest = {
        "name": "OBD Arabic — بحث أكواد أعطال OBD-II بالعربية",
        "short_name": "OBD Arabic",
        "lang": "ar",
        "dir": "rtl",
        "start_url": ".",
        "scope": ".",
        "display": "standalone",
        "background_color": "#f6f7f9",
        "theme_color": "#0b6e4f",
        "description": f"{len(records)} كود عطل OBD-II مشروحا بالعربية مع أدوات تشخيص، يعمل دون إنترنت.",
        "icons": [{"src": "icon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any"}],
    }
    (OUT.parent / "manifest.webmanifest").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (OUT.parent / "icon.svg").write_text(ICON_SVG, encoding="utf-8")
    (OUT.parent / "sw.js").write_text(
        SERVICE_WORKER.replace("__CACHE__", f"obd-arabic-{len(records)}-v6.0.0"), encoding="utf-8"
    )
    print(f"wrote {OUT} with {len(records)} codes ({len(html)} bytes) + PWA manifest/sw/icon")


if __name__ == "__main__":
    main()
