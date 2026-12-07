"""Individual data quality check implementations."""
import pandas as pd


def not_null(df, rule):
    bad = int(df[rule["column"]].isna().sum())
    return bad == 0, bad


def unique(df, rule):
    bad = int(df.duplicated(subset=[rule["column"]]).sum())
    return bad == 0, bad


def accepted_values(df, rule):
    bad = int((~df[rule["column"]].isin(rule["values"])).sum())
    return bad == 0, bad


def value_range(df, rule):
    s = pd.to_numeric(df[rule["column"]], errors="coerce")
    bad = int(((s < rule["min"]) | (s > rule["max"]) | s.isna()).sum())
    return bad == 0, bad


def regex_match(df, rule):
    s = df[rule["column"]].astype(str)
    bad = int((~s.str.match(rule["pattern"])).sum())
    return bad == 0, bad


def min_rows(df, rule):
    return len(df) >= rule["min"], max(0, rule["min"] - len(df))


CHECKS = {
    "not_null": not_null,
    "unique": unique,
    "accepted_values": accepted_values,
    "range": value_range,
    "regex": regex_match,
    "min_rows": min_rows,
}
