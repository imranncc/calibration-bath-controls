import unittest
from examples.baseline import baseline


class Baseline(unittest.TestCase):
    def test_probe_bias(self):
        direct, observed = baseline()
        self.assertAlmostEqual(direct, 4)
        self.assertGreater(observed, 6)
