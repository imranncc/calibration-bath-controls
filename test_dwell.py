import unittest
from dwell import confirmed
from metrics import score


class Dwell(unittest.TestCase):
    def test_short_tail(self):
        y = [0, 0, .4]
        self.assertEqual(score(y,.4,1)[2], 3)
        self.assertIsNone(confirmed(y,.4,1))
        self.assertIsNone(confirmed(y+[.4]*3,.4,1))
        self.assertEqual(confirmed(y+[.4]*4,.4,1), 3)
