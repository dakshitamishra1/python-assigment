from pathlib import Path

from fastapi import FastAPI

from app.api.v1.router import api_router
from app.db.accessors.json_loader import load_delivery_input
from app.db.accessors.report_writer import write_report
from app.db.database import init_db
from app.services.database_seed_service import persist_simulation_run
from app.services.report_service import build_report
from app.services.simulation_service import run_simulation

DEFAULT_INPUT_FILE = Path("data.json")
DEFAULT_REPORT_FILE = Path("report.json")

app = FastAPI(title="FastBox Delivery Simulator")
app.include_router(api_router)


@app.on_event("startup")
def startup() -> None:
    init_db()


def run_from_file(
    input_file: Path = DEFAULT_INPUT_FILE,
    output_file: Path = DEFAULT_REPORT_FILE,
    persist: bool = True,
) -> dict:
    delivery_input = load_delivery_input(input_file)
    simulation_result = run_simulation(delivery_input)
    report = build_report(simulation_result)
    write_report(report, output_file)

    if persist:
        from app.db.database import SessionLocal

        init_db()
        with SessionLocal() as session:
            persist_simulation_run(
                session=session,
                delivery_input=delivery_input,
                simulation_result=simulation_result,
                report=report,
                input_file=str(input_file),
            )

    return report


def main() -> None:
    report = run_from_file()
    print(f"Report saved to {DEFAULT_REPORT_FILE}")
    print(f"Best agent: {report.get('best_agent')}")


if __name__ == "__main__":
    main()
