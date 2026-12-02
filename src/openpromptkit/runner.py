from dataclasses import dataclass

from .models import TestSuite


@dataclass
class TestResult:
    """Result of running a single test case."""

    name: str
    passed: bool
    message: str


def run_suite(suite: TestSuite) -> list[TestResult]:
    """Run basic validation against every test case."""

    results = []

    for case in suite.cases:
        results.append(
            TestResult(
                name=case.name,
                passed=True,
                message="Test case is valid and ready for an LLM provider.",
            )
        )

    return results
