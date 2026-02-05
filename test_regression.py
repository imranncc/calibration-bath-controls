import unittest
from regression import fit
from probe import sense


class Regression(unittest.TestCase):
    def test_gain_and_rank(self):
        u = [1, 0, .2, .7, .8, .1, .3]
        model = fit(u, [.8*y for y in sense(u, .5, 3)], .5)
        for actual, expected in zip(model, (3, .8, 0)):
            self.assertAlmostEqual(actual, expected, places=10)
        for power in ([0, 0], [1e-6, 1]):
            with self.assertRaises(ValueError):
                fit(power, [1e-6, 1], .5)
