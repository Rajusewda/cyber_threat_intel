import pickle
import numpy as np

with open("ml/model.pkl", "rb") as f:
    model = pickle.load(f)

with open("ml/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)


def predict_threat(text: str):
    text = text.lower().strip()

    if len(text.split()) < 3:
        return "unknown", 0.0

    X = vectorizer.transform([text])
    probs = model.predict_proba(X)[0]

    best_idx = np.argmax(probs)
    confidence = probs[best_idx]
    label = model.classes_[best_idx]

    if confidence < 0.4:
        return "unknown", confidence

    return label, confidence