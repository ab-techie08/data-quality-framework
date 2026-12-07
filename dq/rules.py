"""Example rule set for data/customers.csv.

Each rule: dataset column, check type, parameters, severity.
Rules are configuration so new checks need no code changes.
"""

RULES = [
    {"name": "customer_id_not_null", "column": "customer_id", "check": "not_null", "severity": "critical"},
    {"name": "customer_id_unique", "column": "customer_id", "check": "unique", "severity": "critical"},
    {"name": "email_pattern", "column": "email", "check": "regex", "pattern": r"^[^@\s]+@[^@\s]+\.[^@\s]+$", "severity": "warning"},
    {"name": "status_values", "column": "status", "check": "accepted_values", "values": ["active", "inactive"], "severity": "critical"},
    {"name": "age_range", "column": "age", "check": "range", "min": 0, "max": 120, "severity": "warning"},
    {"name": "min_rows", "column": None, "check": "min_rows", "min": 5, "severity": "critical"},
]
