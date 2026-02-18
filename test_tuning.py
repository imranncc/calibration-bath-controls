import unittest
from tuning import place
from feedback import simulate


class Placement(unittest.TestCase):
    def test_output_recurrence(self):
        kp, ki = place(.88, .94)
        rows = list(simulate([.2]*20, kp=kp, ki=ki))
        e = [.2-r.level for r in rows]
        for x, y, z in zip(e, e[1:], e[2:]):
            self.assertAlmostEqual(z, (.88+.94)*y-.88*.94*x, places=12)
        with self.assertRaises(ValueError):
            place(.99, .99)
