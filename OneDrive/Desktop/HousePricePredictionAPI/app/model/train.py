import joblib
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_squared_error
from pathlib import Path

from app.config import MODEL_PATH
from app.model.data import generate_synthetic_data, TARGET_COLUMN
from app.model.features import FEATURE_COLUMNS  

def train():
    df = generate_synthetic_data()

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    metrics = {
        "r2": r2_score(y_test, y_pred),
        "rmse": np.sqrt(mean_squared_error(y_test, y_pred))
    }

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        {"model": model, "metrics": metrics},
        MODEL_PATH
    )

if __name__ == "__main__":
    train()
