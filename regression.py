"""Identify the sampled recurrence y_next = a*y + b*u."""
from math import fsum, isfinite, log
from typing import NamedTuple


class Model(NamedTuple):
    tau: float
    gain: float
    rms: float


def fit(power, levels, dt):
    if not isfinite(dt) or dt <= 0 or len(levels) != len(power) or len(power) < 2:
        raise ValueError("align at least two end samples")
    if not all(isfinite(x) and 0 <= x <= 1 for x in [*power, *levels]):
        raise ValueError("normalized data required")
    lag = [0., *levels[:-1]]

    def dot(x, y):
        return fsum(a*b for a, b in zip(x, y))

    xx, xu, uu = dot(lag, lag), dot(lag, power), dot(power, power)
    det = xx*uu - xu*xu
    if det <= 1e-8 * xx*uu:
        raise ValueError("insufficient independent excitation")
    xy, uy = dot(lag, levels), dot(power, levels)
    a, b = (xy*uu - uy*xu)/det, (uy*xx - xy*xu)/det
    if not 0 < a < 1 or b <= 0:
        raise ValueError("expected a decaying lag and positive gain")
    residual = [y-a*x-b*u for x, u, y in zip(lag, power, levels)]
    return Model(-dt/log(a), b/(1-a), (dot(residual, residual)/len(levels))**.5)
