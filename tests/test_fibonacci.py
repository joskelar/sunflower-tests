
import pytest
from sunflower.fibonacci import fibonacci


#@pytest.mark.parametrize(
#    "rank, expected",
#    [(0, 0), (1, 1), (2, 1), (3, 2), (4, 3), (5, 5),
#    (6, 8), (10, 55), (20, 6765), (50, 12586269025),  (100, 354224848179261915075),
#    ])
#def test_fibonacci_known_values(rank, expected):
#    assert fibonacci(rank) == expected

#@pytest.mark.parametrize("n", range(2, 101))
#def test_fibonacci_recurrence(n):
#    assert fibonacci(n) == fibonacci(n - 1) + fibonacci(n - 2)




# Test known Fibonacci values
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


# Test the mathematical recurrence property
@pytest.mark.parametrize("n", range(2, 101))
def test_fibonacci_recurrence(n):
    assert fibonacci(n) == fibonacci(n - 1) + fibonacci(n - 2)


# Test invalid input values
@pytest.mark.parametrize(
    "rank",
    [-1, -10, "-3", "", "hello", "3.5"]
)
def test_fibonacci_invalid_values(rank):
    with pytest.raises(ValueError):
        fibonacci(rank)


# Test invalid input types
@pytest.mark.parametrize(
    "rank",
    [3.9, -0.5, 3.0, True, False, None, [], {}]
)
def test_fibonacci_invalid_types(rank):
    with pytest.raises(TypeError):
        fibonacci(rank)


# Test valid string inputs
@pytest.mark.parametrize(
    "rank, expected",
    [
        ("0", 0),
        ("5", 5),
        ("10", 55),
        ("100", 354224848179261915075),
    ]
)
def test_fibonacci_string_inputs(rank, expected):
    assert fibonacci(rank) == expected
