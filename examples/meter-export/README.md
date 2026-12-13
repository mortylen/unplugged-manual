# Meter export (example)

A small command-line application that serves as the example for Unplugged Manual. It reads raw meter logger files, converts the values to kWh and writes one CSV file per day.

**The point of the example is its [developer manual](docs/DEVELOPER.md):** what a manual written with Unplugged Manual looks like for a real, if small, codebase. The [notes](docs/NOTES.md) show one open question recorded while the manual was written.

## Quick start

You need Python 3.9 or newer; only the standard library is used. In this folder:

```sh
python -B -m meter_export
```

Expected output:

```text
Written: out/meters_2026-03-01.csv
Written: out/meters_2026-03-02.csv
2026-03-01 M1: 2.350 kWh
2026-03-01 M2: 2.400 kWh
2026-03-02 M1: 0.900 kWh
2026-03-02 M2: 0.800 kWh
```

On Windows the paths are printed with backslashes. Run the tests with `python -B -m unittest -v`.

Check the manual with the checker from the repository root:

```sh
python tools/check_manual.py examples/meter-export
```
