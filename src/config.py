from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"
RAW_DATA = DATA_DIR / "raw"
PROCESSED_DATA = DATA_DIR / "processed"

MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "rf_model.pkl"

REPORT_DIR = BASE_DIR / "reports"