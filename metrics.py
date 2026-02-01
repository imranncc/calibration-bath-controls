from math import isfinite


def score(samples, target, dt, band=.02):
    """Return absolute error area, peak excess and observed settling time."""
    values = list(samples)
    if not values or not all(map(isfinite, [target, dt, band] + values)):
        raise ValueError("need a finite trace")
    if dt <= 0 or band < 0:
        raise ValueError("invalid clock or band")
    errors = [abs(y - target) for y in values]
    last = max((i for i, e in enumerate(errors) if e > band), default=-1)
    settled = (last + 2) * dt if last + 1 < len(values) else None
    return sum(errors) * dt, max(0, max(values) - target), settled
