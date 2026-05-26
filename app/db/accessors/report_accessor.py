import json
from uuid import UUID

from sqlmodel import Session, select

from app.db.models.delivery_run import DeliveryRun
from app.db.models.report import Report
from app.services.report_service import ReportDict


def create_delivery_run(
    session: Session,
    input_file: str | None,
    best_agent_id: object,
    total_packages: int,
) -> DeliveryRun:
    run = DeliveryRun(
        input_file=input_file,
        best_agent_id=str(best_agent_id) if best_agent_id is not None else None,
        total_packages=total_packages,
    )
    session.add(run)
    session.flush()
    return run


def save_report(session: Session, run_id: UUID, report: ReportDict) -> Report:
    row = Report(run_id=run_id, report_json=json.dumps(report))
    session.add(row)
    session.flush()
    return row


def get_latest_report(session: Session) -> dict | None:
    statement = select(Report).order_by(Report.created_at.desc(), Report.id.desc())
    report = session.exec(statement).first()
    if report is None:
        return None
    data = json.loads(report.report_json)
    if not isinstance(data, dict):
        raise ValueError("stored report JSON must contain an object")
    return data


def list_delivery_runs(session: Session) -> list[DeliveryRun]:
    statement = select(DeliveryRun).order_by(DeliveryRun.created_at.desc())
    return list(session.exec(statement).all())
