import os
from typing import List

import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI(
    title="ML Service",
    description="ML-сервис с /health и /predict для примера Blue-Green деплоя.",
    version="1.0.0",
)


class PredictRequest(BaseModel):
    x: List[float]


class PredictResponse(BaseModel):
    prediction: float
    model_version: str


class DummyModel:

    def predict(self, X):
        result = []
        for row in X:
            result.append(float(sum(row)))
        return result


MODEL_VERSION = os.getenv("MODEL_VERSION", "v1.0.0")
MODEL_PATH = os.getenv("MODEL_PATH", "models/model.pkl")


def load_model():
    if os.path.exists(MODEL_PATH):
        try:
            model = joblib.load(MODEL_PATH)
            print(f"[MODEL] Loaded model from {MODEL_PATH}")
            return model
        except Exception as e:
            print(f"[MODEL] Error loading model from {MODEL_PATH}: {e}. Using DummyModel.")
    else:
        print(f"[MODEL] File {MODEL_PATH} not found. Using DummyModel.")
    return DummyModel()


model = load_model()


@app.get("/health")
def health():
    """Проба жизни сервиса и версия модели."""
    return {
        "status": "ok",
        "version": MODEL_VERSION,
        "model_path": MODEL_PATH,
    }


@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    x_array = np.array([request.x], dtype=float)
    y_pred = model.predict(x_array)
    prediction_value = float(y_pred[0])
    print(f"[PREDICT] x={request.x} -> y={prediction_value} (version={MODEL_VERSION})")
    return PredictResponse(prediction=prediction_value, model_version=MODEL_VERSION)
