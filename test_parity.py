import unittest
from examples.parity import compare_trace
from feedback import simulate


class Parity(unittest.TestCase):
    def test_hidden_state_and_length(self):
        rows = [list(r) for r in simulate([1.6]*80+[.4]*160)]
        self.assertEqual(compare_trace(rows, 0, False), 0)
        rows[79][4] += .01
        with self.assertRaisesRegex(ValueError, "sample 80 integral"):
            compare_trace(rows, 0, False)
        with self.assertRaises(ValueError):
            compare_trace(rows[:-1], 0, False)
