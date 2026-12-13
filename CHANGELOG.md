# Changelog

All notable changes to Unplugged Manual are listed here. The format is based on [Keep a Changelog](https://keepachangelog.com/). Release 1.0.x writes the format marker `<!-- Unplugged Manual v1.0 -->` into manuals; see [Versioning](CONTRIBUTING.md#versioning).

## [Unreleased]

## [1.0.1] – 2026-12-13

### Added

- Guidance for applications that are still in progress: use the prompt for an existing project, say which parts are unfinished and update the manual after each finished part.
- How to choose the language of the manual.
- A security policy in `SECURITY.md`.

### Changed

- `.unplugged/STANDARD.md` is now `.unplugged/RULES.md`, and the documentation no longer calls Unplugged Manual a standard. Existing manuals and markers stay valid. When updating, replace the whole `.unplugged/` folder, because the prompts now read `RULES.md`.
- The rules and the prompt for an existing project list unfinished and planned parts as gaps instead of map rows and base illustrative cards on finished flows.

## [1.0.0] – 2026-12-13

First public release.

### Added

- Rules for the functional map, change cards, readiness for offline work and usability tests.
- Prompts for an existing project and for a new project.
- Templates for `docs/DEVELOPER.md`, `docs/NOTES.md`, `README.md`, `CHANGELOG.md` and `AGENTS.md`.
- A runnable example application, [`examples/meter-export`](examples/meter-export/), with a finished manual.
- The optional checker [`tools/check_manual.py`](tools/check_manual.py) for 1.x manuals (Python 3.9+, standard library only).
- GitHub Actions for tests and for release packages, and issue forms.
