import unittest
from feedback import simulate


class Feedback(unittest.TestCase):
    def test_clock_and_offset(self):
        p = list(simulate([.6] * 200, kp=1, ki=0))
        pi = list(simulate([.6] * 200, kp=1))
        self.assertEqual(pi[0].power, .6)
        self.assertEqual(pi[1].measured, pi[0].level)
        self.assertAlmostEqual(p[-1].level, .3, places=6)
        self.assertAlmostEqual(pi[-1].level, .6, places=4)

    def test_rails(self):
        rows = list(simulate([2, -2]))
        self.assertEqual([r.power for r in rows], [1, 0])
