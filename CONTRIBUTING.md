# Contributing to Unplugged Manual

Thank you for helping. The most useful contributions are **reports of real situations where a manual made with Unplugged Manual did not help**. Most rules in the standard exist because a manual failed without them.

## Reporting a case where the manual did not help

Open an issue with the **"The manual didn't help"** form. Give the Unplugged Manual version, the type of project, the task and what exactly was missing or misleading. Say whether it happened during an actual change (field), while testing the manual (drill) or while the agent was creating it.

**Use made-up data.** Do not attach customer code, credentials, internal addresses or internal documents. A short fictional reproduction is better than a real excerpt.

## Proposing a change to the standard

The standard, the prompts, the templates, the example and the checker describe the same format. Keep them consistent:

- [`.unplugged/STANDARD.md`](.unplugged/STANDARD.md) is the source of the rules. The prompts in [`.unplugged/prompts/`](.unplugged/prompts/) repeat what the agent needs in each situation.
- The templates in [`.unplugged/templates/`](.unplugged/templates/) must pass the checker once their `{{UM:…}}` fields are filled in.
- The example manual in [`examples/meter-export/docs/`](examples/meter-export/docs/) must follow the current rules and pass the checker with `--fail-on medium`.

Keep rules short. In the pull request, describe the situation in which a manual failed without the change, or what the change makes simpler. Prefer removing or merging rules to adding new ones.

## Versioning

The format version is written into users' manuals as `<!-- Unplugged Manual v1.0 -->`.

- A **minor** version (1.1, 1.2) keeps existing manuals valid. The checker accepts every 1.x manual.
- A **major** version (2.0) is needed when existing manuals would have to change, for example when a marker changes. Describe the migration in the [changelog](CHANGELOG.md).

## Running the tests

You need Python 3.9 or newer; there are no dependencies to install. From the repository root:

```sh
python -B -m unittest discover -s tests -v
python tools/check_manual.py examples/meter-export --fail-on medium
```

And the tests of the example application, in its folder:

```sh
cd examples/meter-export
python -B -m unittest -v
```

The same commands run in GitHub Actions on Linux, Windows and macOS for every pull request.

## Releasing

1. Update the version in the standard, the prompts and the templates if the format changed, and move the entries in [`CHANGELOG.md`](CHANGELOG.md) from "Unreleased" to the new version.
2. Push a tag such as `v1.0.0`. The release workflow runs the tests, checks that the standard mentions the format version `v1.0` and attaches `unplugged-manual-1.0.0.zip` with the `.unplugged/` folder to a new GitHub release.
