from math import expm1, isfinite
from losses import equilibrium, nonlinear


def mismatch(base, power, seconds, loss=.8, tau=4):
    """Compare endpoint levels for a step from the base equilibrium."""
    start = equilibrium(base, loss)
    exact = nonlinear(start, power, seconds, loss, tau)
    slope = 1 + 2 * loss * start
    local = start + (power - base) * -expm1(-slope * seconds / tau) / slope
    return exact, local


def radius(base, tolerance=.005):
    """Largest passing symmetric increment on a one-percent power grid."""
    if not isfinite(tolerance) or tolerance < 0:
        raise ValueError("invalid tolerance")
    equilibrium(base, .8)
    result = 0
    for i in range(1, 51):
        step = i / 100
        if min(base, 1 - base) + 1e-14 < step:
            break
        for sign in (-1, 1):
            exact, local = mismatch(base, min(1, max(0, base + sign*step)), 20)
            if abs(exact - local) > tolerance:
                return result
        result = step
    return result
