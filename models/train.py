import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import classification_report
import joblib
import os

def train():
    train_df = pd.read_csv("data/labeled/train.csv")
    test_df  = pd.read_csv("data/labeled/test.csv")

    X_train = train_df["clean_text"]
    y_train = train_df["label"]
    X_test  = test_df["clean_text"]
    y_test  = test_df["label"]

    model = Pipeline([
        ("tfidf", TfidfVectorizer(
            ngram_range=(1,2),
            max_df=0.9,
            min_df=1
        )),
        ("clf", LogisticRegression(max_iter=1000))
    ])

    model.fit(X_train, y_train)
    preds = model.predict(X_test)

    print("\n=== Classification Report ===")
    print(classification_report(y_test, preds))

    os.makedirs("models/saved_models", exist_ok=True)
    joblib.dump(model, "models/saved_models/threat_classifier.joblib")
    print("\nModel saved → models/saved_models/threat_classifier.joblib")

if __name__ == "__main__":
    train()