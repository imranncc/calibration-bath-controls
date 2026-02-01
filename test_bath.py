import math
import unittest
from bath import advance


class Bath(unittest.TestCase):
    def test_coarse_hold(self):
        self.assertAlmostEqual(advance(0, 1, 6, 2), 1 - math.exp(-3), places=12)
        self.assertAlmostEqual(advance(1, 0, 2, 2), math.exp(-1), places=12)

    def test_limits(self):
        for u in (-1, 1.01, math.nan):
            with self.assertRaises(ValueError):
                advance(0, u, 1, 1)
        with self.assertRaises(ValueError):
            advance(0, 1, 0, 1)
