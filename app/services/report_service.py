from app.schemas.delivery import DeliveryInput
from app.services.simulation_service import AgentState, SimulationResult, run_simulation

ReportDict = dict[str, dict[str, float | int | None] | str | None]


def _round_metric(value: float) -> float:
    return round(value, 2)


def _build_agent_report(agent: AgentState) -> dict[str, float | int | None]:
    return {
        "packages_delivered": agent.packages_delivered,
        "total_distance": _round_metric(agent.total_distance),
        "efficiency": (
            None if agent.efficiency is None else _round_metric(agent.efficiency)
        ),
    }


def find_best_agent(agents: dict[str, AgentState]) -> str | None:
    delivered_agents = [
        agent for agent in agents.values() if agent.packages_delivered > 0
    ]
    if not delivered_agents:
        return None

    return min(
        delivered_agents,
        key=lambda agent: (agent.efficiency or float("inf"), agent.code),
    ).code


def build_report(simulation_result: SimulationResult) -> ReportDict:
    report: ReportDict = {
        agent_code: _build_agent_report(simulation_result.agents[agent_code])
        for agent_code in sorted(simulation_result.agents)
    }
    report["best_agent"] = find_best_agent(simulation_result.agents)
    return report


def generate_report(delivery_input: DeliveryInput) -> ReportDict:
    return build_report(run_simulation(delivery_input))
