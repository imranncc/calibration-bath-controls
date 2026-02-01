import unittest
from metrics import score


class Metrics(unittest.TestCase):
    def test_reentry(self):
        self.assertEqual(score([.25, .5, .75, .5], .5, 2), (1, .25, 8))
        self.assertEqual(score([.5, .75, .5], .5, 2), (.5, .25, 6))
        self.assertEqual(score([.25], .5, 2), (.5, 0, None))
        self.assertEqual(score([.625], .5, 2, .125)[2], 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            score([], 1, 1)
