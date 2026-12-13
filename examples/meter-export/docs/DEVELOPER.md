# Meter export – developer manual

<!-- Unplugged Manual v1.0 -->

> **Example for Unplugged Manual** ([about this example](../README.md)). A small but complete application with a finished manual. The change on the card is an illustrative example, not a customer request.

- **Application and sources:** this folder is the whole application; there is no build step and no separate version number. Compare a deployed copy with these sources file by file. If `meter_export/units.py` or `meter_export/reader.py` differ, stop and check this manual against the deployed code first.
- **Scope:** command-line application for Python 3.9+, standard library only. The manual covers the whole application. How files arrive in `data/` and who collects the output is outside this repository.
- **Status:** the map and the flow are derived from the code. The card tests were verified by running on Python 3.11 on Windows on 2026-12-13. A run on a disconnected machine has not been tested.

## Functional map

<!-- unplugged:map -->

| Functional area | Responsibility | Implementation entry point |
|---|---|---|
| Reading logger files | Reads every `*.csv` file in the input folder; the first invalid row stops the whole run. | `meter_export/reader.py#read_readings` · [Reading and order](#reading-and-order) |
| Unit conversion | Converts each value to kWh; an unknown unit stops the run. | `KWH_PER_UNIT` · [Accept readings in MWh](#accept-readings-in-mwh) |
| Ordering | Sorts the readings from all files by time, then by meter. | `read_readings` (sort key) · [Reading and order](#reading-and-order) |
| Daily export files | Writes one file per day with the configured columns and delimiter. | `meter_export/writer.py#write_daily_files` · [Export files](#export-files) |
| Console summary | Prints the total kWh per day and meter. | `meter_export/summary.py#daily_totals` · [Flow](#flow-and-change-boundaries) |
| Settings | Merges the settings file over the built-in defaults. | `meter_export/config.py#load_config` · [Settings](#settings) |

[Changes without a card](#changes-without-a-card) · [Working offline](#working-offline)

**Gaps:** none inside the application.

## Flow and change boundaries

The command `python -B -m meter_export`, run in this folder, starts `meter_export/cli.py#main`:

```text
"config.json" → load_config → settings
data/*.csv → parse_row → to_kwh → sort in read_readings ─┬→ write_daily_files → "out/meters_YYYY-MM-DD.csv"
                                                         └→ daily_totals → console summary
```

Both outputs use the same converted and sorted readings. The summary does not depend on the order; the export files do.

| Decision | File and symbol | What it affects and what it does not |
|---|---|---|
| Accepted unit names and their factors | `meter_export/units.py#KWH_PER_UNIT` | Values in the files and in the summary. Unit names are case-sensitive. |
| Order of readings | `meter_export/reader.py#read_readings` | Row order in the files and **which rows end up in which file**. Not the summary totals. |
| Output columns and delimiter | `./config.json#columns`, `./config.json#delimiter` | Only the export files. Input files are always read with `;`. |
| Number format | `meter_export/writer.py#FORMATTERS` | Three decimals in the files. The summary formats its numbers separately in `meter_export/cli.py#main`. |

### Reading and order

`meter_export/reader.py#read_readings` reads all `*.csv` files in `input_dir` in file-name order, with the delimiter `;`, and expects the header `time;meter;value;unit`. `meter_export/reader.py#parse_row` converts each row. The first bad row stops the run before anything is written, with exit code 1. The location is the line in the file, where the header is line 1:

- `Import stopped: <file>:<line>: unknown unit '<unit>'` – the unit is not in `KWH_PER_UNIT`. Case matters: `mwh` is not `MWh`.
- `Import stopped: <file>:<line>: expected time;meter;value;unit` – a missing column, a time that is not ISO 8601 (`2026-03-01T10:15`), a value that is not a number, or a decimal comma.

Times are expected as local ISO 8601 times without an offset. An offset such as `+02:00` is not converted, and a mix of times with and without an offset stops the run with an unhandled Python error during sorting (derived from code).

**Known limitation (verified by running):** a file saved as UTF-8 **with a BOM** (Excel "CSV UTF-8", Windows PowerShell 5.1 `Set-Content -Encoding utf8`) fails on its first row with `expected time;meter;value;unit`, because the header is not recognized. See the [notes](NOTES.md).

All readings are then sorted by time, then by meter. **Do not change this sort key without the writer in mind:** `meter_export/writer.py#write_daily_files` groups *consecutive* readings by day. If the readings were sorted by meter first, the same day would appear twice, the second write would overwrite the first file and rows would be lost without any message. The console summary would still show correct totals, so only the files reveal it. The test `tests/test_meter_export.py#test_rows_from_all_files_are_sorted_by_time_and_split_by_day` uses two meters, two days and rows out of order, and fails on such a change (verified by running).

### Export files

`meter_export/writer.py#write_daily_files` writes one file `"meters_YYYY-MM-DD.csv"` per calendar day of the reading time into `output_dir`. The day is taken from the time as written, and the files show the time to the minute; seconds are dropped. The header lists the configured `columns`. The available columns are the keys of `meter_export/writer.py#FORMATTERS`: `time`, `meter` and `kwh`.

- An unknown column stops the run before anything is written, with exit code 2: `Configuration error: unknown column(s) in columns: <name>`.
- An existing file for the same day is overwritten without warning. Files for days that are not in the current input stay as they are. Nothing prevents `output_dir` from pointing to the input folder, where a day file could overwrite an input file with the same name.

**Adding a column:** add a key to `FORMATTERS` that computes the value from a reading, then list it in `./config.json#columns`. If the value is not in the reading yet (for example the original unit), add it in `meter_export/reader.py#parse_row` first. That is the extension point for new data.

### Settings

`meter_export/config.py#load_config` starts from `meter_export/config.py#DEFAULTS` and overrides the keys found in the settings file. The file is `"config.json"` in the **working folder**, or the path given with `--config`. The shipped `./config.json` is a sample with the same values as the defaults.

- **A missing settings file is not an error:** the defaults are used silently. Running the application from another folder therefore reads `data/` and writes `"out/"` relative to that folder.
- Unknown keys are ignored silently, so a typo such as `"delimeter"` leaves the default in place.
- The paths in the `Written:` lines of the output show which output folder was actually used.

## Changes without a card

1. **Find the closest result.** Search the code for the text you see: a column name (`kwh`), a message (`Import stopped`, `Configuration error`), the file name (`meters_`) or the summary line (`kWh`). The map row tells you whether the result belongs to the files, the summary or both.
2. **Is a setting or an input change enough?** Column order and selection, the output delimiter and the input and output folders are settings in `./config.json`. The number of decimals, the naming of the day files, the input delimiter and the accepted units are code. Before changing code, check which settings were actually used ([Settings](#settings)).
3. **Where to add a similar feature?** A new unit is one entry in `KWH_PER_UNIT` ([card](#accept-readings-in-mwh)). A new output column is a key in `FORMATTERS` plus `columns` ([Export files](#export-files)). A new kind of output, for example a weekly file, follows `write_daily_files` and is called from `meter_export/cli.py#main` next to it. It receives the same sorted readings.
4. **What will it affect?** Conversion and sorting are shared by both outputs. A change in `meter_export/units.py` changes the files and the summary. A change of the sort order changes which rows survive in the files. The tests in `tests/test_meter_export.py` cover conversion, ordering across files, unknown units, malformed rows and settings.

Before changing a copy, decide [what you will compare](#how-to-tell-the-result-is-right) and [how you will roll back](#stop-and-roll-back). If a decisive piece of information is missing, record it in the [notes](NOTES.md) and do not continue blindly.

<!-- unplugged:card -->
## Accept readings in MWh

**Current state:** units are converted with a lookup in `meter_export/units.py#KWH_PER_UNIT`, which knows only `Wh` and `kWh`. A row in `MWh` stops the whole run with `unknown unit 'MWh'`.

**Goal and source:** illustrative example. A new logger reports energy in `MWh`. Its readings must appear in kWh in the files and in the summary. Existing `Wh` and `kWh` readings must not change. Unknown units must still stop the run.

### Check first

- Reproduce the problem on a copy: put the logger file into `data/` and run `python -B -m meter_export`. Check that the message says `unknown unit 'MWh'` in exactly this case. If it says `unknown unit 'mwh'`, the logger writes lowercase. Decide with the customer whether to accept both spellings; this card does not cover it.
- If the message is `expected time;meter;value;unit`, the unit is not the problem. Check the header, the decimal separator and whether the file was saved with a BOM ([Reading and order](#reading-and-order)). Adding a unit will not help.

### Smallest change

1. In `meter_export/units.py#KWH_PER_UNIT`, add the entry `"MWh": 1000.0`. The unit name is matched exactly as written in the file.
2. Nothing else. `meter_export/units.py#to_kwh` converts every row, and both outputs already work in kWh. If you keep the change, add an `MWh` row to `tests/test_meter_export.py#test_units_are_converted_to_kwh`.

**Do not change:** the existing factors and the error for unknown units in `to_kwh`. If unknown units were skipped or treated as kWh, a wrong unit would produce wrong totals without notice.

**Watch out:** values in MWh become large kWh numbers, and the files keep three decimals (`1500.000`). If the customer expects MWh in the output, that is a different change to the output format, not this card.

### How to tell the result is right

Use a copy with the sample data in `data/` plus one extra file `"data/logger_c.csv"` with the header `time;meter;value;unit` and one row. Change only `KWH_PER_UNIT` between the runs. Compare `"out/meters_2026-03-01.csv"` and the summary lines.

| Test | Row in `"data/logger_c.csv"` | Expected result | Source and status |
|---|---|---|---|
| Change | `2026-03-01T11:00;M3;1.5;MWh` | Before: `unknown unit 'MWh'`, exit code 1. After: row `2026-03-01T11:00;M3;1500.000` and summary `2026-03-01 M3: 1500.000 kWh`. | Verified by running |
| Original behavior | no extra file | Files and summary as before the change, e.g. `2026-03-01 M1: 2.350 kWh`. | Verified by running |
| Edge case | `2026-03-01T11:00;M3;1.5;mwh` | Still `unknown unit 'mwh'`, exit code 1; the run stops before writing. | Verified by running |

**Which error the test reveals:** a wrong factor such as `1000000` instead of `1000` turns the input `1.5` MWh into `1500000.000` instead of `1500.000`. Do not test with `0` MWh: it gives `0.000` with any factor and hides the error.

### Stop and roll back

Stop if the unit spelling or the expected factor is not confirmed, or if the original behavior differs even before your change; then the copy or the data are not what you think. To roll back, restore `meter_export/units.py` and run the tests. Reverting the code does not fix export files that were already written with a wrong factor. Run the export again with the same input for the affected days, which overwrites those day files, and check whether anyone has already used the wrong files.

## Working offline

### Can I find my way around?

Everything is in this folder: the sources in `meter_export/`, sample input in `data/`, the sample settings `./config.json`, the tests in `tests/`, this manual and the [notes](NOTES.md). Verified by reading.

### Can I change and test?

Only Python 3.9 or newer with the standard library is needed; there are no packages to install. In this folder:

```sh
python -B -m unittest -v     # 6 tests, expected result: OK
python -B -m meter_export    # writes out/meters_2026-03-01.csv and out/meters_2026-03-02.csv
```

On Windows the command may be `py`, on Linux and macOS `python3`. Verified by running on Python 3.11 on Windows on 2026-12-13. Nothing in the code or the tests uses the network, but a run on a disconnected machine has not been tested. For a clean working copy, copy the whole folder and delete `"out/"` in the copy.

### Can I hand the change over?

There is no build and no installer: the handover consists of the changed files in `meter_export/` and the updated manual. Before the handover, all tests pass, the card tests or their equivalent are recorded and the customer has confirmed the expected values. With the shipped settings, the export writes only into `"out/"` and only reads the input files; check the effective `input_dir` and `output_dir` on the customer's machine before the first run. Deployment to the customer's machine is not described here.

If the manual was not enough, write down in the [notes](NOTES.md) what was missing. Choose the real origin of the entry: field, drill or agent exploration.
