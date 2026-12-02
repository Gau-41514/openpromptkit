from dataclasses import dataclass, field


@dataclass
class TestCase:
    """A single prompt evaluation test case."""

    name: str
    prompt: str
    expected: str | None = None
    tags: list[str] = field(default_factory=list)


@dataclass
class TestSuite:
    """A collection of prompt evaluation test cases."""

    name: str
    cases: list[TestCase] = field(default_factory=list)
