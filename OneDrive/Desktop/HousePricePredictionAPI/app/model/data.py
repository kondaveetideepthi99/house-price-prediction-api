import numpy as np
import pandas as pd
from app.model.features import FEATURE_COLUMNS


TARGET_COLUMN = "price"

def generate_synthetic_data(n: int = 500) -> pd.DataFrame:
    rng = np.random.default_rng(42)

    df = pd.DataFrame({
        "square_footage": rng.integers(800, 3500, n),
        "bedrooms": rng.integers(1, 6, n),
        "bathrooms": rng.choice([1, 1.5, 2, 2.5, 3], n),
        "year_built": rng.integers(1970, 2022, n),
        "lot_size": rng.integers(3000, 12000, n),
        "distance_to_city_center": rng.uniform(1, 15, n),
        "school_rating": rng.uniform(5, 10, n),
    })

    df[TARGET_COLUMN] = (
        df["square_footage"] * 200
        + df["bedrooms"] * 15000
        + df["bathrooms"] * 20000
        - (2025 - df["year_built"]) * 500
        + df["lot_size"] * 5
        - df["distance_to_city_center"] * 10000
        + df["school_rating"] * 12000
    )

    return df
