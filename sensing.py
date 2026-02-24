from latency import delay
from probe import sense


def combined(ticks, dt, lag):
    """Filter available states, then transport the filtered observations."""
    transport = delay(ticks)

    def observe(states):
        return transport(states if lag == 0 else sense(states, dt, lag))

    return observe
