import unittest
from validation import holdout
from probe import sense


class Holdout(unittest.TestCase):
    def test_drift(self):
        u = [1, 0, .5, 1] * 10
        y = list(sense(u, .5, 3))
        fit, clean = holdout(u, y, .5, 20)
        other, shifted = holdout(u, y[:20]+[v+.15 for v in y[20:]], .5, 20)
        self.assertEqual(fit, other)
        self.assertLess(clean, 1e-10)
        self.assertAlmostEqual(shifted, .15)
