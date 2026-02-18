import unittest
from velocity import coefficients, retime


class Velocity(unittest.TestCase):
    def test_resample(self):
        for backward in (False, True):
            pair = coefficients(1.5, .5, .25, backward=backward)
            new = retime(pair, .25, .125, backward=backward)
            self.assertEqual(sum(pair)/.125, 1)
            self.assertEqual(sum(new)/.125, .5)
            self.assertEqual(new, (1.5625, -1.5) if backward else (1.5, -1.4375))
