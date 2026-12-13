# Risk Scoring Model

A small, transparent example for calculating inherent risk priority from probability and impact.

## Formula
**Risk score = Probability (1–5) × Impact (1–5)**

| Score | Priority |
|---:|---|
| 1–4 | Low |
| 5–9 | Moderate |
| 10–16 | High |
| 17–25 | Critical |

Probability and impact scales must be agreed by the organization. This model does not replace risk-owner judgment, regulatory controls, or escalation policies.

## Run
Requires Python 3.9 or later.

```bash
python risk_score.py
```

The script reads `risks.csv` and prints calculated scores. Example data is fictional.
