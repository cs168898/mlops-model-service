from fastapi import FastAPI
from pydantic import BaseModel, Field
from prometheus_client import Counter
from prometheus_fastapi_instrumentator import Instrumentator
import numpy as np
import skops.io as sio

app = FastAPI(title="Iris MLOps Prediction API", version="1.0.0")

# Expose standard HTTP metrics (latency, request count, 4xx/5xx) at /metrics
Instrumentator().instrument(app).expose(app)

# Custom ML metric: track prediction distribution by species
PREDICTION_COUNTER = Counter(
    "iris_predictions_total",
    "Total number of Iris predictions made",
    ["species"],
)

# Load the model once at startup (not on every request)
model = sio.load(
    "models/iris_model.skops",
    trusted=["sklearn.tree._tree.Tree"],
)
SPECIES = ["setosa", "versicolor", "virginica"]

class IrisFeatures(BaseModel):
    sepal_length: float = Field(..., gt=0, example=5.1)
    sepal_width: float = Field(..., gt=0, example=3.5)
    petal_length: float = Field(..., gt=0, example=1.4)
    petal_width: float = Field(..., gt=0, example=0.2)

@app.get("/health")
def health():
    return {"status": "healthy", "model_loaded": model is not None}

@app.post("/predict")
def predict(features: IrisFeatures):
    X = np.array([[
        features.sepal_length,
        features.sepal_width,
        features.petal_length,
        features.petal_width,
    ]])
    pred_idx = int(model.predict(X)[0])
    probs = model.predict_proba(X)[0].tolist()
    species_name = SPECIES[pred_idx]

    # Increment custom prometheus counter for this predficted class
    PREDICTION_COUNTER.labels(species=species_name).inc()
    return {
        "prediction_id": pred_idx,
        "species": SPECIES[pred_idx],
        "confidence": round(max(probs), 4),
    }