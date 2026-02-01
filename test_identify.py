import unittest
from math import log
from identify import estimate


class Fit(unittest.TestCase):
    def test_both_directions(self):
        for start, power in [(0, 1), (1, 0)]:
            self.assertAlmostEqual(estimate(start, .5, power, 3), 3 / log(2))

    def test_unidentifiable(self):
        for end in (.25, 0, 1):
            with self.assertRaises(ValueError):
                estimate(.25, end, 1, 3)
