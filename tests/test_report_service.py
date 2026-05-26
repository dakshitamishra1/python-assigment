from app.schemas.delivery import DeliveryInput
from app.services.report_service import generate_report


def test_generate_report_uses_assignment_output_shape() -> None:
    delivery_input = DeliveryInput.model_validate(
        {
            "warehouses": {"W1": [0, 0], "W2": [10, 0]},
            "agents": {"A1": [0, 1], "A2": [9, 0], "A3": [100, 100]},
            "packages": [
                {"id": "P1", "warehouse": "W1", "destination": [3, 4]},
                {"id": "P2", "warehouse": "W2", "destination": [13, 0]},
            ],
        }
    )

    report = generate_report(delivery_input)

    assert report == {
        "A1": {
            "packages_delivered": 1,
            "total_distance": 6.0,
            "efficiency": 6.0,
        },
        "A2": {
            "packages_delivered": 1,
            "total_distance": 4.0,
            "efficiency": 4.0,
        },
        "A3": {
            "packages_delivered": 0,
            "total_distance": 0.0,
            "efficiency": None,
        },
        "best_agent": "A2",
    }


def test_generate_report_selects_lower_efficiency_agent() -> None:
    delivery_input = DeliveryInput.model_validate(
        {
            "warehouses": {"W1": [0, 0]},
            "agents": {"A1": [0, 1], "A2": [100, 100]},
            "packages": [
                {"id": "P1", "warehouse": "W1", "destination": [3, 4]},
                {"id": "P2", "warehouse": "W1", "destination": [1, 0]},
            ],
        }
    )

    report = generate_report(delivery_input)

    assert report["best_agent"] == "A1"
