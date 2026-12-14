# Unplugged Manual

**A developer manual that still works when the AI, the internet and the original author are gone.**

AI agents write more and more of our code. The result works until someone has to change it on a customer's machine with no network, no agent and nobody who remembers how it was built. Unplugged Manual is a set of prompts and templates that make your AI agent write a short, verifiable developer manual from the source code. The result is plain Markdown that a colleague can read in any text editor.

**Nothing to install.** Creating, reading or updating the manual needs neither this repository nor Python.

[See a finished manual](examples/meter-export/docs/DEVELOPER.md) · [Package guide](.unplugged/README.md) · [Rules 1.0](.unplugged/RULES.md)

## When you need it

You take over an application from another team, return to an older project or change code that was written with AI. You know the technology, but you need to find the right place quickly and see what else the change may affect.

For example, a customer's new meter logger reports energy in MWh and the [example application](examples/meter-export/) rejects it. The [functional map](examples/meter-export/docs/DEVELOPER.md#functional-map) leads you to one conversion table, not to the file writer. The [change card](examples/meter-export/docs/DEVELOPER.md#accept-readings-in-mwh) shows why the test must use 1.5 MWh rather than 0, and why the message `unknown unit 'mwh'` after your change is not a bug in your change.

## What it is and what it is not

- **A manual for people, not context for AI.** Files like `AGENTS.md` tell an agent how to work. This manual is for the person who has to work without one. The two can live side by side.
- **Short and decision-oriented, not a generated wiki.** It does not describe every class. It shows where each result is decided, one worked change with tests and rollback, and an honest list of gaps.
- **A method, not a tool.** Your own agent writes the manual and you review it. Unplugged Manual itself runs nothing and sends nothing anywhere. What your code is shared with depends only on the agent you choose.

## What you get in your project

| Default file | What it is for |
|---|---|
| [`docs/DEVELOPER.md`](.unplugged/templates/docs/DEVELOPER.md) | Functional map, flow, decision points, a change card with tests and rollback, and readiness for offline work. |
| [`docs/NOTES.md`](.unplugged/templates/docs/NOTES.md) | Questions and missing information that help to improve the manual next time. |

The links lead to the templates. The manual in your project contains the real names, files and examples from your application.

## Quick start

You need an AI coding agent that can read the project files and write documentation after your approval, for example GitHub Copilot, Claude Code, Codex or Cursor. Use only a tool that you are allowed to give access to the code. You do not need an agent to read the [example](examples/meter-export/docs/DEVELOPER.md).

1. Download the latest release (`unplugged-manual-<version>.zip`) from the [Releases](../../releases/latest) page and extract it. Copy only the [`.unplugged/`](.unplugged/) folder into the root of **your project**. It contains only text files and a license, no executable scripts. If you cannot see the folder, turn on hidden files. If it already exists, [compare the versions](.unplugged/README.md#updating-the-package) and do not overwrite it blindly.
2. Open your project in the editor. Attach one of these prompts to the agent, or paste its whole content into the conversation.

   | Situation | Prompt for the agent | What to add |
   |---|---|---|
   | The application already exists | [Prepare the manual](.unplugged/prompts/existing-project.md) | Nothing else is needed. Optionally limit the scope or name an example change. |
   | The application is still in progress | [Prepare the manual](.unplugged/prompts/existing-project.md) | Say which parts already work and which are unfinished or only planned. |
   | You are starting a new project | [Build the application with a manual](.unplugged/prompts/new-project.md) | Describe what the application should do and what must work without a network. |

   The prompts are in English, but the manual can be in any language. Say which one, for example "Write the manual in French." The `<!-- … -->` markers and the exact names from the code and the application stay unchanged.

3. Review the proposed scope, files and locations. If the `docs/` folder is published automatically, agree on a suitable place for internal information. Only then approve writing.
4. Open the resulting manual and compare at least one described procedure with the source code.

**For an application that already exists, finished or not, by default the agent only creates the approved documentation.** It should not change code, rewrite the original guides or run the application, the build or the tests. These are instructions for the agent, not a technical limit on its permissions. Work on a copy and review the resulting changes.

## Keeping the manual up to date

The manual describes one version of the application. When you finish a feature or change behavior, give your agent the [update prompt](.unplugged/RULES.md#6-short-prompts-for-follow-up-work). A new activity usually needs only one new row in the functional map.

In a project that is still in progress, update the manual after each finished part, not after every commit. Until a part is finished, the manual lists it under gaps. If your agent supports `AGENTS.md`, the optional [rules template](.unplugged/templates/AGENTS.md.template) tells it to update the manual together with the code.

## How to check that the manual helps

Give a colleague who does not know the application a small task without a ready-made procedure. Without AI and internet, can they find the right part of the program, decide whether a setting is enough and explain how they will verify the result? Write down what took them long to find. See the [detailed test procedure](.unplugged/RULES.md#7-how-to-verify-usability).

**Reading the manual offline is not the same as building the application offline.** Prepare the right version of the sources, the tools, the dependencies and the test data in advance. Try the original version in a disconnected environment.

### Optional automated check

To find broken links, missing files or unfilled fields, use the separate [checker](tools/README.md). It needs Python 3.9 or newer and nothing else. Do not copy it into your project. From the root of this repository, give it the path to the project you want to check:

```sh
python tools/check_manual.py "/path/to/my-app"
```

The check does not replace a test by a person.

## Repository layout

| Path | Content |
|---|---|
| [`.unplugged/`](.unplugged/) | The package you copy into your project: [rules](.unplugged/RULES.md), [prompts](.unplugged/prompts/) and [templates](.unplugged/templates/). |
| [`examples/meter-export/`](examples/meter-export/) | A small runnable application with a finished manual. |
| [`tools/`](tools/) | The optional checker. |
| [`tests/`](tests/) | Tests of the checker, including a check of the example manual. |

## Related projects

- [AIContext](https://github.com/aicontext-dev/aicontext) keeps the instructions for AI coding agents (`AGENTS.md`, `CLAUDE.md`, Copilot and Cursor rules) in one reviewed source. Unplugged Manual covers the other side: the manual for the person who has to work without an agent.

## Contributing

Reports of cases where a manual did not help are the most valuable contribution. See [CONTRIBUTING.md](CONTRIBUTING.md) for how to report them, how to propose changes to the rules and how to run the tests. Report security problems privately as described in [SECURITY.md](SECURITY.md). Changes are listed in the [changelog](CHANGELOG.md).

## License

Unplugged Manual, including the instructions, templates, documentation and the checker, is available under the [MIT license](LICENSE). When you redistribute the package, keep the license notice with it. Using the package does not change the license of your application.
