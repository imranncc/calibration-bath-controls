import csv
import sys
from sweep import compare


def report(stream):
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["delay_s", "policy", "iae_s", "peak_excess", "settled_s"])
    for lag, policy, area, peak, settled in compare():
        writer.writerow([lag, policy, round(area, 4), round(peak, 4),
                         "unsettled" if settled is None else settled])


if __name__ == "__main__":
    report(sys.stdout)
