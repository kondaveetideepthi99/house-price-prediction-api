from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model" / "artifacts" / "model.joblib"

API_TITLE = "Housing Price Prediction API"
API_VERSION = "1.0.0"
