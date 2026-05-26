from pathlib import Path

from app.db.accessors.json_loader import load_delivery_input
from app.services.report_service import generate_report

TEST_CASES_DIR = Path("Python Assignment(Delivery System Test Cases)")


def test_all_assignment_json_cases_deliver_every_package() -> None:
    for test_case in sorted(TEST_CASES_DIR.glob("test_case_*.json")):
        delivery_input = load_delivery_input(test_case)
        report = generate_report(delivery_input)

        delivered_count = sum(
            agent_report["packages_delivered"]
            for agent_code, agent_report in report.items()
            if agent_code != "best_agent"
        )

        assert delivered_count == len(delivery_input.packages), test_case.name
        assert report["best_agent"] in delivery_input.agents, test_case.name
