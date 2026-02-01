from collections import deque


def delay(ticks):
    """Return a causal sensor with a cold history for each run."""
    if type(ticks) is not int or ticks < 0:
        raise ValueError("delay requires a nonnegative integer")

    def observe(states):
        history = deque([0.] * ticks)
        for level in states:
            history.append(level)
            yield history.popleft()

    return observe
