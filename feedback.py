from math import isfinite
from typing import NamedTuple
from bath import advance


class Sample(NamedTuple):
    time: float
    measured: float
    power: float
    level: float
    integral: float


def simulate(targets, *, kp=1.2, ki=.4, dt=.25, tau=4,
             sensor=iter, allow=lambda raw, error: True):
    """Use the previous level for feedback and report the end of each hold."""
    if not all(isfinite(x) and x >= 0 for x in (kp, ki)):
        raise ValueError("gains must be finite and nonnegative")
    level = integral = 0.0

    def states():
        while True:
            yield level

    observations = iter(sensor(states()))
    for index, target in enumerate(targets, 1):
        measured = next(observations)
        if not isfinite(target) or not 0 <= measured <= 1:
            raise ValueError("check reference and sensor")
        error = target - measured
        raw = kp * error + integral
        if allow(raw, error):
            integral += ki * dt * error
        if not all(map(isfinite, (integral, raw))):
            raise ValueError("controller overflow")
        power = min(1, max(0, raw))
        level = advance(level, power, dt, tau)
        yield Sample(index * dt, measured, power, level, integral)
