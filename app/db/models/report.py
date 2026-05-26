from datetime import datetime
from typing import TYPE_CHECKING
from uuid import UUID
from uuid import uuid4

from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from app.db.models.delivery_run import DeliveryRun


class Report(SQLModel, table=True):
    __tablename__ = "reports"

    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    run_id: UUID = Field(foreign_key="delivery_runs.id", index=True)
    report_json: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    run: "DeliveryRun" = Relationship(back_populates="reports")
