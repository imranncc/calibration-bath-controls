import unittest
from deadtime import infer
from probe import sense


class Deadtime(unittest.TestCase):
    def test_delayed_input(self):
        u = [1, 0, .3, .4, 1, 1, 0, 0, .8]*8
        y = list(sense([0, 0]+u[:-2], .5, 3))
        error, ticks, model = infer(u, y, .5, 45, 5)
        self.assertEqual(ticks, 2)
        self.assertLess(error, 1e-10)
        self.assertAlmostEqual(model.tau, 3)
        with self.assertRaises(ValueError):
            infer([0]*72, [0]*72, .5, 45, 5)
