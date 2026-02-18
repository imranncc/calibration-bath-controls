from math import exp, expm1, isfinite


def place(p, q, dt=.25, tau=4):
    """Assign real poles using the pre-update integral convention."""
    if not 0 < p < 1 or not 0 < q < 1 or not all(isfinite(x) and x>0 for x in (dt,tau)):
        raise ValueError("positive times and strictly interior poles required")
    b = -expm1(-dt/tau)
    kp = (1 + exp(-dt/tau) - p - q)/b
    if kp < 0:
        raise ValueError("negative proportional gain required")
    return kp, (1-p)*(1-q)/(dt*b)
