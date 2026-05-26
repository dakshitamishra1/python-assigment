from app.services.assignment_service import find_nearest_agent
from app.services.simulation_service import AgentState


def test_find_nearest_agent_uses_current_location() -> None:
    agents = {
        "A1": AgentState("A1", (0, 0), (100, 100)),
        "A2": AgentState("A2", (99, 99), (2, 0)),
    }

    agent = find_nearest_agent(agents, (0, 0))

    assert agent.code == "A2"


def test_find_nearest_agent_ties_by_agent_code() -> None:
    agents = {
        "A2": AgentState("A2", (1, 0), (1, 0)),
        "A1": AgentState("A1", (-1, 0), (-1, 0)),
    }

    agent = find_nearest_agent(agents, (0, 0))

    assert agent.code == "A1"
