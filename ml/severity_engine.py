# ml/severity_engine.py

import pandas as pd

# --- keyword signals ---
CRITICAL_KEYWORDS = [
    "remote code execution",
    "rce",
    "zero-day",
    "actively exploited",
    "wormable"
]

HIGH_KEYWORDS = [
    "privilege escalation",
    "authentication bypass",
    "command injection",
    "deserialization"
]


def assign_severity(row):
    text = f"{row.get('title','')} {row.get('description','')}".lower()
    cvss = row.get("cvss_score", 0)

    # ---- Rule 1: CVSS based ----
    if cvss >= 9.0:
        return "critical", "P1", "CVSS ≥ 9.0"

    if cvss >= 7.0:
        return "high", "P2", "CVSS ≥ 7.0"

    # ---- Rule 2: Keyword based ----
    for kw in CRITICAL_KEYWORDS:
        if kw in text:
            return "critical", "P1", f"keyword: {kw}"

    for kw in HIGH_KEYWORDS:
        if kw in text:
            return "high", "P2", f"keyword: {kw}"

    # ---- Default ----
    return "medium", "P3", "default risk"


def apply_severity(df: pd.DataFrame) -> pd.DataFrame:
    results = df.apply(assign_severity, axis=1, result_type="expand")
    df["severity"] = results[0]
    df["priority"] = results[1]
    df["severity_reason"] = results[2]
    return df