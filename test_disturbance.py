import unittest
from disturbance import drift


class Calibration(unittest.TestCase):
    def test_hidden_error(self):
        rows = drift(.1)
        self.assertAlmostEqual(rows[239].level, .4, places=5)
        self.assertAlmostEqual(rows[240].measured-rows[239].level, .1)
        self.assertAlmostEqual(rows[-1].measured, .4, places=5)
        self.assertAlmostEqual(rows[-1].level, .3, places=5)
