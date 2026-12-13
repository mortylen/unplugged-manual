# Optional manual checker

The [checker](check_manual.py) looks for errors in a manual that already exists. It does not generate or fix documentation. You do not need it to use [Unplugged Manual](../README.md).

## Running it

Python 3.9 or newer with the standard library is enough. Keep the script outside the checked project. Choose one way to run it:

- **From the root of the Unplugged Manual repository**, pass the root of the application as the argument, not the manual file itself:

  ```sh
  python tools/check_manual.py "/path/to/my-app"
  ```

- **From the root of your application**, give the path to the script. Without an argument, the current working folder is checked:

  ```sh
  python "/path/to/unplugged-manual/tools/check_manual.py"
  ```

On Windows the command may be `py`, on Linux and macOS `python3`. The script looks for `docs/DEVELOPER.md` in the checked project. It also works without the `.unplugged/` folder. If you may read only part of the project, check the permitted scope before running it.

## What the script checks

The script reads local files. It does not change them, run or build the application, or check web addresses. It checks relative links and anchors, the names of files and symbols, the functional map, unfilled `{{UM:…}}` fields and the dates of notes. If the manual is split, it also checks the chapters in `docs/dev/*.md` that the manual links to directly.

| Exit code | Meaning |
|---|---|
| `0` | No findings at the selected level. The correctness of the advice must be verified separately. |
| `1` | Look at the listed findings and check the places in the manual. |
| `2` | Input or runtime error. Check the path, the arguments and that the files are readable. Links and paths that lead outside the checked project are also reported this way. |

## Options

- `--fail-on high` is the default threshold. `medium` is stricter. `INFO` messages never change the exit code.
- `--compare <original-file>` lists the expressions in backticks that the original document had and the manual lost. It does not compare meaning. The original file must not be part of the checked manual. The list does not change the exit code and is not a reason to delete the original.
- The optional file `.unplugged/ignore.txt` **in the checked project** contains one expression or `fnmatch` pattern per line (`#` starts a comment). It applies only to expressions in backticks, not to Markdown links. Add only narrow exceptions that you have checked by hand.

## Version marker and functional map

The manual should contain the line `<!-- Unplugged Manual v1.0 -->` outside code blocks. Any `v1.x` is accepted. A missing marker is a `MEDIUM` finding; a different major version stops the check with exit code 2.

The manual must contain one table marked with `<!-- unplugged:map -->`. Each row has three cells: **functional area**, **responsibility** and **implementation entry point**. The headers may be translated.

The last cell must contain an expression in backticks and a local link, e.g. `` `write_rows` · [Writing](#writing) ``. Under the heading "Writing", give the full expression, e.g. `src/export.py#write_rows`. The script checks that the name occurs, not what it means or whether the function really has that responsibility.

Each marked card (`<!-- unplugged:card -->` above its heading) must have a direct link from the third column. A web link, the notes alone or the start of the same manual are not enough. If a row links to the start of a Markdown document with several headings, the script recommends a specific heading. Judge the completeness of the areas and any unmarked cards by hand.

## What names in backticks mean

| Example | Meaning |
|---|---|
| `./config.json`, `data/input.csv` | A path from the project root. A missing file is a finding. |
| `src/config.json#Limit` > 0 | The script checks that the key exists, not its value. It also accepts a comparison written inside the backticks, with `>`, `:` or `=`. In JSON it looks for the name before a colon. |
| `"config.json"`, `"result.csv"` | A literal name used at runtime or an expected output. It does not have to exist in the sources. |

If a file named without a path or symbol is missing and has one of the data extensions JSON, XML, YAML, YML, CONFIG, TOML, CSV or TXT, the script reports the ambiguity as `INFO`. If it is a required input, give the path, including `./` for the root. This rule does not apply to Markdown links.
