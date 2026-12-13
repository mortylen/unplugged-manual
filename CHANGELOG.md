# Changelog

All notable changes to Unplugged Manual are listed here. The format is based on [Keep a Changelog](https://keepachangelog.com/). Release 1.0.x writes the format marker `<!-- Unplugged Manual v1.0 -->` into manuals; see [Versioning](CONTRIBUTING.md#versioning).

## [Unreleased]

### Added

- Guidance for applications that are still in progress: use the prompt for an existing project, say which parts are unfinished and update the manual after each finished part.
- How to choose the language of the manual.
- A security policy in `SECURITY.md`.

### Changed

- The standard and the prompt for an existing project list unfinished and planned parts as gaps instead of map rows and base illustrative cards on finished flows.

## [1.0.0] – 2026-12-13

First public release.

### Added

- Standard 1.0 with rules for the functional map, change cards, readiness for offline work and usability tests.
- Prompts for an existing project and for a new project.
- Templates for `docs/DEVELOPER.md`, `docs/NOTES.md`, `README.md`, `CHANGELOG.md` and `AGENTS.md`.
- A runnable example application, [`examples/meter-export`](examples/meter-export/), with a finished manual.
- The optional checker [`tools/check_manual.py`](tools/check_manual.py) for 1.x manuals (Python 3.9+, standard library only).
- GitHub Actions for tests and for release packages, and issue forms.
