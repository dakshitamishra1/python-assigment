from app.schemas.delivery import Coordinate


def calculate_distance(start: Coordinate, end: Coordinate) -> float:
    """Return Euclidean distance between two coordinates."""
    x1, y1 = start
    x2, y2 = end
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
