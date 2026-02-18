from math import expm1, isfinite


def margins(kp, ki, dt=.25, tau=4):
    """Jury conditions for the real monic second-order characteristic."""
    if not all(map(isfinite, (kp, ki, dt, tau))) or min(dt,tau)<=0:
        raise ValueError("invalid dynamics")
    b = -expm1(-dt/tau)
    return b*dt*ki, 4-2*b*(1+kp)+b*dt*ki, b*(1+kp-dt*ki)


def classify(*args):
    margin = min(margins(*args))
    if abs(margin) <= 1e-10:
        return "boundary"
    return "inside" if margin>0 else "outside"
