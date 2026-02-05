from math import isfinite
from validation import holdout


def infer(power, levels, dt, cut, maximum):
    """Rank integer input delays by validation error, rejecting ambiguous ties."""
    if type(maximum) is not int or not 0 <= maximum <= cut-2:
        raise ValueError("invalid lag search")
    scores = []
    for lag in range(maximum+1):
        shifted = [0.]*lag + list(power[:len(power)-lag])
        try:
            model, error = holdout(shifted, levels, dt, cut)
        except ValueError:
            continue
        if isfinite(error):
            scores.append((error, lag, model))
    scores.sort()
    if not scores or (len(scores)>1 and scores[1][0]-scores[0][0] < 1e-8):
        raise ValueError("delay unresolved")
    return scores[0]
