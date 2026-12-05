import math
import pytest
from cli_calc.calculator import calc


@pytest.mark.parametrize(
    "operation, operands, expected",
    [
        # --- add ---
        ("add", [5, 3], 8),
        ("add", [15.5, 2.7], 18.2),
        ("add", [-2, -3], -5),
        # --- subtract ---
        ("subtract", [10, 4], 6),
        ("subtract", [100, 25], 75),
        ("subtract", [4, 10], -6),
        # --- multiply ---
        ("multiply", [7, 6], 42),
        ("multiply", [2.5, 4], 10),
        ("multiply", [-3, -4], 12),
        # --- divide ---
        ("divide", [15, 3], 5.0),
        ("divide", [22, 7], 22 / 7),
        ("divide", [-10, 2], -5.0),
        # --- power ---
        ("power", [2, 8], 256),
        ("power", [3, 4], 81),
        ("power", [-2, 3], -8),
        ("power", [2, 0], 1),
        # --- sqrt ---
        ("sqrt", [16], 4.0),
        ("sqrt", [10], math.sqrt(10)),
        ("sqrt", [0], 0.0),
        ("sqrt", [2.25], 1.5),
    ],
)
def test_happy_path(operation, operands, expected):
    assert calc(operation, operands) == pytest.approx(expected)
