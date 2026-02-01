def conditional(raw, error):
    """Freeze only when integration would push farther into a rail."""
    return not ((raw >= 1 and error > 0) or (raw <= 0 and error < 0))
