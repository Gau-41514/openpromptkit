# OpenPromptKit

Open-source toolkit for testing, evaluating, and benchmarking LLM prompts.

OpenPromptKit is designed to make prompt testing reproducible and developer-friendly. Define prompt test cases in a simple configuration file, run them from the command line, and build toward provider integrations and automated evaluation.

> **Status:** Early MVP — actively evolving.

## Why OpenPromptKit?

Prompt changes can be difficult to evaluate consistently.

OpenPromptKit aims to provide a simple workflow:

```text
Prompt
  ↓
Test cases
  ↓
LLM provider
  ↓
Evaluation
  ↓
Results
  ↓
Benchmark
```

## Test command exit codes

Run `openpromptkit test examples/basic.json` from the repository root after
installation. The command prints all case results before reporting a failure.

| Code | Meaning |
| --- | --- |
| 0 | All cases passed. |
| 1 | At least one case failed. |
| 2 | Invalid arguments or suite configuration. |

The current runner validates test cases without calling a model. A passing
suite does not mean that a model's responses have been evaluated.
