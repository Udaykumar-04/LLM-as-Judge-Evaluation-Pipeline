# LLM-as-Judge Evaluation Pipeline

A runnable Python project for evaluating and comparing LLM outputs with an LLM judge.

## Features

- JSON test suite input
- Pairwise A-vs-B evaluation
- Structured 1-5 rubric
- Correctness, faithfulness, completeness, instruction-following, tone, safety
- Robust JSON parsing
- Position-bias detection using both A/B and B/A orders
- Verbosity and adversarial probe data
- Self-enhancement mitigation through independent judge configuration
- Test-retest validation utilities
- Human/gold-label agreement utility
- Prompt and raw-response audit logging
- Token and call tracking
- OpenAI-compatible and Gemini providers
- Mock mode for offline demonstration

## Setup

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Copy `.env.example` to `.env`.

For offline demo:

```env
GENERATOR_PROVIDER=mock
JUDGE_PROVIDER=mock
```

Run:

```bash
python main.py
```

Run tests:

```bash
pytest
```

## Output

- `results/suite_report.json`
- `results/case_results.json`
- `logs/judge_runs.jsonl`

## Judging Mode

The primary mode is pairwise comparison. Each case runs twice:

1. A vs B
2. B vs A

If reversing the order changes the original winner, the case is flagged as a position flip and treated as a tie.

## Bias Handling

### Position Bias
Mitigation: evaluate both orders. Measurement: position flip rate.

### Verbosity Bias
The judge is instructed not to reward length. The adversarial suite includes verbose-but-wrong and terse-but-correct examples.

### Self-Enhancement
Use a judge from a different model family than the generator when possible.

### Sycophancy / Style
Use confidently-wrong probes and require criterion-level evidence.

### Score Clustering
Use explicit 1-5 anchors and pairwise comparison rather than relying only on absolute scores.

## Validation

The project includes utilities for:

- Human/gold-label agreement
- Test-retest consistency
- Adversarial probe analysis

## Release Gate Discussion

The judge should not be the only release gate for high-impact systems. A release gate is more trustworthy when position-flip rate is low, test-retest consistency is high, agreement with human labels is acceptable, adversarial probes are passed, and judge/generator model families are independent.

## Project Structure

```text
llm-as-judge/
├── app/
├── data/
├── results/
├── logs/
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
├── main.py
└── README.md
```

## Note

The default demo uses mock providers so the project can run without API keys. For a production-quality submission, configure separate Generator A and Generator B models/prompts and an independent judge model, then run the adversarial and validation artifacts as part of the final evaluation.
