# Security policy

Unplugged Manual runs nothing in your project. The `.unplugged/` package contains only text. The optional checker `tools/check_manual.py` only reads the checked project and a file you name with `--compare`; it writes nothing and does not use the network.

## What to report privately

- Wording in the standard, the prompts or the templates that could lead an agent to run commands, change code, or put credentials, internal addresses or personal data into a manual without the user's approval.
- A way to make the checker read other files outside the checked project, write files or run anything.

Other problems, including a manual that did not help, belong in a public issue as described in `CONTRIBUTING.md`.

## How to report

Use **Report a vulnerability** on the **Security** tab of this repository. Do not open a public issue. Give the Unplugged Manual version and the smallest example that shows the problem. Use made-up data and do not attach customer code, credentials or internal documents.

## Supported versions

Fixes go into the latest 1.x release.
