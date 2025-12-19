from fastapi import FastAPI
from app.schemas import PredictionRequest, PredictionResponse
from app.model.predictor import predict, get_model_info
from app.config import API_TITLE, API_VERSION

app = FastAPI(title=API_TITLE, version=API_VERSION)

@app.get("/health")
def health():
    return {"status": "ok"}

# @app.post("/predict", response_model=PredictionResponse)
# def predict_price(request: PredictionRequest):
#     features = [
#         [
#             h.square_footage,
#             h.bedrooms,
#             h.bathrooms,
#             h.year_built,
#             h.lot_size,
#             h.distance_to_city_center,
#             h.school_rating,
#         ]
#         for h in request.houses
#     ]

#     return {"predictions": predict(features)}

@app.post("/predict", response_model=PredictionResponse)
def predict_price(request: PredictionRequest):
    return {"predictions": predict(request.houses)}


@app.get("/model-info")
def model_info():
    return get_model_info()
