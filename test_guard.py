import unittest
from feedback import simulate
from guard import conditional


class Windup(unittest.TestCase):
    def test_direction(self):
        for rail, outward in [(1, 1), (0, -1)]:
            self.assertFalse(conditional(rail, outward))
            self.assertTrue(conditional(rail, -outward))

    def test_release(self):
        reference = [1.6] * 80 + [.4] * 40
        plain = list(simulate(reference))
        held = list(simulate(reference, allow=conditional))
        self.assertEqual(plain[80].power, 1)
        self.assertEqual(held[80].power, 0)
        self.assertLess(abs(held[-1].level - .4), .08)
