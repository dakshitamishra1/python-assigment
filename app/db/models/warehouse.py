from typing import TYPE_CHECKING
from uuid import UUID
from uuid import uuid4

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.db.models.delivery_run import DeliveryRun


class Warehouse(SQLModel, table=True):
    __tablename__ = "warehouses"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    run_id: UUID = Field(foreign_key="delivery_runs.id", index=True)
    warehouse_code: str = Field(index=True)
    x: float
    y: float

    run: "DeliveryRun" = Relationship(back_populates="warehouses")
