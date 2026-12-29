import argparse

from .config import ConfigError, load_suite
from .runner import run_suite


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="openpromptkit",
        description="Test, evaluate, and benchmark LLM prompts.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    test_parser = subparsers.add_parser(
        "test",
        help="Validate and run a prompt test suite.",
    )
    test_parser.add_argument(
        "config",
        help="Path to a JSON test suite.",
    )

    args = parser.parse_args()

    if args.command == "test":
        try:
            suite = load_suite(args.config)
            results = run_suite(suite)
        except ConfigError as exc:
            parser.error(str(exc))
            return

        print(f"\nSuite: {suite.name}")
        print(f"Tests: {len(results)}")

        for result in results:
            status = "PASS" if result.passed else "FAIL"
            print(f"[{status}] {result.name}: {result.message}")

        if any(not result.passed for result in results):
            raise SystemExit(1)


if __name__ == "__main__":
    main()
