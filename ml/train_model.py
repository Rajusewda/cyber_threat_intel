import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV
from auto_label import auto_label

DATA_PATH = "data/processed/incidents_live.csv"

print("📥 Loading data...")
df = pd.read_csv(DATA_PATH)

df["text"] = (df["title"].fillna("") + " " + df["summary"].fillna("")).str.lower()
df["label"] = df["text"].apply(auto_label)

df = df[df["label"] != "other"]  # remove noise

print("🧠 Training data distribution:")
print(df["label"].value_counts())

X = df["text"]
y = df["label"]

vectorizer = TfidfVectorizer(
    max_features=8000,
    ngram_range=(1, 2),
    stop_words="english"
)

X_vec = vectorizer.fit_transform(X)

svm = LinearSVC()
model = CalibratedClassifierCV(svm)
model.fit(X_vec, y)

with open("ml/model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("ml/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("✅ Model trained & saved successfully")