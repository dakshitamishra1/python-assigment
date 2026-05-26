from typing import TYPE_CHECKING
from uuid import UUID
from uuid import uuid4

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.db.models.delivery_run import DeliveryRun


class Agent(SQLModel, table=True):
    __tablename__ = "agents"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    run_id: UUID = Field(foreign_key="delivery_runs.id", index=True)
    agent_code: str = Field(index=True)
    start_x: float
    start_y: float
    current_x: float
    current_y: float
    packages_delivered: int = 0
    total_distance: float = 0.0
    efficiency: float | None = None

    run: "DeliveryRun" = Relationship(back_populates="agents")
