from uuid import UUID

from sqlmodel import Session

from app.db.models.agent import Agent
from app.services.simulation_service import AgentState


def create_agent_rows(
    session: Session, run_id: UUID, agents: dict[str, AgentState]
) -> list[Agent]:
    rows = [
        Agent(
            run_id=run_id,
            agent_code=agent.code,
            start_x=agent.start_location[0],
            start_y=agent.start_location[1],
            current_x=agent.current_location[0],
            current_y=agent.current_location[1],
            packages_delivered=agent.packages_delivered,
            total_distance=agent.total_distance,
            efficiency=agent.efficiency,
        )
        for agent in agents.values()
    ]
    session.add_all(rows)
    session.flush()
    return rows
