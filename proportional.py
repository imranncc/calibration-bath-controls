from math import exp, expm1, isfinite


def predict(kp, target, dt=.25, tau=4):
    """Unclipped P pole and candidate equilibrium for a unit gain bath."""
    if not all(map(isfinite, (kp, target, dt, tau))) or min(dt,tau)<=0 or kp<0:
        raise ValueError("invalid gain or time")
    return exp(-dt/tau) + kp*expm1(-dt/tau), target*kp/(1+kp)
