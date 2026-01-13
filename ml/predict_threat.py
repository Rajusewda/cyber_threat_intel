import os
import pickle
import numpy as np

# -------- PATH SAFE LOADING (LOCAL + STREAMLIT CLOUD) --------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

with open(VECTORIZER_PATH, "rb") as f:
    vectorizer = pickle.load(f)


def predict_threat(text: str):
    text = text.lower().strip()

    # very small / meaningless input
    if len(text.split()) < 3:
        return "unknown", 0.0

    X = vectorizer.transform([text])
    probs = model.predict_proba(X)[0]

    best_idx = np.argmax(probs)
    confidence = float(probs[best_idx])
    label = model.classes_[best_idx]

    # confidence threshold
    if confidence < 0.4:
        return "unknown", confidence

    return label, confidence