from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_health():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "healthy", "model_loaded": True}

def test_predict_valid():
    payload = {
        "sepal_length": 5.1,
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2,
    }
    res = client.post("/predict", json=payload)
    assert res.status_code == 200
    body = res.json()
    assert body["species"] in ["setosa", "versicolor", "virginica"]
    assert 0.0 <= body["confidence"] <= 1.0

def test_predict_invalid_negative_value():
    payload = {
        "sepal_length": -1.0,
        "sepal_width": 3.5,
        "petal_length": 1.4,
        "petal_width": 0.2,
    }
    res = client.post("/predict", json=payload)
    assert res.status_code == 422

def test_metrics_endpoint():
    res = client.get("/metrics")
    assert res.status_code == 200
    assert "iris_predictions_total" in res.text