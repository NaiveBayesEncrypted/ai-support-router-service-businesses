# AI Support Router for Service Businesses

An AI-assisted ticket router that classifies customer messages by department, urgency, and confidence, then compares predictions against labeled examples.

## Tech Stack

- Python 3
- CSV ingestion
- SQLite-style local workflow
- heuristic classifier with LLM-ready interface
- evaluation metrics

## How To Run

```bash
python app.py
```

The script writes a machine-readable report to `outputs/report.json`. Dashboard-oriented projects may also write an HTML file under `outputs/` that can be opened locally.

## Example Output

```text
ticket routing accuracy: 1.0
suggestions:
- T-100 -> billing / medium (0.81)
- T-101 -> tech / medium (0.95)
- T-102 -> sales / medium (0.95)
- T-103 -> spam / medium (0.95)
```

## Why This Matters

AI support tooling is useful only if it improves routing quality. This project shows classification, human-review thinking, and basic evaluation instead of pretending automation is perfect.
