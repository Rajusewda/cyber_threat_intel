import pandas as pd
from sklearn.model_selection import train_test_split

def split(input_path):
    df = pd.read_csv(input_path)
    train, test = train_test_split(df, test_size=0.2, random_state=42)
    train.to_csv("data/labeled/train.csv", index=False)
    test.to_csv("data/labeled/test.csv", index=False)
    print("Saved train.csv & test.csv")

if __name__ == "__main__":
    split("data/labeled/incidents_labeled.csv")