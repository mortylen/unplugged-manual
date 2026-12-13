# Prompt: prepare a manual for an existing project

Work in the project root. Prepare a manual for a colleague who does not know this software, for working at a customer site **without internet, AI or help from the original author**. They must be able to decide even on a request I am not giving you today. The default mode is **documentation only**.

Read `.unplugged/STANDARD.md` and the patterns in `.unplugged/templates/docs/`. If they are missing, stop and say what you need. Respect the restrictions in my message. When only reading the project and creating documentation is allowed, the approved documents are the only exception to the ban on writing. If writing is not allowed at all, give the proposal only in your reply.

## 1. Exploration – read only

Change nothing and do not run the project, the project's tools, package restore, build, tests or the checker script. Do not use the network. These restrictions also apply after the documentation is approved. Respect the boundaries of permitted reading.

- Find out the version, language, existing rules and documentation. Check the purpose, collisions and publishing of the targets, including a public repository. Do not treat `.unplugged/` or the examples in it as part of the application.
- **Breadth:** unless I restricted the scope, map the main implemented activities of the whole project. Compare screens, commands, interfaces, settings, inputs, outputs, automated jobs and guides with the sources. Show me a proposed functional map: area → responsibility → implementation entry point. List unsupported places as gaps. In a project that is still in progress, also list unfinished and planned parts as gaps, not as rows. Do not predict the customer's phrasing and do not create an FAQ or a list of classes.
- **Depth:** propose one card for a practical change based on the request or a documented change. If neither exists, propose an illustrative example on a real, finished flow and let me confirm or replace it. The choice of the card must not narrow the map down to a single flow.
- Propose the scope of the first manual, the language, the paths and what stays unchanged. List ambiguities, missing parts and any discrepancies. If a target exists, show a proposed diff or propose leaving it unchanged. If the audience or ownership is unclear, write nothing.

**Stop and wait for approval of the plan.** Permission to create documentation does not mean permission to run anything.

## 2. Create only the approved documentation

The default targets are `docs/DEVELOPER.md` and `docs/NOTES.md`. If notes already exist, keep them. Use the agreed links and keep all original documents in their places. Do not change `README.md`, agent rules, source files or `.unplugged/`. Do not add markers to the code, do not change configuration and delete nothing.

1. **Functional map:** keep the separate line `<!-- Unplugged Manual v1.0 -->` and `<!-- unplugged:map -->` above the table. Columns: **Functional area | Responsibility | Implementation entry point**. One short row per independent activity. In the third column, put a concrete symbol, key or path in backticks and a local link directly to the card, otherwise to the decision, a specific chapter or the source. For a shortened symbol, give `path#Symbol` at the target. Link to the extension procedure and offline preparation outside the table.
2. **Flow and change boundaries:** show branching flows, shared rules and consumers. Keep searchable names of fields, buttons, outputs and exact messages. Give known problems and discrepancies at the relevant step with their source. Distinguish data, settings, environment and code. Distinguish the sample, loading at runtime and the place of use. Using an existing pattern, show where to plug in a similar feature, where it gets its data, which layers to change, which to use unchanged and what to test.
3. **Card:** put `<!-- unplugged:card -->` directly above a specific heading. Separate the current behavior from the goal and give the source of the example. Show the smallest change and the pattern, what not to change, the input and expectations before and after the change, the unchanged and the edge case, stopping and rollback. Explain how the test will reveal a typical wrong change. Also give another cause of the same symptom, where to rule it out and when the result is inconclusive.
4. **Preparation:** compare the declared local dependencies with the available files. Separate orientation, change with testing, and handover. Distinguish requirements, conclusions from reading, actual tests and unverified steps.
5. **Notes:** mark your own open questions as "agent exploration". Record field and drill entries only from actual input from a person. Do not steer the reader toward one category. Without findings, leave new notes with just the pattern.

## 3. Check and hand over

By reading, compare the agreed areas with the map. For each row, verify both the responsibility and the entry point in the sources. Check the direct link from the third column to each card, the anchors, full paths and examples. Write the operator and value outside `path#Key`. Put runtime names and expected output names in double quotes inside backticks, e.g. `"result.csv"`.

Start from a concrete input or result **outside the procedure on the card**, preferably from another area. Using only the manual and its links, find the decision point, the impact and the way to verify. If you have to guess or search the whole project, add the smallest missing piece of information or admit the gap. This is not a test by a person. The external checker is not required. Run it only if I made it available and separately allowed running it.

Hand over the list of changed files, covered and missing areas, the result of your check and what needs to be prepared before the trip. Only describe application bugs. For the blind test, prefer my task set aside in advance. As a substitute, propose **only in your reply to me** another request without a solution or hints. It must not repeat the card, your check or another explained procedure. Do not write it into the documents.
