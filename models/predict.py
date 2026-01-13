import joblib
import os

BASE_DIR = os.path.dirname(__file__)

model = joblib.load(
    os.path.join(BASE_DIR, "saved_models", "threat_classifier.joblib")
)

def predict_text(text: str) -> str:
    """
    Predict threat label for given text.
    """
    return model.predict([text])[0]


# CLI testing ONLY (Streamlit will NOT trigger this)
if __name__ == "__main__":
    while True:
        text = input("Enter text (or 'q' to quit): ")
        if text.lower() == "q":
            break
        print("Predicted label:", predict_text(text))