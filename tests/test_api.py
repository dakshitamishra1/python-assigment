from fastapi.testclient import TestClient

from app.main import app


def test_simulate_endpoint_returns_report() -> None:
    client = TestClient(app)

    response = client.post(
        "/api/v1/delivery/simulate",
        json={
            "warehouses": {"W1": [0, 0]},
            "agents": {"A1": [0, 1]},
            "packages": [
                {"id": "P1", "warehouse": "W1", "destination": [3, 4]}
            ],
        },
    )

    assert response.status_code == 200
    assert response.json()["best_agent"] == "A1"
