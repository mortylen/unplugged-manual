"""Console summary: total kWh per day and meter."""
from collections import defaultdict


def daily_totals(readings):
    totals = defaultdict(float)
    for reading in readings:
        totals[(reading["time"].date().isoformat(), reading["meter"])] += reading["kwh"]
    return dict(totals)
