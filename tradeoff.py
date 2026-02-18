from feedback import simulate
from metrics import score
from tuning import place


def responses():
    """Track a reachable reference from cold for 60 seconds."""
    for label, (kp, ki) in [('P', (1.2, 0)), ('PI', (1.2, .4)), ('placed', place(.88,.94))]:
        rows = list(simulate([.4]*240, kp=kp, ki=ki))
        effort = sum(r.power*.25 for r in rows)
        yield label, *score([r.level for r in rows], .4, .25), effort
