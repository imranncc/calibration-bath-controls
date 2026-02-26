import unittest
from examples.limits import crossing


class Crossing(unittest.TestCase):
    def test_bracket_and_absence(self):
        for dt in (.5,.25,.125):
            left, right = crossing((1.2,.4),dt)
            self.assertIsNotNone(left)
            self.assertIsNotNone(right)
            self.assertEqual(right[0]-left[0],dt)
            self.assertLessEqual(left[1],.1)
            self.assertGreater(right[1],.1)
        self.assertIsNone(crossing((1.2,.4),.25,1)[1])
