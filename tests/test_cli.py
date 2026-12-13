import json

from obd_arabic.cli import main


def test_cli_lookup_prints_arabic_explanation(capsys):
    assert main(["lookup", "P0300"]) == 0
    out = capsys.readouterr().out
    assert "P0300" in out
    assert "اختلال احتراق" in out
    assert "لا تغني عن دليل" in out  # disclaimer is always shown


def test_cli_bare_code_shorthand(capsys):
    assert main(["p0420"]) == 0
    assert "P0420" in capsys.readouterr().out


def test_cli_lookup_json_output(capsys):
    assert main(["lookup", "P0171", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload[0]["code"] == "P0171"
    assert payload[0]["system"] == "fuel_system"


def test_cli_invalid_code_is_rejected(capsys):
    assert main(["lookup", "XYZ"]) == 2
    assert "كود غير صالح" in capsys.readouterr().err


def test_cli_unknown_but_valid_code(capsys):
    assert main(["lookup", "P9999"]) == 1
    assert "غير موجود" in capsys.readouterr().err


def test_cli_search_json_output(capsys):
    assert main(["search", "misfire", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert len(payload) >= 5


def test_cli_list_filtered_by_system(capsys):
    assert main(["list", "--system", "cooling", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload
    assert all(record["system"] == "cooling" for record in payload)


def test_cli_list_unknown_system(capsys):
    assert main(["list", "--system", "nope"]) == 1
    assert "نظام غير معروف" in capsys.readouterr().err


def test_cli_stats_text_and_json(capsys):
    assert main(["stats"]) == 0
    out = capsys.readouterr().out
    assert "إجمالي الأكواد" in out
    assert main(["stats", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload["total"] >= 200
    assert sum(payload["by_system"].values()) == payload["total"]
    assert sum(payload["by_severity"].values()) == payload["total"]


def test_cli_list_filtered_by_severity(capsys):
    assert main(["list", "--severity", "critical", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload
    assert all(record["severity"] == "critical" for record in payload)


def test_cli_list_system_and_severity_combined(capsys):
    assert main(["list", "--system", "cooling", "--severity", "high", "--json"]) == 0
    payload = json.loads(capsys.readouterr().out)
    assert payload
    assert all(
        record["system"] == "cooling" and record["severity"] == "high"
        for record in payload
    )
