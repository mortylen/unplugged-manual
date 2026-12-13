"""Daily export files: one CSV file per calendar day, named meters_YYYY-MM-DD.csv."""
import csv
from itertools import groupby
from pathlib import Path

FORMATTERS = {
    "time": lambda reading: reading["time"].isoformat(timespec="minutes"),
    "meter": lambda reading: reading["meter"],
    "kwh": lambda reading: f"{reading['kwh']:.3f}",
}


def write_daily_files(readings, output_dir, columns, delimiter):
    """Write readings grouped by day and return the written paths.

    Expects readings sorted by time. An existing file for the same day is overwritten.
    """
    unknown = [column for column in columns if column not in FORMATTERS]
    if unknown:
        raise ValueError(f"unknown column(s) in columns: {', '.join(unknown)}")
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    written = []
    for day, rows in groupby(readings, key=lambda reading: reading["time"].date()):
        path = folder / f"meters_{day.isoformat()}.csv"
        with path.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, delimiter=delimiter)
            writer.writerow(columns)
            writer.writerows([FORMATTERS[column](reading) for column in columns] for reading in rows)
        written.append(path)
    return written
