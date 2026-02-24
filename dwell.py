from math import isfinite
from metrics import score


def confirmed(samples, target, dt, minimum=4, band=.02):
    """Require minimum seconds between first in-band endpoint and final endpoint."""
    if not isfinite(minimum) or minimum < 0:
        raise ValueError("invalid duration")
    values = list(samples)
    _, _, entry = score(values, target, dt, band)
    if entry is None or len(values)*dt-entry < minimum:
        return None
    return entry
