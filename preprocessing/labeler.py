import pandas as pd

RULES = {
    "phishing": ["phishing", "credential", "fake email", "spoof"],
    "ransomware": ["ransomware", "encrypt", "decrypt"],
    "malware": ["malware", "trojan", "virus", "backdoor"],
    "ddos": ["ddos", "denial of service"],
    "data_breach": ["data breach", "leak", "exposed"]
}

def assign_label(text):
    for label, keys in RULES.items():
        for k in keys:
            if k in text:
                return label
    return "other"

def label_csv(input_path, output_path):
    df = pd.read_csv(input_path)
    df["label"] = df["clean_text"].apply(assign_label)
    df.to_csv(output_path, index=False)
    print(f"Labeled CSV saved → {output_path}")
    print(df["label"].value_counts())

if __name__ == "__main__":
    label_csv(
        "data/processed/incidents_clean.csv",
        "data/labeled/incidents_labeled.csv"
    )