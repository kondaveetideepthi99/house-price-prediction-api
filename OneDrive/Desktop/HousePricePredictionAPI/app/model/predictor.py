import joblib
import pandas as pd
from app.config import MODEL_PATH
from app.model.features import FEATURE_COLUMNS

artifact = joblib.load(MODEL_PATH)
model = artifact["model"]
metrics = artifact["metrics"]

def predict(houses):
    X = pd.DataFrame(
        [house.dict() for house in houses],
        columns=FEATURE_COLUMNS
    )

    return model.predict(X).tolist()


def get_model_info():
    return {
        "coefficients": model.coef_.tolist(),
        "intercept": model.intercept_,
        "metrics": metrics
    }
