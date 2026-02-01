"""Normalized temperature rise in a fictional calibration bath."""
from math import expm1, isfinite


def advance(level, power, dt, tau):
    """Hold power fixed for dt seconds. Both states use a unit scale."""
    if not all(map(isfinite, (level, power, dt, tau))):
        raise ValueError("finite inputs required")
    if not (0 <= level <= 1 and 0 <= power <= 1 and dt > 0 and tau > 0):
        raise ValueError("check normalized ranges and positive times")
    return level + (power - level) * -expm1(-dt / tau)
