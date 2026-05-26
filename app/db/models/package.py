from typing import TYPE_CHECKING
from uuid import UUID
from uuid import uuid4

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.db.models.delivery_run import DeliveryRun


class Package(SQLModel, table=True):
    __tablename__ = "packages"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    run_id: UUID = Field(foreign_key="delivery_runs.id", index=True)
    package_code: str = Field(index=True)
    warehouse_code: str = Field(index=True)
    destination_x: float
    destination_y: float
    assigned_agent_code: str = Field(index=True)
    delivery_distance: float
    delivered: bool = True

    run: "DeliveryRun" = Relationship(back_populates="packages")
