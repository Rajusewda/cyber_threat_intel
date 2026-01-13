# preprocessing/normalize_cisa.py

import pandas as pd
from datetime import datetime, UTC
import os
import re
import html

INPUT_PATH = "data/raw/cisa_kev_incidents.csv"
OUTPUT_PATH = "data/processed/incidents_live.csv"

def clean_text(text):
    text = html.unescape(str(text))
    text = re.sub(r"<.*?>", "", text)
    return text.strip()

def normalize():
    print("🧹 Normalizing CISA data...")

    df = pd.read_csv(INPUT_PATH)

    # ----- SAFE RENAME -----
    df = df.rename(columns={
        "vulnerabilityName": "title",
        "shortDescription": "summary"
    })

    # ----- HARD RESET SUMMARY (MOST IMPORTANT) -----
    df["summary"] = df["summary"].fillna("")
    df["summary"] = df["summary"].apply(clean_text)

    # ----- LABEL -----
    df["label"] = "malware"

    # ----- SEVERITY LOGIC -----
    def severity_map(text):
        t = text.lower()
        if "ransomware" in t:
            return "critical"
        if "remote" in t or "unauthenticated" in t:
            return "high"
        return "medium"

    df["severity"] = df["summary"].apply(severity_map)

    # ----- PRIORITY -----
    df["priority"] = df["severity"].map({
        "critical": "P1",
        "high": "P2",
        "medium": "P3"
    })

    # ----- TIMESTAMP -----
    df["collected_at"] = datetime.now(UTC).isoformat()

    final_cols = [
        "source",
        "title",
        "summary",
        "cve_id",
        "vendor",
        "product",
        "severity",
        "priority",
        "label",
        "collected_at"
    ]

    df = df[final_cols]

    os.makedirs("data/processed", exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"✅ Clean incidents saved → {OUTPUT_PATH} ({len(df)} rows)")

if __name__ == "__main__":
    normalize()