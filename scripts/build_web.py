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
@media (prefers-color-scheme:dark){:root{--bg:#10161c;--card:#18222c;--text:#e8eef4;--muted:#9fb0bf;--accent:#2ea87f;--accent-text:#08130e;--chip:#1d2f28;--border:#2b3a47;--low:#7cc47f;--medium:#ffb74d;--high:#ef9a9a;--critical:#ce93d8}}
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
@media print{
  body>*{display:none!important}
  #printReport{display:block!important;color:#000;background:#fff;padding:1rem}
  #printReport h1{font-size:1.3rem}
  #printReport .rep-code{border:1px solid #999;border-radius:.5rem;padding:.7rem 1rem;margin:.7rem 0;page-break-inside:avoid}
}
</style>
</head>
<body>
<header><div class="wrap">
<h1>OBD Arabic — أكواد أعطال OBD-II بالعربية</h1>
<p class="sub">__COUNT__ كودا قياسيا: المعنى والأسباب والفحوصات الأولية، ومعالج أعراض، وفك ردود ELM327، ومذاكرة للطلاب — كله يعمل دون إنترنت.</p>
<nav class="tabs" aria-label="أقسام الموقع">
<button type="button" data-tab="search" class="active">بحث الأكواد</button>
<button type="button" data-tab="symptoms">معالج الأعراض</button>
<button type="button" data-tab="multi">تحليل عدة أكواد</button>
<button type="button" data-tab="elm">فك ELM327</button>
<button type="button" data-tab="quiz">مذاكرة واختبار</button>
<button type="button" data-tab="dash">لوحة الأكواد</button>
<button type="button" data-tab="report">تقريري</button>
</nav>
</div></header>
<main class="wrap">
<section id="detail" class="panel" aria-live="polite"></section>

<section id="tab-search" class="tab open">
<div class="controls">
<input id="q" type="search" placeholder="ابحث بكود مثل P0300 أو كلمة مثل ثرموستات أو misfire" aria-label="بحث">
<select id="system" aria-label="النظام"><option value="">كل الأنظمة</option></select>
<select id="severity" aria-label="الخطورة"><option value="">كل مستويات الخطورة</option></select>
</div>
<div id="favRow"></div>
<div id="histRow"></div>
<p id="count"></p>
<div id="results" class="grid"></div>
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
</div>
</section>

<section id="tab-quiz" class="tab">
<div class="panel">
<h2>مذاكرة واختبار للطلاب</h2>
<p>أسئلة من قاعدة الأكواد نفسها: معنى الكود، أو فحصه الأول، أو سببه الشائع. نتيجتك تحفظ على جهازك فقط.</p>
<p id="quizScore"></p>
<div id="quizBox"></div>
<p><button class="btn" id="quizStart" type="button">سؤال جديد</button></p>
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
    '<p><button class="btn" id="favBtn" type="button">' + (favs.includes(r.code) ? "إزالة من المفضلة" : "أضف للمفضلة") + "</button>" +
    '<button class="btn" id="repBtn" type="button">' + (report.includes(r.code) ? "في التقرير" : "أضف للتقرير") + "</button>" +
    '<button class="btn ghost" id="shareBtn" type="button">نسخ رابط الكود</button>' +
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
  $("shareBtn").onclick = ev => {
    const url = location.origin + location.pathname + "#" + r.code;
    if (navigator.clipboard) navigator.clipboard.writeText(url);
    ev.target.textContent = "تم نسخ الرابط";
  };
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
function render() {
  const needle = norm(q.value), sys = systemSel.value, sev = severitySel.value;
  const hits = DATA.filter(r => (!needle || r._h.includes(needle)) &&
    (!sys || r.system === sys) && (!sev || r.severity === sev));
  const shown = hits.slice(0, 120);
  $("count").textContent = "النتائج: " + hits.length + " من " + DATA.length + " كودا" +
    (hits.length > shown.length ? " (يعرض أول " + shown.length + "؛ ضيّق البحث لرؤية الباقي)" : "");
  $("empty").hidden = hits.length > 0;
  $("results").innerHTML = shown.map(cardHtml).join("");
}
[q, systemSel, severitySel].forEach(el => el.addEventListener("input", render));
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
        SERVICE_WORKER.replace("__CACHE__", f"obd-arabic-{len(records)}-v0.8.0"), encoding="utf-8"
    )
    print(f"wrote {OUT} with {len(records)} codes ({len(html)} bytes) + PWA manifest/sw/icon")


if __name__ == "__main__":
    main()
