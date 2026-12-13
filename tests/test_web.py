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
    assert not re.search(r'<script[^>]+src=', HTML)
    assert not re.search(r'<link[^>]+href=', HTML)
    assert "لا تغني عن دليل" in HTML  # disclaimer


def test_web_page_embeds_every_code():
    match = re.search(r"const DATA = (\[.*?\]);", HTML, re.S)
    assert match, "embedded dataset not found; run scripts/build_web.py"
    embedded = json.loads(match.group(1))
    assert {record["code"] for record in embedded} == {
        record["code"] for record in load_codes()
    }
