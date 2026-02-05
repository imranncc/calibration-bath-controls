import unittest
from tangent import mismatch, radius


class Tangent(unittest.TestCase):
    def test_boundary(self):
        r = radius(.5)
        self.assertTrue(0 < r < .5)
        for step, passes in [(r, True), (r+.01, False)]:
            errors = [abs(x-y) for x, y in (mismatch(.5, .5+s*step, 20) for s in (-1, 1))]
            self.assertEqual(max(errors) <= .005, passes)
        self.assertAlmostEqual(*mismatch(.5, .9, 10, loss=0))
