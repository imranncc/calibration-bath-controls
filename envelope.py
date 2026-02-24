from itertools import product
from feedback import simulate
from metrics import score
from sensing import combined
from guard import conditional
from dwell import confirmed
from tuning import place


def stress(gains, tau, ticks, lag, dt=.25):
    """Hold the reference fixed and vary the real plant and sensor."""
    kp, ki = gains
    if dt not in (.125, .25, .5):
        raise ValueError("clock must divide 60 seconds")
    sensor = combined(ticks, dt, lag)
    rows = simulate([.4]*int(60/dt), kp=kp, ki=ki, tau=tau, dt=dt,
                    sensor=sensor, allow=conditional)
    y = [r.level for r in rows]
    area, peak, _ = score(y,.4,dt)
    return area, peak, confirmed(y,.4,dt)


def grid():
    for name, gains in [('PI',(1.2,.4)), ('placed',place(.88,.94))]:
        for tau, ticks, lag in product((2,4,7), (0,4,12), (0,1)):
            yield name, tau, ticks, lag, *stress(gains,tau,ticks,lag)
