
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
    ]
)
def test_fibonacci(rank, expected):
    assert fibonacci(rank) == expected
