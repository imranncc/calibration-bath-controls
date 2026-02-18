import unittest
from stability import classify
from tuning import place


class Stability(unittest.TestCase):
    def test_neighbours(self):
        self.assertEqual(classify(*place(.88,.94)), "inside")
        self.assertEqual([classify(1, k) for k in (7.99, 8, 8.01)],
                         ["inside", "boundary", "outside"])
        self.assertEqual(classify(1, 0), "boundary")
        self.assertEqual(classify(40, .1), "outside")
