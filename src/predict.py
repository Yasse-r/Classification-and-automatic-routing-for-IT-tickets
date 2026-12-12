import joblib

from src.config import (
    MODEL_DIR, MODEL_TEXT_COL, CONFIDENCE_THRESHOLD, FALLBACK_TEAM,
)
from src.preprocess import clean_text, stem_text
from src.routing import route_ticket as route_category  # friend's rules

_model = None


def route_ticket(text: str) -> dict:
    global _model
    if _model is None:
        _model = joblib.load(MODEL_DIR / "categorie.joblib")

    # Same preparation as in training
    prepared = clean_text(text)
    if MODEL_TEXT_COL == "texte_stem":
        prepared = stem_text(prepared)

    probas = _model.predict_proba([prepared])[0]
    best = probas.argmax()
    category = _model.classes_[best]
    confidence = float(probas[best])

    team = route_category(category)
    if confidence < CONFIDENCE_THRESHOLD or team is None:
        team = FALLBACK_TEAM

    return {
        "categorie": category,
        "confiance": round(confidence, 3),
        "equipe": team,
    }


if __name__ == "__main__":
    import sys
    ticket = " ".join(sys.argv[1:]) or "le wifi ne marche plus"
    print(route_ticket(ticket))