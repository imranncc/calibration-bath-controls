import unittest
from bath import advance
from losses import nonlinear, equilibrium


class Loss(unittest.TestCase):
    def test_no_loss_and_split(self):
        self.assertAlmostEqual(nonlinear(.7, .1, 2, 0), advance(.7, .1, 2, 4))
        y = nonlinear(.7, .1, 2)
        self.assertAlmostEqual(nonlinear(y, .1, 3), nonlinear(.7, .1, 5))
        self.assertAlmostEqual(nonlinear(0, .7, 100), .5)
        self.assertAlmostEqual(equilibrium(.7, .8), .5)
