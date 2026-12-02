from openpromptkit.models import TestCase as PromptTestCase
from openpromptkit.models import TestSuite as PromptTestSuite


def test_test_case_creation():
    case = PromptTestCase(
        name="Greeting",
        prompt="Say hello.",
        expected="A greeting",
        tags=["basic"],
    )

    assert case.name == "Greeting"
    assert case.prompt == "Say hello."
    assert case.expected == "A greeting"
    assert case.tags == ["basic"]


def test_test_suite_creation():
    case = PromptTestCase(name="Greeting", prompt="Say hello.")
    suite = PromptTestSuite(name="Demo", cases=[case])

    assert suite.name == "Demo"
    assert len(suite.cases) == 1
