import feedparser
import pandas as pd
from datetime import datetime
import os

RSS_FEEDS = {
    "bleepingcomputer": "https://www.bleepingcomputer.com/feed/",
    "thehackernews": "https://feeds.feedburner.com/TheHackersNews",
}

OUTPUT_PATH = "data/raw/rss_incidents.csv"
os.makedirs("data/raw", exist_ok=True)

all_incidents = []

for source, url in RSS_FEEDS.items():
    feed = feedparser.parse(
        url,
        request_headers={
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)"
        }
    )

    print(f"📡 {source} → {len(feed.entries)} entries")

    for entry in feed.entries[:10]:
        all_incidents.append({
            "source": source,
            "title": entry.get("title", ""),
            "summary": entry.get("summary", ""),
            "link": entry.get("link", ""),
            "published": entry.get("published", ""),
            "collected_at": datetime.utcnow().isoformat()
        })

df = pd.DataFrame(all_incidents)
df.to_csv(OUTPUT_PATH, index=False)

print(f"✅ RSS incidents saved → {OUTPUT_PATH} ({len(df)} rows)")