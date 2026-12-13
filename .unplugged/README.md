# Unplugged Manual 1.0 – package guide

This folder contains text materials for an AI agent: [rules](STANDARD.md), [prompts](prompts/) and [templates](templates/). **The package contains no executable scripts.** You do not need Python to prepare or use the manual.

## Placing the package

The whole `.unplugged` folder belongs in the root of your project. If it is already there, continue with [choosing a prompt](#choosing-a-prompt). Otherwise copy it with a file manager or from the command line. Adjust the path to the downloaded package and run the commands **in the root of the target project**:

```powershell
# Windows PowerShell
$src = 'C:\path\to\unplugged-manual\.unplugged'
if (Test-Path -LiteralPath '.\.unplugged') {
    throw 'The package already exists. Compare versions and local changes first.'
}
Copy-Item -LiteralPath $src -Destination '.\.unplugged' -Recurse -ErrorAction Stop
```

```sh
# Linux and macOS
src="$HOME/Downloads/unplugged-manual/.unplugged"
if [ -e ./.unplugged ]; then
  echo 'The package already exists. Compare versions and local changes first.' >&2
else
  cp -R "$src" ./.unplugged
fi
```

## Choosing a prompt

Open your whole project in the editor, not just the `.unplugged` folder. Choose **one** prompt and attach it to the agent as a file or paste its content into the conversation.

- **[Existing project](prompts/existing-project.md):** the agent first reads the permitted sources, shows a proposal and waits. By default, after approval it may write only documentation. You can restrict the scope or add a specific task, for example: "Map only the export. As the example, explain how to accept readings in MWh."
- **Project still in progress:** use the [prompt for an existing project](prompts/existing-project.md). Say which parts already work and which are unfinished or only planned. The agent maps only the finished parts and lists the rest as gaps.
- **[New project](prompts/new-project.md):** add the application requirements, the environment and what must work offline. The agent first proposes the first working scenario. It prepares the manual based on the actual implementation.

**Language:** the prompts are in English, but the manual can be in any language. Say which one, for example "Write the manual in French." The `<!-- … -->` markers and the exact names from the code and the application stay unchanged.

**Before approving,** check what the agent may read, where it will write and who will see the result. If something already exists at the target path, ask for a proposed diff. Writing documentation, changing code and running commands are separate permissions.

## Where to find the result

By default, the resulting documents go to `docs/` in the application root, **not into the templates folder**.

- **`docs/DEVELOPER.md`** – in the [manual](templates/docs/DEVELOPER.md), look up an activity by its input or result. The [functional map](STANDARD.md#functional-map) points you to a specific place in the implementation. A change card is a detailed example of one change, including the test and rollback.
- **`docs/NOTES.md`** – in the [notes](templates/docs/NOTES.md), write down what you had to look up. Separate an actual change from a drill and from the agent's open questions. Do not write personal data or credentials here.

For a trial, choose a task other than the one on the card. Without the agent's help, try to find out whether changing a setting is enough, where the result is decided and how you will verify that you did not affect another function.

## Maintaining the manual

After the application changes, check the affected map rows, links and examples. If you use an agent, give it the [prompt for updating or processing notes](STANDARD.md#6-short-prompts-for-follow-up-work). In a project that is still in progress, update the manual after each finished part, not after every commit.

The optional [rules template](templates/AGENTS.md.template) is not active. If your tool supports `AGENTS.md`, you can add selected rules to your project after reviewing them. Do not replace existing rules. This file is not needed to read the manual.

## Checking the manual

Go from each map row to the relevant chapter or source. Verify that the name in the third column leads to the described behavior and that each card can be opened directly from the map. Also check [how paths and values are written](STANDARD.md#how-to-write-links-and-values).

Links can also be checked with the separate tool in the `tools/` folder of the full Unplugged Manual repository. It is not part of this package. If you do not have it, continue with the [test by a person](STANDARD.md#7-how-to-verify-usability).

## Updating the package

Before copying, compare the version and local changes. Keep your own exceptions, rules, documentation and backups. Use rules, prompts and templates from the same release. Replace only approved files.

## License

The package, including the templates, is distributed under the [MIT license](LICENSE). When redistributing it, keep the license notice with the package. The license of your application does not change.
