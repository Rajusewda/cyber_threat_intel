import pickle
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.abspath(
    os.path.join(BASE_DIR, "..", "models", "saved_models", "threat_classifier.joblib")
)

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)


def predict_threat(text: str):
    text = text.lower().strip()

    if len(text.split()) < 3:
        return "unknown", 0.0

    probs = model.predict_proba([text])[0]

    best_idx = np.argmax(probs)
    confidence = probs[best_idx]
    label = model.classes_[best_idx]

    if confidence < 0.4:
        return "unknown", confidence

    return label, confidence