import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import os

URL = "https://thehackernews.com/"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def scrape():
    res = requests.get(URL, headers=HEADERS)
    soup = BeautifulSoup(res.text, "html.parser")

    articles = []

    posts = soup.find_all("div", class_="body-post")

    for post in posts:
        title = post.find("h2")
        desc = post.find("div", class_="home-desc")

        if title and desc:
            articles.append({
                "title": title.text.strip(),
                "summary": desc.text.strip(),
                "source": "The Hacker News",
                "collected_at": datetime.utcnow()
            })

    return pd.DataFrame(articles)

if __name__ == "__main__":
    os.makedirs("data/raw", exist_ok=True)

    df = scrape()
    df.to_csv("data/raw/incidents_raw.csv", index=False)
    print(f"Saved {len(df)} rows")