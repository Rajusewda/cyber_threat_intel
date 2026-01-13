import re
import pandas as pd

def clean_text(text: str) -> str:
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

def clean_csv(input_path, output_path):
    df = pd.read_csv(input_path)
    df["clean_text"] = (df["title"].fillna("") + " " + df["summary"].fillna("")).apply(clean_text)
    df.to_csv(output_path, index=False)
    print(f"Cleaned CSV saved → {output_path} ({len(df)} rows)")

if __name__ == "__main__":
    clean_csv(
        "data/raw/incidents_raw.csv",
        "data/processed/incidents_clean.csv"
    )