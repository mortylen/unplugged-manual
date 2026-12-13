# Manual notes

When the [manual](DEVELOPER.md) is not enough, add a short note at the top. Do not write sensitive data, names or customer addresses here. It is enough to capture what would save the next colleague from searching.

Choose one origin based on where the question came up:

- **Field:** what happened to a person during an actual change.
- **Drill:** what a colleague was missing while testing the manual.
- **Agent exploration:** an open question raised while reading the project, not a confirmed incident.

When adding a solution, keep the origin. Add only the new evidence and a link to the relevant place.

## 2026-12-13 – Should logger files with a UTF-8 BOM be accepted?

- Origin: agent exploration
- Version, functional area and the input, output or symbol you looked for: example in Unplugged Manual 1.0, reading logger files, `meter_export/reader.py#read_readings`
- What was missing and where I found the answer: it is not known whether real loggers or the people preparing the files save them with a BOM. The current behavior is described in [Reading and order](DEVELOPER.md#reading-and-order).
- What is verified and what remains open: rejecting a file with a BOM was verified by running. Whether such files should be accepted is open.
- Status: open

<!-- Pattern: copy it above this comment. Choose one origin.

## YYYY-MM-DD – short symptom or request

- Origin: field / drill / agent exploration
- Version, functional area and the input, output or symbol you looked for:
- What was missing and where I found the answer:
- What is verified and what remains open:
- Status: open (after the solution is confirmed, add a link to the relevant place)
-->
