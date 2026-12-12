from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_PATH = ROOT / "data" / "raw" / "tickets.csv"
PROCESSED_PATH = ROOT / "data" / "processed" / "tickets_clean.csv"
MODEL_DIR = ROOT / "models"
REPORT_DIR = ROOT / "reports"

TEXT_COL = "texte"       
LABEL_COL = "categorie"  
MODEL_TEXT_COL = "texte_stem"
CONFIDENCE_THRESHOLD = 0.45
FALLBACK_TEAM = "File de tri manuel"