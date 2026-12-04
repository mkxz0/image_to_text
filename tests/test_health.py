from fastapi.testclient import TestClient
from dios.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_readiness_reports_scope():
    response = client.get("/ready")
    assert response.status_code == 200
    assert response.json()["solver"] == "scipy-highs"
    assert response.json()["persistence"] == "not-configured"
