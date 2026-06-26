from joblib import load
from utils import OUTPUT_DIR
from safety_responses import build_response

MODEL_PATH = OUTPUT_DIR / "dv_intent_model.joblib"

def analyze_message(text):
    model = load(MODEL_PATH)
    intent = model.predict([text])[0]
    probabilities = model.predict_proba([text])[0]
    confidence = float(max(probabilities))
    response = build_response(intent, confidence)
    return intent, confidence, response

def main():
    if not MODEL_PATH.exists():
        raise FileNotFoundError("Lance d'abord : python src/train_intent_model.py")

    examples = [
        "Il m'a frappée et il est encore dans la maison",
        "Je crois qu'il lit mes messages et suit ma localisation",
        "Mon partenaire contrôle tout mon argent",
        "Je veux trouver une ligne d'aide",
    ]

    for text in examples:
        intent, confidence, response = analyze_message(text)
        print("\\nMessage :", text)
        print("Intention :", intent)
        print("Confiance :", round(confidence, 3))
        print("Réponse :", response)

if __name__ == "__main__":
    main()
