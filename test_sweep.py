import unittest
from sweep import compare


class Sweep(unittest.TestCase):
    def test_fixed_duration(self):
        for dt in (.25, .5):
            rows = list(compare(dt, (0, int(3 / dt))))
            self.assertEqual([r[0] for r in rows], [0, 0, 3, 3])
            self.assertGreater(rows[0][2], 8)
            self.assertLess(rows[1][2], 3)
            self.assertGreater(rows[3][2], rows[1][2])

    def test_unsupported_grid(self):
        with self.assertRaises(ValueError):
            list(compare(.3))
