from uuid import UUID

from sqlmodel import Session

from app.db.models.package import Package
from app.services.simulation_service import PackageDeliveryResult


def create_package_rows(
    session: Session, run_id: UUID, packages: list[PackageDeliveryResult]
) -> list[Package]:
    rows = [
        Package(
            run_id=run_id,
            package_code=package.package_id,
            warehouse_code=package.warehouse,
            destination_x=package.destination[0],
            destination_y=package.destination[1],
            assigned_agent_code=package.assigned_agent,
            delivery_distance=package.total_distance,
            delivered=True,
        )
        for package in packages
    ]
    session.add_all(rows)
    session.flush()
    return rows
