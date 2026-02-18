from math import isfinite


def coefficients(kp, ki, dt, *, backward):
    """Return coefficients on current and previous error for delta power."""
    if not all(map(isfinite, (kp, ki, dt))) or dt<=0 or min(kp,ki)<0:
        raise ValueError("invalid gain or clock")
    if backward:
        return kp+ki*dt, -kp
    return kp, ki*dt-kp


def retime(pair, old, new, *, backward):
    if not isfinite(old) or old<=0:
        raise ValueError("invalid original clock")
    a, b = pair
    return coefficients(-b if backward else a, (a+b)/old, new, backward=backward)
