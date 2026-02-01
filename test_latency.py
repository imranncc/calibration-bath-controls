import unittest
from feedback import simulate
from latency import delay


class Delay(unittest.TestCase):
    def test_alignment(self):
        sensor = delay(2)
        for _ in range(2):
            rows = list(simulate([.5] * 4, sensor=sensor))
            self.assertEqual([r.measured for r in rows], [0, 0, 0, rows[0].level])
        self.assertEqual(list(simulate([.5]*4, sensor=delay(0))), list(simulate([.5]*4)))

    def test_fractional(self):
        with self.assertRaises(ValueError):
            delay(.5)
