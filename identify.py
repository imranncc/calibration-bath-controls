from math import isfinite, log1p


def estimate(start, end, power, seconds):
    """Estimate a single lag from a noise-free partial step."""
    if not all(map(isfinite, (start, end, power, seconds))):
        raise ValueError("finite observations required")
    if seconds <= 0 or start == power or not 0 <= min(start, end, power) <= max(start, end, power) <= 1:
        raise ValueError("invalid step")
    fraction = (end - start) / (power - start)
    if not 0 < fraction < 1:
        raise ValueError("need partial progress toward equilibrium")
    return -seconds / log1p(-fraction)
