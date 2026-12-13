# Prompt: new project with a manual for offline work

The application requirements are in my message. The goal is a first working scenario that another developer can later modify without internet, AI or help from the author. Read `.unplugged/STANDARD.md`. If the standard or the requirements are missing, ask for them. The templates in `.unplugged/templates/` are patterns, not instructions to copy automatically.

## 1. Agreement – read only

- Check the root, existing rules, files, ownership and how documentation is published. Even a new project may contain a company template. If it already contains an application, stop and propose the procedure for an existing project.
- Clarify the user, environment, inputs, outputs, language, constraints, external systems and what must work without a network. Propose **one first scenario** and a concrete acceptance example.
- Propose a simple architecture, the main flow, the boundaries between its parts and the preparation of the offline environment. For an important choice, compare the options and ask for a decision.
- Present an exact list of paths and, separately, a list of the commands needed, including installation, build, run and tests. State which ones need the network. Check for collisions, including in documentation.

**Wait for approval of the proposal, the scope of writing and the separately allowed commands.** Until then, write and run nothing. If I only want a proposal, stop here.

## 2. First working flow

Implement only the agreed scope and the corresponding test. Run only the allowed commands. If the implementation requires a different architecture, a new dependency or broader permission, ask for approval first. Distinguish planned, implemented and actually verified behavior.

## 3. Manual based on reality

Use the `docs/DEVELOPER.md` and `docs/NOTES.md` patterns from the templates. Document only what actually exists. If no flow exists yet, hand over the status and the gaps; do not invent files, features or results.

- **Functional map:** keep the separate line `<!-- Unplugged Manual v1.0 -->` and `<!-- unplugged:map -->` above the table. Columns: **Functional area | Responsibility | Implementation entry point**. Include all main implemented activities, including automated ones, even if there is only one. One row per separate responsibility, not per class or per expected customer question. In the third column, put a symbol, key or path in backticks and a local link to the card, the decision, a specific chapter or the source. For a shortened symbol, give `path#Symbol` at the target. Put gaps, the extension procedure and offline preparation outside the table.
- **Flow and change boundaries:** keep the exact names of fields, commands, messages and outputs. Back up limitations with evidence. Distinguish input, settings, environment and code. On a real flow, show where to add a similar feature, how to plug it in, where it gets its data, which layers to change, which to just use and how to verify the impact on other consumers.
- **Card:** show one practical change according to the requirements. If no change was requested, mark it as an illustrative example based on the implementation, not as a plan or a customer requirement. Name the card after the task. Put `<!-- unplugged:card -->` above the heading and link to it directly from the third column of the map. Separate the original state from the goal. Give the smallest change, what not to change, the input, expectations before and after the change, the unchanged and the edge case, and rollback.
- **Test:** explain which wrong change the test will reveal and how. Also give another cause of the same symptom, where to rule it out and when the result is inconclusive.
- **Offline:** compare the declared dependencies with the available sources. Record the tools, local packages, procedure and, separately, the status of orientation, testing and handover. Without an actual test on a disconnected machine, do not mark the offline build as verified.
- **Notes:** mark your own open questions as "agent exploration", otherwise keep the pattern. Record field and drill entries only based on input from a person. The reader chooses the origin of their own entry.

Create other files only according to the approved plan. `README.md` must contain a real quick start; use `CHANGELOG.md` only if the project needs it. The only optional rules file is `AGENTS.md` from the `AGENTS.md.template` pattern. Do not replace the original rules. Do not add markers to the code for the sake of documentation. Delete nothing from `.unplugged/`.

## 4. Handover

By reading, compare the functional map with the implementation. For each row, verify the responsibility and the entry point. Check the direct link from the map to each card, the anchors and the expectations. Write the operator and value outside `path#Key`. Distinguish literal runtime names and generated outputs from project paths with double quotes, e.g. `"result.csv"`.

Also try to get from an input or result to a decision outside the procedure on the card. Add the missing path or state the gap. The external checker is not required. Run it only if I made it available and separately allowed running it.

Hand over the list of changes, the coverage, the results of the tests performed and the unverified assumptions. For an independent test, the requester should choose a request unknown in advance. If you propose a substitute task, give it only in your reply to the requester, without a solution or hints. It must not repeat an already explained procedure or your check. Do not write it into the manual or the notes.
