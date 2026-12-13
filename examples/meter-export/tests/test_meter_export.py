import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from meter_export.cli import main
from meter_export.config import DEFAULTS, load_config

HEADER = "time;meter;value;unit\n"


class MeterExportTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / "data").mkdir()
        self.config = self.root / "config.json"
        self.settings = {"input_dir": str(self.root / "data"), "output_dir": str(self.root / "out")}

    def logger(self, name, rows):
        (self.root / "data" / name).write_text(HEADER + rows, encoding="utf-8")

    def run_export(self, **settings):
        self.config.write_text(json.dumps({**self.settings, **settings}), encoding="utf-8")
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = main(["--config", str(self.config)])
        return code, stdout.getvalue() + stderr.getvalue()

    def day_file(self, day):
        return (self.root / "out" / f"meters_{day}.csv").read_text(encoding="utf-8").splitlines()

    def test_units_are_converted_to_kwh(self):
        self.logger("a.csv", "2026-03-01T10:00;M1;1250;Wh\n2026-03-01T11:00;M1;1.1;kWh\n")
        code, output = self.run_export()
        self.assertEqual(code, 0, output)
        self.assertEqual(self.day_file("2026-03-01")[1:], ["2026-03-01T10:00;M1;1.250", "2026-03-01T11:00;M1;1.100"])
        self.assertIn("2026-03-01 M1: 2.350 kWh", output)

    def test_rows_from_all_files_are_sorted_by_time_and_split_by_day(self):
        # Two meters over two days: a sort that is not time-first would overwrite a day file.
        self.logger("a.csv", "2026-03-01T10:15;M1;1;kWh\n2026-03-01T10:10;M1;2;kWh\n2026-03-02T08:00;M1;3;kWh\n")
        self.logger("b.csv", "2026-03-01T09:00;M2;4;kWh\n2026-03-02T07:30;M2;5;kWh\n")
        code, output = self.run_export()
        self.assertEqual(code, 0, output)
        self.assertEqual(self.day_file("2026-03-01"), [
            "time;meter;kwh", "2026-03-01T09:00;M2;4.000", "2026-03-01T10:10;M1;2.000", "2026-03-01T10:15;M1;1.000",
        ])
        self.assertEqual(self.day_file("2026-03-02"), [
            "time;meter;kwh", "2026-03-02T07:30;M2;5.000", "2026-03-02T08:00;M1;3.000",
        ])

    def test_unknown_unit_stops_the_import_with_its_location(self):
        self.logger("a.csv", "2026-03-01T10:00;M1;1;kWh\n2026-03-01T11:00;M1;1.5;MWh\n")
        code, output = self.run_export()
        self.assertEqual(code, 1)
        self.assertIn("Import stopped: a.csv:3: unknown unit 'MWh'", output)
        self.assertFalse((self.root / "out").exists())

    def test_malformed_rows_stop_the_import_with_their_file_line(self):
        for name, content in [
            ("comma.csv", HEADER + "\n2026-03-01T10:00;M1;1,5;kWh\n"),
            ("columns.csv", "time;value;unit\n2026-03-01T10:00;1;kWh\n"),
        ]:
            with self.subTest(name=name):
                for old in (self.root / "data").glob("*.csv"):
                    old.unlink()
                (self.root / "data" / name).write_text(content, encoding="utf-8")
                code, output = self.run_export()
                self.assertEqual(code, 1, output)
                line = 3 if name == "comma.csv" else 2
                self.assertIn(f"Import stopped: {name}:{line}: expected time;meter;value;unit", output)

    def test_columns_and_delimiter_follow_the_settings(self):
        self.logger("a.csv", "2026-03-01T10:00;M1;2;kWh\n")
        code, output = self.run_export(columns=["kwh", "meter"], delimiter=",")
        self.assertEqual(code, 0, output)
        self.assertEqual(self.day_file("2026-03-01"), ["kwh,meter", "2.000,M1"])
        code, output = self.run_export(columns=["kwh", "unit"])
        self.assertEqual(code, 2)
        self.assertIn("unknown column(s) in columns: unit", output)

    def test_missing_settings_file_means_defaults(self):
        self.assertEqual(load_config(self.root / "missing.json"), DEFAULTS)
        self.config.write_text('{"delimiter": ","}', encoding="utf-8")
        self.assertEqual(load_config(self.config), {**DEFAULTS, "delimiter": ","})


if __name__ == "__main__":
    unittest.main()
