import pytest

from app.schemas.delivery import DeliveryInput
from app.services.simulation_service import run_simulation


def test_run_simulation_delivers_all_packages_and_moves_agents() -> None:
    delivery_input = DeliveryInput.model_validate(
        {
            "warehouses": {"W1": [0, 0], "W2": [10, 0]},
            "agents": {"A1": [0, 1], "A2": [9, 0]},
            "packages": [
                {"id": "P1", "warehouse": "W1", "destination": [3, 4]},
                {"id": "P2", "warehouse": "W2", "destination": [13, 0]},
            ],
        }
    )

    result = run_simulation(delivery_input)

    assert len(result.packages) == 2
    assert result.agents["A1"].packages_delivered == 1
    assert result.agents["A1"].current_location == (3, 4)
    assert result.agents["A1"].total_distance == pytest.approx(6.0)
    assert result.agents["A2"].packages_delivered == 1
    assert result.agents["A2"].current_location == (13, 0)
    assert result.agents["A2"].total_distance == pytest.approx(4.0)
