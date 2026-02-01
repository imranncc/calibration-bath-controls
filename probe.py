from bath import advance


def sense(levels, dt, lag):
    """Filter a sequence of held samples from an initially cold probe."""
    reading = 0.0
    for level in levels:
        reading = advance(reading, level, dt, lag)
        yield reading
