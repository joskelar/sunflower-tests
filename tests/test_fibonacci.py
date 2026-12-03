
import pytest
from sunflower.fibonacci import fibonacci


@pytest.mark.parametrize(
    "rank, expected",
    [
        (0, 0),
        (1, 1),
        (2, 1),
        (3, 2),
        (4, 3),
        (5, 5),
        (6, 8),
        (10, 55),
        (20, 6765),
        (50, 12586269025),
        (100, 354224848179261915075),
    ]
)
def test_fibonacci_known_values(rank, expected):
    assert fibonacci(rank) == expected


@pytest.mark.parametrize("n", range(2, 101))
def test_fibonacci_recurrence(n):
    assert fibonacci(n) == fibonacci(n - 1) + fibonacci(n - 2)
