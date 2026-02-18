import unittest
from tradeoff import responses


class Tradeoff(unittest.TestCase):
    def test_price_of_tracking(self):
        p, pi, placed = responses()
        self.assertIsNone(p[3])
        self.assertLess(placed[1], pi[1])
        self.assertLess(pi[1], p[1])
        self.assertLess(p[4], pi[4])
        self.assertGreater(pi[2], 0)
