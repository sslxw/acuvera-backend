import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    """Test the health check endpoint."""
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_model_info_endpoint():
    """Test the model info endpoint."""
    response = client.get("/api/model-info")
    assert response.status_code == 200
    data = response.json()
    assert "model" in data
    assert "task" in data
    assert "top_k" in data
    assert data["model"] == "watersplash/waste-classification"

def test_metrics_endpoint():
    """Test the metrics endpoint."""
    response = client.get("/api/metrics")
    assert response.status_code == 200
    data = response.json()
    assert "total" in data
    assert "per_class" in data
    assert "corrections" in data
    assert "accuracy_estimate" in data
    assert "avg_latency_ms" in data
    assert "last_n" in data

def test_export_endpoint():
    """Test the export endpoint."""
    response = client.post("/api/export")
    assert response.status_code == 200
    data = response.json()
    assert "data" in data
    assert "predictions" in data["data"]
    assert "corrections" in data["data"]

def test_import_endpoint():
    """Test the import endpoint with valid data."""
    import_data = {
        "data": {
            "predictions": [],
            "corrections": 0
        }
    }
    response = client.post("/api/import", json=import_data)
    assert response.status_code == 200
    assert response.json() == {"ok": True}

def test_import_endpoint_invalid():
    """Test the import endpoint with invalid data."""
    import_data = {"data": "invalid"}
    response = client.post("/api/import", json=import_data)
    assert response.status_code == 400
