"""Reading raw logger files: one CSV file per logger with the columns time;meter;value;unit."""
import csv
from datetime import datetime
from pathlib import Path

from .units import UnknownUnit, to_kwh


class InvalidRow(ValueError):
    """A row that cannot be imported. The message names the file and line."""


def read_readings(input_dir):
    """Read every *.csv file in input_dir and return all readings sorted by time, then by meter."""
    readings = []
    for file in sorted(Path(input_dir).glob("*.csv")):
        with file.open(newline="", encoding="utf-8") as handle:
            rows = csv.DictReader(handle, delimiter=";")
            for row in rows:
                readings.append(parse_row(row, f"{file.name}:{rows.line_num}"))
    readings.sort(key=lambda reading: (reading["time"], reading["meter"]))
    return readings


def parse_row(row, where):
    try:
        time = datetime.fromisoformat(row["time"])
        meter = row["meter"]
        kwh = to_kwh(float(row["value"]), row["unit"])
    except UnknownUnit as error:
        raise InvalidRow(f"{where}: {error}") from None
    except (KeyError, TypeError, ValueError):
        raise InvalidRow(f"{where}: expected time;meter;value;unit") from None
    return {"time": time, "meter": meter, "kwh": kwh}
