import sys
import typing

def fibonacci_original(rank):
    rank = int(rank)
    if not rank in range(6):
        raise ValueError("fibonacci only works for positive values up to 5")

    values = [0, 1, 1, 2, 3, 5]
    return values[rank]


def fibonacci_new_prev(rank):
    rank = int(rank)

    if rank < 0:
        raise ValueError("rank must be non-negative")

    a = 0
    b = 1

    for _ in range(rank):
        a, b = b, a + b

    return a




def fibonacci(rank: int | str) -> int:
    """Return the Fibonacci number at a non-negative rank."""

    # Validate input type
    if isinstance(rank, bool) or not isinstance(rank, (int, str)):
        raise TypeError("rank must be an integer or an integer string")

    # Convert string inputs
    if isinstance(rank, str):
        rank = int(rank)

    # Validate input value
    if rank < 0:
        raise ValueError("rank must be non-negative")

    # Compute the Fibonacci number
    current, following = 0, 1

    for _ in range(rank):
        current, following = following, current + following

    return current
