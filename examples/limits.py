"""Small reproducible counterexamples for review."""
from disturbance import drift
from envelope import grid, stress
from tangent import radius
from tradeoff import responses
from tuning import place


def crossing(gains, dt, ceiling=.1):
    """First sampled peak violation on the 0 to 4 second delay grid."""
    if dt not in (.125, .25, .5):
        raise ValueError("unsupported clock")
    previous = None
    for ticks in range(int(4/dt)+1):
        peak = stress(gains,4,ticks,0,dt)[1]
        if peak > ceiling:
            return previous, (ticks*dt,peak)
        previous = (ticks*dt,peak)
    return previous, None


def main():
    print("Symmetric step radius", radius(.5))
    print("Policy, IAE, peak, entry, effort")
    for row in responses():
        print(row)
    final = drift(.1)[-1]
    print("Reported and true level", final.measured, final.level)
    rows = list(grid())
    for name, gains in [('PI',(1.2,.4)), ('placed',place(.88,.94))]:
        subset = [r for r in rows if r[0]==name]
        print(name, "unconfirmed", sum(r[-1] is None for r in subset), "of", len(subset))
        print("Worst IAE case", max(subset,key=lambda r:r[4]))
        for dt in (.5,.25,.125):
            print("Clock, last pass, first miss", dt, *crossing(gains,dt))


if __name__ == '__main__':
    main()
