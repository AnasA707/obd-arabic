from obd_arabic import filter_by_system, load_codes, lookup_code, search_codes
from obd_arabic.core import is_valid_code, normalise_code

REQUIRED_FIELDS = {
    "code",
    "title_en",
    "title_ar",
    "system",
    "severity",
    "common_causes",
    "suggested_first_checks",
}


def test_dataset_has_at_least_sixty_unique_well_formed_codes():
    records = load_codes()
    assert len(records) >= 60
    assert len({record["code"] for record in records}) == len(records)
    for record in records:
        assert REQUIRED_FIELDS <= record.keys()
        assert is_valid_code(record["code"])
        assert record["severity"] in {"low", "medium", "high", "critical"}
        assert record["common_causes"]
        assert record["suggested_first_checks"]


def test_lookup_exact_code_case_insensitive():
    record = lookup_code("p0300")
    assert record is not None
    assert record["code"] == "P0300"
    assert "اختلال احتراق" in record["title_ar"]


def test_lookup_unknown_code_returns_none():
    assert lookup_code("P9999") is None


def test_normalise_and_validate_code():
    assert normalise_code(" p-0300 ") == "P0300"
    assert is_valid_code("U0100")
    assert not is_valid_code("X0300")
    assert not is_valid_code("P300")
    assert not is_valid_code("hello")


def test_search_by_arabic_keyword():
    results = search_codes("ثرموستات")
    assert results
    assert all("ثرموستات" in str(record) for record in results)


def test_search_by_english_keyword():
    results = search_codes("misfire")
    codes = {record["code"] for record in results}
    assert {"P0300", "P0301", "P0302", "P0303", "P0304"} <= codes


def test_search_empty_query_returns_nothing():
    assert search_codes("   ") == []


def test_filter_by_system_key_and_arabic_name():
    by_key = filter_by_system("ignition")
    by_name = filter_by_system("الإشعال")
    assert by_key
    assert by_key == by_name
    assert all(record["system"] == "ignition" for record in by_key)


def test_filter_by_unknown_system_returns_empty():
    assert filter_by_system("warp-drive") == []


def test_related_codes_same_family_first():
    from obd_arabic import related_codes

    record = lookup_code("P0300")
    related = related_codes(record, limit=5)
    assert len(related) == 5
    assert all(other["code"] != "P0300" for other in related)
    assert related[0]["code"].startswith("P03")
    assert related_codes(record, limit=0) == []
