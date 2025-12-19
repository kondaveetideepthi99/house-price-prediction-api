# Housing Price Prediction API

## Overview

Housing Price Prediction API using FastAPI and scikit-learn.  
The API predicts house prices based on structured housing features and supports both single and batch predictions.

The application is containerized using Docker and provides interactive API documentation via Swagger (OpenAPI).

---

## Features

- Predict housing prices using a regression model
- Supports single and batch predictions
- Exposes model coefficients and performance metrics
- Health check endpoint
- Interactive Swagger UI
- Automated API tests
- Dockerized for reproducible deployment

---

## Tech Stack

- Python: 3.12+
- Framework: FastAPI
- ML Library: scikit-learn
- Server: Uvicorn
- Testing: Pytest
- Containerization: Docker

---

## API Endpoints

- `GET /health`: Health check endpoint

- `POST /predict`: Accepts JSON payload for predictions

  - Single prediction payload example:
```json
{
  "houses": [
    {
      "square_footage": 1550,
      "bedrooms": 3,
      "bathrooms": 2,
      "year_built": 1997,
      "lot_size": 6800,
      "distance_to_city_center": 4.1,
      "school_rating": 7.6
    }
  ]
}
```
  - Response example:
```json 
{
  "predictions": [350000] 
}

  - Batch prediction payload example:
```json
{
  "houses": [
    {
      "square_footage": 1550,
      "bedrooms": 3,
      "bathrooms": 2,
      "year_built": 1997,
      "lot_size": 6800,
      "distance_to_city_center": 4.1,
      "school_rating": 7.6
    },
    {
      "square_footage": 2400,
      "bedrooms": 4,
      "bathrooms": 3,
      "year_built": 2005,
      "lot_size": 8500,
      "distance_to_city_center": 6.3,
      "school_rating": 8.9
    }
  ]
}
```

  - Response example:
```json
{
  "predictions": [350000, 475000]
}
```
- `GET /model-info`: Returns model coefficients, intercept, and performance metrics
  - Response example:
```json
{
  "coefficients": [120.5, 15000.0, 10000.0, -300.0, 2.5, -5000.0, 8000.0],
  "intercept": 25000.0,
  "r_squared": 0.85,
  "rmse": 15000.0
}
```   
---
## Running Locally
1. Clone the repository:
   ```bash
   git clone  <repository_url> housing-price-prediction-api
   cd housing-price-prediction-api
   ```    
2. Create and activate a virtual environment:
   ```bash
    python -m venv venv
    venv\Scripts\activate   # On Windows
   ```  
3. Install dependencies:
   ```bash
    pip install -r requirements.txt
    ``` 
4. Run the API server:
   ```bash    
    uvicorn app.main:app --reload
    ```
5. Access the API documentation at `http://localhost:8000/docs`
---

## Running Tests  

 Run the tests using pytest:
    ```bash
    pytest
    ```

## Docker Deployment  
1. Build the Docker image:
   ```bash
   docker build -t houseprice-api .
   ```  
2. Run the Docker container:
   ```bash
    docker run -p 8000:8000 houseprice-api
    ```