import pytest

from app.services.distance_service import calculate_distance


def test_calculate_distance_uses_euclidean_formula() -> None:
    assert calculate_distance((0, 0), (3, 4)) == pytest.approx(5.0)


def test_calculate_distance_supports_negative_coordinates() -> None:
    assert calculate_distance((-1, -1), (2, 3)) == pytest.approx(5.0)
