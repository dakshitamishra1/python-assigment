from uuid import UUID

from sqlmodel import Session

from app.db.accessors.agent_accessor import create_agent_rows
from app.db.accessors.package_accessor import create_package_rows
from app.db.accessors.report_accessor import create_delivery_run, save_report
from app.db.accessors.warehouse_accessor import create_warehouse_rows
from app.schemas.delivery import DeliveryInput
from app.services.report_service import ReportDict
from app.services.simulation_service import SimulationResult


def persist_simulation_run(
    session: Session,
    delivery_input: DeliveryInput,
    simulation_result: SimulationResult,
    report: ReportDict,
    input_file: str | None = None,
) -> UUID:
    run = create_delivery_run(
        session=session,
        input_file=input_file,
        best_agent_id=report.get("best_agent"),
        total_packages=len(delivery_input.packages),
    )
    create_warehouse_rows(session, run.id, delivery_input.warehouses)
    create_agent_rows(session, run.id, simulation_result.agents)
    create_package_rows(session, run.id, simulation_result.packages)
    save_report(session, run.id, report)
    session.commit()
    return run.id
