"""Tiny demo project for PR Shepherd's sandbox runs.

Deliberately small: one module, one test file. The Shepherd clones this
repo, runs `python3 -m pytest -q`, and reports the result.
"""


def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("division by zero")
    return a / b


def median(values):
    """Return the median of a non-empty sequence of numbers."""
    if not values:
        raise ValueError("median of empty sequence")
    ordered = sorted(values)
    n = len(ordered)
    mid = n // 2
    if n % 2:
        return ordered[mid]
    return (ordered[mid - 1] + ordered[mid]) / 2
