from pydantic import BaseModel, Field
from typing import List

class HouseFeatures(BaseModel):
    square_footage: int = Field(example=1550)
    bedrooms: int = Field(..., example=3)
    bathrooms: float = Field(..., example=2.0)
    year_built: int = Field(..., example=1997)
    lot_size: int = Field(..., example=6800)
    distance_to_city_center: float = Field(..., example=4.1)
    school_rating: float = Field(..., example=7.6)

class PredictionRequest(BaseModel):
    houses: List[HouseFeatures]

class PredictionResponse(BaseModel):
    predictions: List[float]
