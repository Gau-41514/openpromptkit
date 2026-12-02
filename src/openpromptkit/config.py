import json
from pathlib import Path

from .models import TestCase, TestSuite


class ConfigError(ValueError):
    """Raised when a test configuration is invalid."""


def load_suite(path: str | Path) -> TestSuite:
    """Load a test suite from a JSON file."""

    path = Path(path)

    if not path.exists():
        raise ConfigError(f"Configuration file not found: {path}")

    if path.suffix.lower() != ".json":
        raise ConfigError("Only JSON configuration files are supported in the MVP.")

    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ConfigError(f"Invalid JSON: {exc}") from exc

    if not isinstance(data, dict):
        raise ConfigError("Configuration must contain a JSON object.")

    name = data.get("name")
    cases = data.get("cases")

    if not isinstance(name, str) or not name.strip():
        raise ConfigError("'name' must be a non-empty string.")

    if not isinstance(cases, list):
        raise ConfigError("'cases' must be a list.")

    parsed_cases = []

    for index, case in enumerate(cases, start=1):
        if not isinstance(case, dict):
            raise ConfigError(f"Case {index} must be an object.")

        case_name = case.get("name")
        prompt = case.get("prompt")

        if not isinstance(case_name, str) or not case_name.strip():
            raise ConfigError(f"Case {index}: 'name' must be a non-empty string.")

        if not isinstance(prompt, str) or not prompt.strip():
            raise ConfigError(f"Case {index}: 'prompt' must be a non-empty string.")

        expected = case.get("expected")

        if expected is not None and not isinstance(expected, str):
            raise ConfigError(f"Case {index}: 'expected' must be a string or null.")

        tags = case.get("tags", [])

        if not isinstance(tags, list) or not all(isinstance(tag, str) for tag in tags):
            raise ConfigError(f"Case {index}: 'tags' must be a list of strings.")

        parsed_cases.append(
            TestCase(
                name=case_name,
                prompt=prompt,
                expected=expected,
                tags=tags,
            )
        )

    return TestSuite(name=name, cases=parsed_cases)
