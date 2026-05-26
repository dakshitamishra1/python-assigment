from collections.abc import Mapping
from typing import Protocol

from app.schemas.delivery import Coordinate
from app.services.distance_service import calculate_distance


class AssignableAgent(Protocol):
    code: str
    current_location: Coordinate


def find_nearest_agent(
    agents: Mapping[str, AssignableAgent], warehouse_location: Coordinate
) -> AssignableAgent:
    if not agents:
        raise ValueError("at least one delivery agent is required")

    return min(
        agents.values(),
        key=lambda agent: (
            calculate_distance(agent.current_location, warehouse_location),
            agent.code,
        ),
    )
