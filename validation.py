from math import expm1
from regression import fit


def holdout(power, levels, dt, cut):
    """Fit the prefix and roll forward from just one observed boundary state."""
    if len(power) != len(levels) or not 2 <= cut < len(power):
        raise ValueError("need training and validation data")
    model = fit(power[:cut], levels[:cut], dt)
    y = levels[cut-1]
    fraction = -expm1(-dt/model.tau)
    errors = []
    for u, observed in zip(power[cut:], levels[cut:]):
        if not 0 <= u <= 1 or not 0 <= observed <= 1:
            raise ValueError("invalid validation sample")
        y += fraction * (model.gain*u-y)
        errors.append(observed-y)
    return model, (sum(e*e for e in errors)/len(errors))**.5
