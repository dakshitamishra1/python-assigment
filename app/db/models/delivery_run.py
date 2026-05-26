from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID
from uuid import uuid4

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.db.models.agent import Agent
    from app.db.models.package import Package
    from app.db.models.report import Report
    from app.db.models.warehouse import Warehouse


class DeliveryRun(SQLModel, table=True):
    __tablename__ = "delivery_runs"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    input_file: str | None = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    best_agent_id: str | None = None
    total_packages: int = 0

    warehouses: list["Warehouse"] = Relationship(back_populates="run")
    agents: list["Agent"] = Relationship(back_populates="run")
    packages: list["Package"] = Relationship(back_populates="run")
    reports: list["Report"] = Relationship(back_populates="run")
