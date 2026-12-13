"""Dataset integrity: every record must stay complete and consistent."""

import re

from obd_arabic import load_codes
from obd_arabic.core import SEVERITY_AR, SYSTEMS_AR

CODE_RE = re.compile(r"^[PBCU][0-9][0-9A-F]{3}$")
ARABIC_RE = re.compile(r"[\u0600-\u06FF]")


def test_dataset_size_and_unique_codes():
    records = load_codes()
    assert len(records) >= 1460
    codes = [record["code"] for record in records]
    assert len(set(codes)) == len(codes)
    assert codes == sorted(codes)


def test_every_record_is_complete_and_well_formed():
    for record in load_codes():
        assert CODE_RE.match(record["code"]), record
        assert record["system"] in SYSTEMS_AR, record
        assert record["severity"] in SEVERITY_AR, record
        assert record["title_en"].strip(), record
        assert ARABIC_RE.search(record["title_ar"]), record
        for field in ("common_causes", "suggested_first_checks"):
            items = record[field]
            assert isinstance(items, list) and len(items) >= 2, record
            assert all(isinstance(item, str) and item.strip() for item in items), record
            assert len(set(items)) == len(items), record


def test_all_systems_and_severities_are_represented():
    records = load_codes()
    assert {record["system"] for record in records} == set(SYSTEMS_AR)
    assert {record["severity"] for record in records} == set(SEVERITY_AR)


def test_no_placeholder_text():
    for record in load_codes():
        blob = str(record).lower()
        for marker in ("todo", "placeholder", "lorem", "xxx"):
            assert marker not in blob, record
