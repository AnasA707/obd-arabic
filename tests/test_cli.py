import csv
import io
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


def test_cli_export_csv_to_stdout(capsys):
    assert main(["export", "--system", "cooling"]) == 0
    rows = list(csv.DictReader(io.StringIO(capsys.readouterr().out)))
    assert rows
    assert all(row["system"] == "cooling" for row in rows)
    assert rows[0]["code"]


def test_cli_export_json_to_file(tmp_path, capsys):
    target = tmp_path / "codes.json"
    assert main(["export", "--format", "json", "--severity", "critical", "--output", str(target)]) == 0
    payload = json.loads(target.read_text(encoding="utf-8"))
    assert payload
    assert all(record["severity"] == "critical" for record in payload)
    assert "تم تصدير" in capsys.readouterr().out


def test_cli_export_unknown_system(capsys):
    assert main(["export", "--system", "nope"]) == 1
    assert "نظام غير معروف" in capsys.readouterr().err


def test_cli_lookup_shows_related_codes(capsys):
    assert main(["lookup", "P0300"]) == 0
    out = capsys.readouterr().out
    assert "أكواد ذات صلة" in out
    assert "P0301" in out


def test_cli_lookup_no_related_flag(capsys):
    assert main(["lookup", "P0300", "--no-related"]) == 0
    assert "أكواد ذات صلة" not in capsys.readouterr().out


def test_cli_quiz_with_seed_and_answers(capsys):
    from obd_arabic.core import make_quiz

    questions = make_quiz(count=3, seed=7)
    answers = ",".join(str(q["answer_index"] + 1) for q in questions)
    assert main(["quiz", "--count", "3", "--seed", "7", "--answers", answers]) == 0
    out = capsys.readouterr().out
    assert "النتيجة: 3 من 3" in out
    for question in questions:
        assert question["code"] in out


def test_quiz_is_deterministic_and_well_formed():
    from obd_arabic.core import make_quiz

    first = make_quiz(count=5, seed=42)
    second = make_quiz(count=5, seed=42)
    assert first == second
    for question in first:
        assert len(question["options"]) == 4
        assert len(set(question["options"])) == 4
        assert 0 <= question["answer_index"] < 4


def test_quiz_system_filter(capsys):
    assert main(["quiz", "--count", "2", "--seed", "1", "--system", "body", "--answers", "1,1"]) == 0
    assert "النتيجة:" in capsys.readouterr().out


def test_cli_multi_code_cooccurrence_hints(capsys):
    assert main(["P0300", "P0171"]) == 0
    out = capsys.readouterr().out
    assert "تلميحات سبب مشترك" in out
    assert "تسرب هواء" in out
    assert main(["lookup", "U0100", "P0562"]) == 0
    assert "الأرضي المشترك" in capsys.readouterr().out


def test_quiz_modes_and_explanations():
    from obd_arabic.core import make_quiz

    for mode in ("meaning", "check", "cause"):
        questions = make_quiz(count=3, seed=3, mode=mode)
        assert all(q["kind"] == mode for q in questions)
        assert all(q["prompt"] and q["explanation"] for q in questions)
    mixed = make_quiz(count=3, seed=3, mode="mixed")
    assert [q["kind"] for q in mixed] == ["meaning", "check", "cause"]


def test_cli_decode_mode06_and_cvn(capsys) -> None:
    assert main(["decode", "46 21 80 05 25 24 20 05 FF FF", "49 06 01 1A 2B 3C 4D"]) == 0
    out = capsys.readouterr().out
    assert "Mode 06" in out and "قريب من الحد" in out
    assert "CVN" in out and "1A2B3C4D" in out


def test_cli_lookup_shows_checklist(capsys) -> None:
    assert main(["lookup", "P0300"]) == 0
    out = capsys.readouterr().out
    assert "قائمة فحص الإطار المجمد" in out
    assert "PID 0C" in out
