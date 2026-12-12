import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import ConfusionMatrixDisplay, classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC

from src.config import PROCESSED_PATH, MODEL_DIR, REPORT_DIR, TEXT_COL, LABEL_COL


def main():
    MODEL_DIR.mkdir(exist_ok=True)
    REPORT_DIR.mkdir(exist_ok=True)

    df = pd.read_csv(PROCESSED_PATH)

    # 1. Split: 80% to learn from, 20% hidden to test
    X_train, X_test, y_train, y_test = train_test_split(
        df[TEXT_COL], df[LABEL_COL],
        test_size=0.2, random_state=42, stratify=df[LABEL_COL],
    )

    # 2. Pipeline: text -> numbers (TF-IDF) -> classifier
    model = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True)),
        ("clf", CalibratedClassifierCV(LinearSVC(), cv=3)),
    ])
    model.fit(X_train, y_train)

    # 3. Evaluate on the tickets the model has never seen
    pred = model.predict(X_test)
    report = classification_report(y_test, pred, zero_division=0)
    print(report)
    (REPORT_DIR / "report_categorie.txt").write_text(report, encoding="utf-8")

    fig, ax = plt.subplots(figsize=(7, 6))
    ConfusionMatrixDisplay.from_predictions(
        y_test, pred, ax=ax, xticks_rotation=30, colorbar=False
    )
    ax.set_title("Confusion matrix - category")
    fig.tight_layout()
    fig.savefig(REPORT_DIR / "confusion_categorie.png", dpi=150)

    # 4. Save the trained pipeline
    joblib.dump(model, MODEL_DIR / "categorie.joblib")
    print("Model saved.")


if __name__ == "__main__":
    main()      