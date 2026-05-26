from uuid import UUID

from sqlmodel import Session

from app.db.models.warehouse import Warehouse
from app.schemas.delivery import Coordinate


def create_warehouse_rows(
    session: Session, run_id: UUID, warehouses: dict[str, Coordinate]
) -> list[Warehouse]:
    rows = [
        Warehouse(
            run_id=run_id,
            warehouse_code=warehouse_code,
            x=location[0],
            y=location[1],
        )
        for warehouse_code, location in warehouses.items()
    ]
    session.add_all(rows)
    session.flush()
    return rows
