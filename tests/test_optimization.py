from fastapi.testclient import TestClient
from dios.main import app

client = TestClient(app)

def test_solves_linear_production_mix():
    payload = {
        "name": "production-mix-test",
        "sense": "maximize",
        "variables": [
            {"name": "chairs", "objective": 25},
            {"name": "tables", "objective": 40},
        ],
        "constraints": [
            {"name": "wood", "coefficients": {"chairs": 3, "tables": 5}, "upper_bound": 300},
            {"name": "labor", "coefficients": {"chairs": 4, "tables": 2}, "upper_bound": 200},
        ],
    }
    response = client.post("/api/v1/optimization/solve", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "optimal"
    assert body["objective_value"] is not None
    assert body["variables"]["chairs"] >= 0
    assert body["variables"]["tables"] >= 0

def test_rejects_unknown_variable_reference():
    payload = {
        "variables": [{"name": "x", "objective": 1}],
        "constraints": [{"name": "bad", "coefficients": {"missing": 1}, "upper_bound": 2}],
    }
    response = client.post("/api/v1/optimization/solve", json=payload)
    assert response.status_code == 422

def test_solves_integer_variable():
    payload = {
        "sense": "maximize",
        "variables": [{"name": "batches", "kind": "integer", "objective": 7}],
        "constraints": [{"name": "capacity", "coefficients": {"batches": 2}, "upper_bound": 5}],
    }
    response = client.post("/api/v1/optimization/solve", json=payload)
    assert response.status_code == 200
    assert response.json()["variables"]["batches"] == 2
