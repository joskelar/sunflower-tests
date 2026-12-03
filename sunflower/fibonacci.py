import sys
import typing

def fibonacci_original(rank):
    rank = int(rank)
    if not rank in range(6):
        raise ValueError("fibonacci only works for positive values up to 5")

    values = [0, 1, 1, 2, 3, 5]
    return values[rank]


def fibonacci(rank):
    rank = int(rank)

    if rank < 0:
        raise ValueError("rank must be non-negative")

    a = 0
    b = 1

    for _ in range(rank):
        a, b = b, a + b

    return a
