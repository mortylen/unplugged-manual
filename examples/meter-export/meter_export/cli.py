"""Command line entry point: python -m meter_export [--config FILE]."""
import argparse
import sys

from .config import load_config
from .reader import InvalidRow, read_readings
from .summary import daily_totals
from .writer import write_daily_files


def main(argv=None):
    parser = argparse.ArgumentParser(prog="meter_export",
                                     description="Export meter readings to daily CSV files in kWh.")
    parser.add_argument("--config", default="config.json",
                        help="settings file (default: config.json in the working folder)")
    args = parser.parse_args(argv)

    config = load_config(args.config)
    try:
        readings = read_readings(config["input_dir"])
        written = write_daily_files(readings, config["output_dir"], config["columns"], config["delimiter"])
    except InvalidRow as error:
        print(f"Import stopped: {error}", file=sys.stderr)
        return 1
    except ValueError as error:
        print(f"Configuration error: {error}", file=sys.stderr)
        return 2

    for path in written:
        print(f"Written: {path}")
    for (day, meter), total in sorted(daily_totals(readings).items()):
        print(f"{day} {meter}: {total:.3f} kWh")
    return 0
