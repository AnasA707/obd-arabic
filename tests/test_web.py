"""The generated web lookup must embed the full dataset and stay self-contained."""

import json
import re
from pathlib import Path

from obd_arabic import load_codes

ROOT = Path(__file__).resolve().parent.parent
HTML = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")


def test_web_page_is_arabic_rtl_and_self_contained():
    assert 'lang="ar"' in HTML
    assert 'dir="rtl"' in HTML
    # No external dependencies: no CDN scripts, stylesheets, or fonts.
    # Local PWA companions (manifest/icon in the same folder) are allowed.
    assert not re.search(r'<script[^>]+src=', HTML)
    assert not re.search(r'<link[^>]+href="https?://', HTML)
    assert 'href="manifest.webmanifest"' in HTML
    assert "لا تغني عن دليل" in HTML  # disclaimer


def test_web_page_embeds_every_code():
    match = re.search(r"const DATA = (\[.*?\]);", HTML, re.S)
    assert match, "embedded dataset not found; run scripts/build_web.py"
    embedded = json.loads(match.group(1))
    assert {record["code"] for record in embedded} == {
        record["code"] for record in load_codes()
    }


def test_pwa_companions_exist_and_cache_the_page():
    manifest = json.loads((ROOT / "docs" / "manifest.webmanifest").read_text(encoding="utf-8"))
    assert manifest["lang"] == "ar" and manifest["dir"] == "rtl"
    assert manifest["display"] == "standalone"
    sw = (ROOT / "docs" / "sw.js").read_text(encoding="utf-8")
    assert "index.html" in sw and "caches.open" in sw
    assert (ROOT / "docs" / "icon.svg").exists()
    # Registration is HTTPS-only so opening the file directly still works.
    assert 'location.protocol === "https:"' in HTML


def test_creative_web_features() -> None:
    html = HTML
    for marker in [
        "معالج الأعراض", "إرشاد لا تشخيص",  # symptom wizard
        "تحليل عدة أكواد", "multiHints",  # multi-code analyser
        "فك ردود ELM327", "decodeElm",  # client-side ELM327 decoder
        "مذاكرة واختبار", "makeQuiz",  # student quiz
        "لوحة الأكواد", "dashboardCounts",  # dashboard
        "تقريري التشخيصي", "@media print", "window.print",  # printable report
        "obd-favs", "obd-history", "obd-report",  # localStorage state
        "location.hash",  # shareable code links
        "CHECKLISTS", "قائمة فحص الإطار المجمد",  # embedded checklists
    ]:
        assert marker in html, marker
    # Still self-contained: no external scripts/styles.
    assert "<script src" not in html
    assert 'rel="stylesheet"' not in html
