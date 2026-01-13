import feedparser
import pandas as pd
from datetime import datetime
import os
import ssl
import certifi

def _patched_https_context():
    return ssl.create_default_context(cafile=certifi.where())

ssl._create_default_https_context = _patched_https_context
RSS_FEEDS = {
    "US-CERT": "https://www.cisa.gov/cybersecurity-advisories/rss.xml"
}

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
}

def collect_rss():
    articles = []

    for source, url in RSS_FEEDS.items():
        feed = feedparser.parse(url, request_headers=HEADERS)

        if feed.bozo:
            print(f"[WARNING] Feed issue ({source}): {feed.bozo_exception}")

        print(f"[INFO] Source: {source}")
        print(f"[INFO] Entries found: {len(feed.entries)}")

        for entry in feed.entries:
            title = entry.get("title", "").strip()

            summary = (
                entry.get("summary")
                or entry.get("description")
                or (entry.get("content")[0].get("value") if "content" in entry else "")
            )

            published = entry.get("published", "")

            if title and summary:
                articles.append({
                    "title": title,
                    "summary": summary,
                    "published": published,
                    "source": source,
                    "collected_at": datetime.utcnow()
                })

    return pd.DataFrame(articles)


if __name__ == "__main__":
    os.makedirs("data/raw", exist_ok=True)

    df = collect_rss()

    df.to_csv("data/raw/incidents_raw.csv", index=False)
print(f"Saved CSV with {len(df)} rows")