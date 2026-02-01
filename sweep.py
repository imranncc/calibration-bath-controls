from feedback import simulate
from guard import conditional
from latency import delay
from metrics import score


def compare(dt=.25, ticks=(0, 4, 12)):
    """Score 40 seconds after release from a 20 second overload."""
    if dt not in (.125, .25, .5, 1):
        raise ValueError("choose a supported clock")
    split = int(20 / dt)
    targets = [1.6] * split + [.4] * (2 * split)
    for lag in ticks:
        for policy in ("plain", "conditional"):
            options = {} if policy == "plain" else {"allow": conditional}
            trace = list(simulate(targets, sensor=delay(lag), dt=dt, **options))
            recovery = [s.level for s in trace[split:]]
            yield lag * dt, policy, *score(recovery, .4, dt)
