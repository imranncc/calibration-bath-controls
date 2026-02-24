import unittest
from sensing import combined
from latency import delay
from probe import sense


class Sensing(unittest.TestCase):
    def test_bypass(self):
        x = [1, .5, 0, 1]
        self.assertEqual(list(combined(2,.25,0)(x)), list(delay(2)(x)))
        y = list(sense(x,.25,1))
        self.assertEqual(list(combined(0,.25,1)(x)), y)
        self.assertEqual(list(combined(2,.25,1)(x)), [0,0]+y[:2])
