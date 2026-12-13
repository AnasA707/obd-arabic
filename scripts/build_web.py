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
<meta name="description" content="ابحث عن أكواد أعطال OBD-II القياسية وافهم معناها بالعربية: النظام، الخطورة، الأسباب الشائعة والفحوصات الأولية.">
<style>
:root{--bg:#f6f7f9;--card:#fff;--text:#17202a;--muted:#5b6b7a;--border:#dde3e9;--accent:#0b6e4f;--accent-text:#fff;
--low:#2e7d32;--medium:#b26a00;--high:#c62828;--critical:#7b1fa2;--chip:#eef2f5}
@media (prefers-color-scheme:dark){:root{--bg:#10151b;--card:#1a222c;--text:#e8eef4;--muted:#9fb0c0;--border:#2b3744;--accent:#2fae82;--chip:#232f3c}}
*{box-sizing:border-box}
body{margin:0;font-family:system-ui,-apple-system,"Segoe UI",Tahoma,Arial,sans-serif;background:var(--bg);color:var(--text);line-height:1.7}
header{position:sticky;top:0;background:var(--card);border-bottom:1px solid var(--border);padding:.8rem 1rem;z-index:5}
.wrap{max-width:1000px;margin:0 auto;padding:0 1rem}
h1{font-size:1.35rem;margin:0}
.sub{color:var(--muted);margin:.15rem 0 .7rem;font-size:.95rem}
.controls{display:grid;grid-template-columns:1fr;gap:.5rem}
@media(min-width:640px){.controls{grid-template-columns:2fr 1fr 1fr}}
input,select{width:100%;padding:.65rem .8rem;border:1px solid var(--border);border-radius:.6rem;background:var(--bg);color:var(--text);font-size:1rem}
input:focus,select:focus{outline:2px solid var(--accent);outline-offset:1px}
#count{color:var(--muted);font-size:.9rem;margin:.7rem 0}
.grid{display:grid;grid-template-columns:1fr;gap:.7rem;padding-bottom:1rem}
@media(min-width:640px){.grid{grid-template-columns:1fr 1fr}}
.card{background:var(--card);border:1px solid var(--border);border-radius:.8rem;padding:.9rem 1rem;cursor:pointer;text-align:right;width:100%;color:var(--text);font:inherit}
.card:hover{border-color:var(--accent)}
.code{font-family:ui-monospace,Consolas,monospace;font-weight:700;font-size:1.15rem;direction:ltr;display:inline-block}
.title{font-weight:600;margin:.2rem 0}
.en{color:var(--muted);font-size:.88rem;direction:ltr;text-align:right}
.badges{margin-top:.5rem;display:flex;gap:.4rem;flex-wrap:wrap}
.badge{background:var(--chip);border-radius:999px;padding:.05rem .6rem;font-size:.82rem}
.sev-low{color:var(--low)}.sev-medium{color:var(--medium)}.sev-high{color:var(--high)}.sev-critical{color:var(--critical);font-weight:700}
#detail{background:var(--card);border:2px solid var(--accent);border-radius:.9rem;padding:1rem 1.1rem;margin:.8rem 0;display:none}
#detail.open{display:block}
#detail h2{margin:.1rem 0;font-size:1.2rem}
#detail ul{margin:.3rem 0 .8rem;padding-inline-start:1.2rem}
.btn{background:var(--accent);color:var(--accent-text);border:0;border-radius:.6rem;padding:.45rem 1rem;font:inherit;cursor:pointer}
.btn.ghost{background:var(--chip);color:var(--text)}
footer{color:var(--muted);font-size:.9rem;padding:1rem 0 2rem}
.empty{text-align:center;color:var(--muted);padding:2rem 0}
</style>
</head>
<body>
<header><div class="wrap">
<h1>OBD Arabic — بحث أكواد أعطال OBD-II بالعربية</h1>
<p class="sub">__COUNT__ كودا قياسيا شائعا: المعنى بالعربية، النظام، الخطورة، الأسباب الشائعة والفحوصات الأولية قبل استبدال أي قطعة.</p>
<div class="controls">
<input id="q" type="search" placeholder="ابحث بكود مثل P0300 أو كلمة مثل ثرموستات أو misfire" aria-label="بحث">
<select id="system" aria-label="النظام"><option value="">كل الأنظمة</option></select>
<select id="severity" aria-label="الخطورة"><option value="">كل مستويات الخطورة</option></select>
</div>
</div></header>
<main class="wrap">
<section id="detail" aria-live="polite"></section>
<p id="count"></p>
<div id="results" class="grid"></div>
<p id="empty" class="empty" hidden>لا نتائج مطابقة. جرّب كلمة أخرى، أو تأكد من صيغة الكود (حرف P/B/C/U ثم أربعة أرقام). قد يكون الكود خاصا بالصانع.</p>
<footer>
<p><strong>تنبيه:</strong> هذه المعلومات تعليمية عامة عن الأكواد القياسية، ولا تغني عن دليل الصيانة الرسمي للصانع وإجراءات السلامة المعتمدة. الكود يحدد الدائرة أو النظام المشتبه به، ولا يعني تلقائيا أن القطعة المذكورة تالفة.</p>
<p>مشروع مفتوح المصدر برخصة MIT — <a href="https://github.com/AnasA707/obd-arabic">github.com/AnasA707/obd-arabic</a></p>
</footer>
</main>
<script>
"use strict";
const DATA = __DATA__;
const SYSTEMS = __SYSTEMS__;
const SEVERITY = __SEVERITY__;
const q = document.getElementById("q");
const systemSel = document.getElementById("system");
const severitySel = document.getElementById("severity");
const resultsEl = document.getElementById("results");
const countEl = document.getElementById("count");
const emptyEl = document.getElementById("empty");
const detailEl = document.getElementById("detail");

for (const [key, name] of Object.entries(SYSTEMS)) {
  const o = document.createElement("option"); o.value = key; o.textContent = name; systemSel.appendChild(o);
}
for (const [key, name] of Object.entries(SEVERITY)) {
  const o = document.createElement("option"); o.value = key; o.textContent = "خطورة " + name; severitySel.appendChild(o);
}

function norm(s) {
  return String(s).toLowerCase().replace(/[\u064b-\u0652]/g, "")
    .replace(/[إأآ]/g, "ا").replace(/ة/g, "ه").replace(/ى/g, "ي").trim();
}
function haystack(r) {
  return norm([r.code, r.title_en, r.title_ar, r.system, SYSTEMS[r.system] || "",
    r.common_causes.join(" "), r.suggested_first_checks.join(" ")].join(" "));
}
DATA.forEach(r => { r._h = haystack(r); });

function esc(s) {
  return String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}
function badge(r) {
  return '<span class="badge">' + esc(SYSTEMS[r.system] || r.system) + '</span>' +
    '<span class="badge sev-' + esc(r.severity) + '">خطورة ' + esc(SEVERITY[r.severity] || r.severity) + "</span>";
}
function showDetail(r) {
  detailEl.innerHTML =
    '<p><span class="code">' + esc(r.code) + "</span></p>" +
    "<h2>" + esc(r.title_ar) + "</h2>" +
    '<p class="en">' + esc(r.title_en) + "</p>" +
    '<div class="badges">' + badge(r) + "</div>" +
    "<h3>أسباب شائعة</h3><ul>" + r.common_causes.map(c => "<li>" + esc(c) + "</li>").join("") + "</ul>" +
    "<h3>فحوصات أولية مقترحة</h3><ul>" + r.suggested_first_checks.map(c => "<li>" + esc(c) + "</li>").join("") + "</ul>" +
    '<p><button class="btn" id="copyBtn" type="button">نسخ الكود</button> ' +
    '<button class="btn ghost" id="closeBtn" type="button">إغلاق</button></p>';
  detailEl.classList.add("open");
  document.getElementById("closeBtn").addEventListener("click", () => detailEl.classList.remove("open"));
  document.getElementById("copyBtn").addEventListener("click", ev => {
    if (navigator.clipboard) navigator.clipboard.writeText(r.code);
    ev.target.textContent = "تم النسخ";
  });
  detailEl.scrollIntoView({behavior: "smooth", block: "start"});
}
function render() {
  const needle = norm(q.value);
  const sys = systemSel.value, sev = severitySel.value;
  const hits = DATA.filter(r =>
    (!needle || r._h.includes(needle)) &&
    (!sys || r.system === sys) &&
    (!sev || r.severity === sev));
  countEl.textContent = "النتائج: " + hits.length + " من " + DATA.length + " كودا";
  emptyEl.hidden = hits.length > 0;
  resultsEl.innerHTML = hits.map((r, i) =>
    '<button type="button" class="card" data-i="' + DATA.indexOf(r) + '">' +
    '<span class="code">' + esc(r.code) + "</span>" +
    '<div class="title">' + esc(r.title_ar) + "</div>" +
    '<div class="en">' + esc(r.title_en) + "</div>" +
    '<div class="badges">' + badge(r) + "</div></button>").join("");
  resultsEl.querySelectorAll(".card").forEach(card =>
    card.addEventListener("click", () => showDetail(DATA[Number(card.dataset.i)])));
}
[q, systemSel, severitySel].forEach(el => el.addEventListener("input", render));
render();
</script>
</body>
</html>
"""


def main() -> None:
    records = json.loads(DATA.read_text(encoding="utf-8"))
    html = (
        TEMPLATE.replace("__COUNT__", str(len(records)))
        .replace("__DATA__", json.dumps(records, ensure_ascii=False, separators=(",", ":")))
        .replace("__SYSTEMS__", json.dumps(SYSTEMS_AR, ensure_ascii=False))
        .replace("__SEVERITY__", json.dumps(SEVERITY_AR, ensure_ascii=False))
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    print(f"wrote {OUT} with {len(records)} codes ({len(html)} bytes)")


if __name__ == "__main__":
    main()
