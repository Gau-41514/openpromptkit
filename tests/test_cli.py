import sys
from pathlib import Path

import pytest

from openpromptkit import cli, runner

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "basic.json"


def test_passing_suite_exits_successfully(monkeypatch, capsys):
    monkeypatch.setattr(sys, "argv", ["openpromptkit", "test", str(EXAMPLE)])

    cli.main()

    assert "[PASS]" in capsys.readouterr().out


def test_failed_case_exits_one_after_printing_all_results(monkeypatch, capsys):
    results = [
        runner.TestResult("First", False, "mismatch"),
        runner.TestResult("Second", True, "ok"),
    ]
    monkeypatch.setattr(cli, "run_suite", lambda suite: results)
    monkeypatch.setattr(sys, "argv", ["openpromptkit", "test", str(EXAMPLE)])

    with pytest.raises(SystemExit) as exc:
        cli.main()

    assert exc.value.code == 1
    assert capsys.readouterr().out.splitlines()[-2:] == [
        "[FAIL] First: mismatch",
        "[PASS] Second: ok",
    ]


def test_invalid_config_exits_two(monkeypatch, tmp_path, capsys):
    path = tmp_path / "invalid.json"
    path.write_text("{", encoding="utf-8")
    monkeypatch.setattr(sys, "argv", ["openpromptkit", "test", str(path)])

    with pytest.raises(SystemExit) as exc:
        cli.main()

    assert exc.value.code == 2
    assert "Invalid JSON" in capsys.readouterr().err
