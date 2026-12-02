import json

import pytest

from openpromptkit.config import ConfigError, load_suite


def test_load_suite(tmp_path):
    config = {
        "name": "Demo",
        "cases": [
            {
                "name": "Greeting",
                "prompt": "Say hello.",
                "expected": "A greeting",
                "tags": ["basic"],
            }
        ],
    }

    path = tmp_path / "suite.json"
    path.write_text(json.dumps(config), encoding="utf-8")

    suite = load_suite(path)

    assert suite.name == "Demo"
    assert len(suite.cases) == 1
    assert suite.cases[0].name == "Greeting"


def test_missing_file():
    with pytest.raises(ConfigError, match="not found"):
        load_suite("does-not-exist.json")


def test_invalid_extension(tmp_path):
    path = tmp_path / "suite.yaml"
    path.write_text("name: Demo", encoding="utf-8")

    with pytest.raises(ConfigError, match="Only JSON"):
        load_suite(path)
