# Zero Trust Validator

Lightweight toolkit for validating Zero Trust controls — especially micro-segmentation and identity-aware access policies.

## What it does

- Parses exported firewall rules + NAC data
- Checks whether expected segmentation boundaries are actually enforced
- Flags overly broad "exceptions"
- Produces a simple validation report

Intended as a companion to the larger AI governance work.

## Quick start

```bash
pip install -r requirements.txt
python validate.py --rules sample_segmentation.csv
```

## Why this matters

In large environments, "we have Zero Trust" on a slide often doesn't match reality in the rulebase. This helps close that gap with evidence.
