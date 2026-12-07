"""Run all configured rules against a CSV and print a report.

Usage: python -m dq.run_checks --data data/customers.csv
Exit code 1 if any critical rule fails (so pipelines can gate on it).
"""
import argparse
import sys

import pandas as pd

from dq.checks import CHECKS
from dq.rules import RULES


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data/customers.csv")
    args = ap.parse_args()

    df = pd.read_csv(args.data)
    print(f"Dataset: {args.data}  rows={len(df)}  columns={list(df.columns)}\n")

    critical_failed = 0
    for rule in RULES:
        passed, bad = CHECKS[rule["check"]](df, rule)
        status = "PASS" if passed else "FAIL"
        if not passed and rule["severity"] == "critical":
            critical_failed += 1
        print(f"[{status}] {rule['name']:<22} check={rule['check']:<16} "
              f"severity={rule['severity']:<8} offending={bad}")

    print()
    if critical_failed:
        print(f"RESULT: FAIL — {critical_failed} critical rule(s) failed")
        sys.exit(1)
    print("RESULT: PASS — all critical rules passed")


if __name__ == "__main__":
    main()
