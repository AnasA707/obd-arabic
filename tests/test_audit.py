"""The data-quality audit script must pass on the real dataset and
catch deliberately broken records."""

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "audit_data", ROOT / "scripts" / "audit_data.py"
)
audit_data = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(audit_data)


def _records():
    return json.loads(
        (ROOT / "src" / "obd_arabic" / "data" / "codes.json").read_text(
            encoding="utf-8"
        )
    )


def _checklists():
    return json.loads(
        (ROOT / "src" / "obd_arabic" / "data" / "checklists.json").read_text(
            encoding="utf-8"
        )
    )


def test_audit_passes_on_real_dataset():
    report = audit_data.audit(_records(), _checklists(), min_codes=3950)
    assert report["ok"], report["errors"]
    assert report["codes"] >= 3950


def test_audit_catches_duplicates_and_bad_fields():
    records = _records()
    broken = [dict(records[0]), dict(records[0])]
    broken[1]["system"] = "nope"
    broken[1]["common_causes"] = ["سبب واحد فقط"]
    report = audit_data.audit(broken, [{"code": "P9999"}], min_codes=1)
    assert not report["ok"]
    joined = " ".join(report["errors"])
    assert "duplicate code" in joined
    assert "unknown system" in joined
    assert "checklist for unknown code" in joined


def test_audit_cli_json_exit_code(capsys):
    assert audit_data.main(["--json", "--min-codes", "3950"]) == 0
    report = json.loads(capsys.readouterr().out)
    assert report["ok"] and report["codes"] >= 3950
