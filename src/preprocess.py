import re
import pandas as pd
from nltk.stem.snowball import FrenchStemmer

from src.config import RAW_PATH, PROCESSED_PATH, TEXT_COL, LABEL_COL

stemmer = FrenchStemmer()

# Small French stopword list. We deliberately KEEP negations
# (ne, pas, plus, sans) because "ne marche pas" matters.
STOPWORDS = {
    "le", "la", "les", "un", "une", "des", "du", "de", "d", "l", "et", "ou",
    "à", "a", "au", "aux", "en", "dans", "sur", "pour", "par", "avec",
    "je", "j", "mon", "ma", "mes", "ce", "cet", "cette", "ces", "il", "elle",
    "nous", "vous", "on", "est", "sont", "suis", "c", "qu", "que", "qui",
    "bonjour", "bonsoir", "salut", "merci", "cordialement", "svp",
}


def clean_text(text: str) -> str:
    text = str(text).lower()
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def stem_text(text: str) -> str:
    tokens = re.findall(r"\w+", text)                      # tokenization
    tokens = [t for t in tokens if t not in STOPWORDS]     # stopwords
    return " ".join(stemmer.stem(t) for t in tokens)       # stemming


def main():
    df = pd.read_csv(RAW_PATH)
    df = df.dropna(subset=[TEXT_COL, LABEL_COL])
    df[TEXT_COL] = df[TEXT_COL].map(clean_text)
    df = df[df[TEXT_COL] != ""].drop_duplicates(subset=[TEXT_COL])
    df["texte_stem"] = df[TEXT_COL].map(stem_text)

    PROCESSED_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_PATH, index=False, encoding="utf-8")
    print(f"{len(df)} tickets saved to {PROCESSED_PATH}")
    print(df[[TEXT_COL, "texte_stem"]].head(5).to_string())


if __name__ == "__main__":
    main()