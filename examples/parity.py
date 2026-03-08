"""Compare six native traces with the complete sampled Python state."""
import csv
import math
import sys
from pathlib import Path
from feedback import simulate
from latency import delay
from guard import conditional


def compare_trace(rows, ticks, guarded):
    options = {"allow": conditional} if guarded else {}
    expected = simulate([1.6]*80+[.4]*160, sensor=delay(ticks), **options)
    actual = list(rows)
    if len(actual) != 240:
        raise ValueError("expected 240 samples")
    worst = 0.
    for index, (row, sample) in enumerate(zip(actual, expected), 1):
        if len(row) != 5:
            raise ValueError("expected five columns")
        for field, value, reference in zip(sample._fields, row, sample):
            diff = abs(float(value)-reference)
            if not math.isfinite(diff) or diff > 1e-10:
                raise ValueError(f"sample {index} {field} differs by {diff}")
            worst = max(worst, diff)
    return worst


def compare_folder(folder):
    for ticks in (0, 4, 12):
        for guarded in (0, 1):
            path = Path(folder)/f"trace{ticks}{guarded}.csv"
            with path.open(newline="") as stream:
                yield path.name, compare_trace(csv.reader(stream), ticks, guarded)


if __name__ == "__main__":
    for name, error in compare_folder(sys.argv[1]):
        print(name, error)
