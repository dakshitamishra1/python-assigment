from pydantic import BaseModel, ConfigDict


class AgentReport(BaseModel):
    packages_delivered: int
    total_distance: float
    efficiency: float | None


class ReportResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    best_agent: str | None
