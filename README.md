# Data Quality Framework (Python)

A small, config-driven data quality framework that validates CSV datasets
before they are loaded downstream — the same idea as enterprise Data Quality
Environment (DQE) checks, rebuilt in plain Python.

## What it does
- Reads validation rules from a YAML-style config (`rules.py`)
- Runs checks: not-null, uniqueness, accepted values, value ranges,
  row-count thresholds and regex patterns
- Produces a pass/fail report with per-rule results and offending row counts
- Exits non-zero when a critical rule fails, so it can gate a pipeline

## Run it
```bash
pip install -r requirements.txt
python -m dq.run_checks --data data/customers.csv
```

## Layout
- `dq/checks.py` — individual check implementations
- `dq/run_checks.py` — runner + report
- `dq/rules.py` — example rule set for the sample data
- `data/customers.csv` — sample dataset (contains deliberate defects)

## Why it matters
Automated data quality gates catch bad data at ingestion instead of in
downstream reports. This mirrors production ETL practice: rules are
configuration, not code, so new checks are added without redeploying logic.
