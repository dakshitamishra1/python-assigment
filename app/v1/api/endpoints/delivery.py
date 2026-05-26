from pathlib import Path
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session

from app.db.accessors.json_loader import load_delivery_input
from app.db.accessors.report_accessor import get_latest_report, list_delivery_runs
from app.db.accessors.report_writer import read_report, write_report
from app.db.database import get_db_session, init_db
from app.schemas.delivery import DeliveryInput
from app.services.database_seed_service import persist_simulation_run
from app.services.report_service import build_report, generate_report
from app.services.simulation_service import run_simulation

router = APIRouter(prefix="/delivery", tags=["delivery"])

DEFAULT_INPUT_PATH = Path("data.json")
DEFAULT_REPORT_PATH = Path("report.json")


@router.post("/simulate")
def simulate_delivery(payload: DeliveryInput) -> dict[str, Any]:
    return generate_report(payload)


@router.post("/simulate-file")
def simulate_delivery_file(
    input_path: str = str(DEFAULT_INPUT_PATH),
    output_path: str = str(DEFAULT_REPORT_PATH),
    persist: bool = True,
    session: Session = Depends(get_db_session),
) -> dict[str, Any]:
    try:
        delivery_input = load_delivery_input(input_path)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail=f"Input file not found: {input_path}") from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    simulation_result = run_simulation(delivery_input)
    report = build_report(simulation_result)
    write_report(report, output_path)

    if persist:
        init_db()
        persist_simulation_run(
            session=session,
            delivery_input=delivery_input,
            simulation_result=simulation_result,
            report=report,
            input_file=input_path,
        )

    return report


@router.get("/report/latest")
def latest_report(session: Session = Depends(get_db_session)) -> dict[str, Any]:
    init_db()
    stored_report = get_latest_report(session)
    if stored_report is not None:
        return stored_report

    try:
        return read_report(DEFAULT_REPORT_PATH)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=404, detail="No report has been generated") from exc


@router.get("/runs")
def delivery_runs(session: Session = Depends(get_db_session)) -> list[dict[str, Any]]:
    init_db()
    return [
        {
            "id": run.id,
            "input_file": run.input_file,
            "created_at": run.created_at.isoformat(),
            "best_agent_id": run.best_agent_id,
            "total_packages": run.total_packages,
        }
        for run in list_delivery_runs(session)
    ]
