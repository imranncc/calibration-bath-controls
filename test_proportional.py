import unittest
from proportional import predict
from feedback import simulate


class Proportional(unittest.TestCase):
    def test_error_ratio(self):
        pole, y = predict(2, .3)
        a, b = simulate([.3]*2, kp=2, ki=0)
        self.assertAlmostEqual((b.level-y)/(a.level-y), pole)
        self.assertAlmostEqual(y, .2)
        self.assertLess(predict(40, .3)[0], -1)
