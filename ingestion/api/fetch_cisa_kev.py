# ingestion/api/fetch_cisa_kev.py

import requests
import pandas as pd
from datetime import datetime
import os

CISA_KEV_URL = "https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json"

OUTPUT_PATH = "data/raw/cisa_kev_incidents.csv"

def fetch_cisa_kev():
    print("📡 Fetching CISA KEV data...")

    response = requests.get(CISA_KEV_URL, timeout=20)
    response.raise_for_status()

    data = response.json()
    vulnerabilities = data.get("vulnerabilities", [])

    rows = []

    for v in vulnerabilities:
        rows.append({
            "source": "CISA KEV",
            "title": v.get("vulnerabilityName"),
            "summary": v.get("shortDescription"),
            "cve_id": v.get("cveID"),
            "vendor": v.get("vendorProject"),
            "product": v.get("product"),
            "date_added": v.get("dateAdded"),
            "due_date": v.get("dueDate"),
            "label": "ransomware" if "ransomware" in (v.get("shortDescription") or "").lower() else "malware",
            "collected_at": datetime.utcnow().isoformat()
        })

    df = pd.DataFrame(rows)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)

    print(f"✅ Saved {len(df)} incidents → {OUTPUT_PATH}")

if __name__ == "__main__":
    fetch_cisa_kev()