import csv
import io
import unittest
from examples.recovery import report
from sweep import compare


class Report(unittest.TestCase):
    def test_round_trip(self):
        stream = io.StringIO()
        report(stream)
        rows = list(csv.DictReader(stream.getvalue().splitlines()))
        self.assertEqual(len(rows), 6)
        for row, (lag, policy, area, peak, settled) in zip(rows, compare()):
            self.assertEqual((float(row["delay_s"]), row["policy"]), (lag, policy))
            self.assertAlmostEqual(float(row["iae_s"]), area, places=3)
            self.assertAlmostEqual(float(row["peak_excess"]), peak, places=3)
            self.assertEqual(row["settled_s"], str(settled) if settled else "unsettled")
