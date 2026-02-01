from bath import advance
from identify import estimate
from probe import sense


def baseline():
    levels = []
    level = 0
    for _ in range(4):
        level = advance(level, 1, 1, 4)
        levels.append(level)
    filtered = list(sense(levels, 1, 2))
    return tuple(estimate(0, trace[-1], 1, 4) for trace in (levels, filtered))


if __name__ == "__main__":
    print("Direct and apparent lag (s): %.3f %.3f" % baseline())
