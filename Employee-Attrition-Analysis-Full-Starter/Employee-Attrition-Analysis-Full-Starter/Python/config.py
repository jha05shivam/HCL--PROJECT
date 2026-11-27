from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATASET_DIR = ROOT / "Dataset"
INPUT_FILE = DATASET_DIR / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
PROCESSED_DIR = DATASET_DIR / "processed"
REPORTS_DIR = ROOT / "Reports" / "generated"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
REPORTS_DIR.mkdir(parents=True, exist_ok=True)
