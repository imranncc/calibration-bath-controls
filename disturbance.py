from feedback import simulate


def biased(offset, start):
    """Step the probe calibration after start completed samples."""
    if type(start) is not int or start < 0 or not -1 <= offset <= 1:
        raise ValueError("invalid calibration event")

    def observe(states):
        for k, y in enumerate(states):
            yield min(1, max(0, y + (offset if k >= start else 0)))

    return observe


def drift(offset):
    return list(simulate([.4]*480, sensor=biased(offset, 240)))
