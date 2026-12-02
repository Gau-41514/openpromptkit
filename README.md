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
