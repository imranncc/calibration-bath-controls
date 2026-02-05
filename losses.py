"""Quadratic heat loss and local small-signal predictions."""
from math import exp, isfinite, sqrt


def equilibrium(power, loss):
    if not 0 <= power <= 1 or not isfinite(loss) or not 0 <= loss <= 10:
        raise ValueError("check power and loss")
    return 2 * power / (1 + sqrt(1 + 4 * loss * power))


def nonlinear(y, u, seconds, loss=.8, tau=4):
    """Exact held solution of tau*y' = u - y - loss*y**2."""
    if not 0 <= y <= 1 or not all(isfinite(t) and t > 0 for t in (tau, seconds)):
        raise ValueError("invalid level or time")
    steady = equilibrium(u, loss)
    rate = 1 + 2 * loss * steady
    decay = exp(-rate * seconds / tau)
    offset = y - steady
    return steady + offset * decay / (1 + loss * offset * (1 - decay) / rate)
