from dataclasses import dataclass

from app.schemas.delivery import Coordinate, DeliveryInput
from app.services.assignment_service import find_nearest_agent
from app.services.distance_service import calculate_distance


@dataclass
class AgentState:
    code: str
    start_location: Coordinate
    current_location: Coordinate
    packages_delivered: int = 0
    total_distance: float = 0.0

    @property
    def efficiency(self) -> float | None:
        if self.packages_delivered == 0:
            return None
        return self.total_distance / self.packages_delivered


@dataclass
class PackageDeliveryResult:
    package_id: str
    warehouse: str
    destination: Coordinate
    assigned_agent: str
    distance_to_warehouse: float
    distance_to_destination: float

    @property
    def total_distance(self) -> float:
        return self.distance_to_warehouse + self.distance_to_destination


@dataclass
class SimulationResult:
    agents: dict[str, AgentState]
    packages: list[PackageDeliveryResult]


def create_agent_states(delivery_input: DeliveryInput) -> dict[str, AgentState]:
    return {
        agent_code: AgentState(
            code=agent_code,
            start_location=location,
            current_location=location,
        )
        for agent_code, location in delivery_input.agents.items()
    }


def run_simulation(delivery_input: DeliveryInput) -> SimulationResult:
    agents = create_agent_states(delivery_input)
    delivered_packages: list[PackageDeliveryResult] = []

    for package in delivery_input.packages:
        warehouse_location = delivery_input.warehouses[package.warehouse]
        agent = find_nearest_agent(agents, warehouse_location)

        distance_to_warehouse = calculate_distance(
            agent.current_location, warehouse_location
        )
        distance_to_destination = calculate_distance(
            warehouse_location, package.destination
        )
        delivery_distance = distance_to_warehouse + distance_to_destination

        agent.total_distance += delivery_distance
        agent.packages_delivered += 1
        agent.current_location = package.destination

        delivered_packages.append(
            PackageDeliveryResult(
                package_id=package.id,
                warehouse=package.warehouse,
                destination=package.destination,
                assigned_agent=agent.code,
                distance_to_warehouse=distance_to_warehouse,
                distance_to_destination=distance_to_destination,
            )
        )

    return SimulationResult(agents=agents, packages=delivered_packages)
