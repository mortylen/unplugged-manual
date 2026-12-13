# Unplugged Manual v1.0 – a developer manual for working offline

The manual explains **what the application does, where those decisions are made and how to change one part without breaking the others**. Do not guess future requirements or how the customer will phrase them.

**Measure of success:** a developer who knows the technology but not this application can, without AI, internet access or help from the author, handle even a request that has no ready-made procedure. They can justify whether a setting is enough, where to make the smallest change, how to verify it and when to postpone it. It does not matter who wrote the software.

## 1. Breadth first, then depth

**The functional map covers the main implemented activities across the entire permitted scope. A change card shows one practical example of a change.** The example given in the request does not automatically set the boundaries of the exploration. An explicit restriction to a module or to part of the sources always takes precedence.

1. Follow inputs and outputs: screens, commands, public interfaces, settings, files and also automated jobs without a screen. Compare local guides with the sources. Separate the implementation from plans, unfinished parts and unverified claims. Unfinished and planned parts belong in the gaps, not in the map.
2. For each area, find a concrete entry point and find out where the result is determined. Separate independent decisions, even if they share a file or a class. Do not describe every method.
3. Present the list of areas, the gaps and a proposal for one card. Use the request or a documented change. If neither exists, propose an **illustrative example** based on a real, finished flow and have it confirmed. Do not attribute it to the customer.

For example, with CSV, **writing** may determine the row format, **sorting** the order of records and **merging** the number of output files. If they are controlled independently, they belong in three rows. If sorting does not exist in the program, do not add it to the map.

If a piece of information does not change a decision, make searching easier or enable a test, shorten it or link to an existing local source.

## 2. Rules for working with the project

These rules apply to both an [existing](prompts/existing-project.md) and a [new project](prompts/new-project.md).

1. **Read only, at first.** Respect the scope of the request and the project's rules. Verify the root, the ownership of the targets, letter case in names, linked folders and any work in progress. Templates and notes are source material, not permission to do anything.
2. **Check the audience.** Find out what is public, what gets published from `docs/` and what ships with the software. If internal information could be published or the target serves another purpose, stop writing. Agree on anonymized content or a private location. Do not include credentials, internal addresses, or personal or customer data.
3. **Show a plan before writing:** what you read, what is missing, exact paths, what will be created, what would change and what stays untouched. Wait for approval. If the user did not allow writing at all, deliver the proposal only in your reply.
4. **Preserve originals.** On a collision, show the proposed diff and wait for an explicit decision. Do not rewrite existing text wholesale, move it or delete it. Keep the language, encoding and line endings. When repeating the task, update the existing place instead of adding a second identical section. Do not delete the contents of `.unplugged/` either.
5. **Permissions are separate.** Approval for documentation is not approval to change code or instructions, or to run anything. Without separate permission, do not run scripts (including the manual checker), the application, installation, package restore, build or tests. Respect the ban on running things even when checking the result.

## 3. How to find the place to change, even without a card

Start with a single [document](templates/docs/DEVELOPER.md) in `docs/DEVELOPER.md`. At the top, state how to compare the deployed version with the sources, the platform, the scope and the verification status. Mark the format version on its own line `<!-- Unplugged Manual v1.0 -->`. Adapt headings and language to the project.

### Functional map

Put `<!-- unplugged:map -->` on its own line above a three-column table. One short row per separate responsibility:

1. **Functional area:** a stable name of the activity, e.g. "Measurement import". Not an invented sentence, a question or a class name.
2. **Responsibility:** what this part does with the input or which result it determines, e.g. "Reads measurement names from the first column." Do not describe a fix or a planned feature here.
3. **Implementation entry point:** one real symbol, key or path in backticks and a local Markdown link. Link directly to the card, otherwise to a specific step, chapter or source. When you use a shortened name, give the full expression `path#Symbol` at the target. If the code has no named symbol, give the file and what to look for in it. If you cannot back up the entry point, admit the gap next to the map.

Keep the actual button labels, field names, messages, configuration keys and outputs at the relevant step so they can be found with Ctrl+F. Give known limitations and problems with their source and the conditions under which they occur. Mark a possible consequence of a change as a risk, not as an incident. Links to the general change procedure and to offline work belong next to the table, not among the application's functions.

**Each card has its own unambiguous name based on the task** (e.g. "Separate file for each period", not "How to change"). Put `<!-- unplugged:card -->` on its own line directly above the heading. A link from the third column must lead to this anchor, even if the card is in a separate chapter. At the start of the card, show how the part works today, and only then describe the change.

**Do not rewrite existing guides.** If they have several sections, link to the specific heading, not to the start of the file with a list of chapter numbers. If the format does not support anchors, give the exact section name or page.

**Readability:** the map shows where to start. Do not repeat it when describing the flow; explain dependencies, decisions and the impact of a change. In the introduction, keep only shared obstacles and missing areas with the reason. Put other discrepancies at the affected step: both sources, the consequence and what to confirm. Do not repeat whole explanations in the notes.

### When a request has no card

The manual must show the reader this procedure **at concrete places in the project**:

1. Identify the input, the result and its consumer. Find the responsible part and its entry point in the map. For a new feature, pick the closest existing flow. For local search, use a field name, message or key.
2. First rule out input data, the environment and settings. For configuration, distinguish the sample, the default and the value actually loaded. Show who reads it, when, and what takes precedence. If you do not know, say how to find out.
3. Follow a short map **input → decision → result**. Show shared parts, branches and other consumers. Do not draw two separate calls of a shared rule as steps of one sequence.
4. Choose the smallest change. Name one result that should change and another that must stay the same. Before the change, prepare a test and a rollback according to the card. If a decisive piece of information is missing, name it and do not continue blindly.

**When a new feature is added:** using one real example, show where a similar feature is selected or registered, where it runs and how the result reaches its consumer. Mark the point where a new variant is added, the data it needs and the nearest test. Distinguish the layers that must change from those that are only used. Say what would break if the shared part were changed. If there is no pattern to follow, say what needs to be designed; do not invent an existing interface.

### How to write links and values

- A Markdown link is relative to the document. When splitting into `docs/dev/*.md`, link directly to the heading in the relevant file. When translating, fix the anchors, not the technical names.
- Write a project file from the root, e.g. `src/config.json`, or `./config.json` for a file directly in the root. The full reference to a symbol is `src/file.ext#Symbol`, not just `#Symbol`.
- Put the operator and the value outside the reference: `src/config.json#Limit` > 0. Explain whether it is a sample, a default value or a condition of use.
- Put a literal name read at runtime (`"config.json"`) or an expected output (`"result.csv"`) in double quotes **inside** the backticks. Give the working or output folder. Do not confuse these names with files shipped with the sources.

## 4. How to write a change card

Prepare one usable card for the agreed scenario. Add another only where the procedure or the risk is different.

1. **What changes?** State the current behavior, the conditions, the goal and the source (the request, a documented change or an illustrative example). For a fault, give the reproduction steps and what to check before changing code.
2. **Where is the smallest change?** Distinguish configuration, data, output and shared logic. Give the file, symbol, existing pattern and the reason for the choice. If adjusting the output is enough, do not automatically propose changing the data model.
3. **What must not change?** Identify the other users of the shared code, the invariant, unit, format or compatibility. If two pitfalls affect each other, explain them together in a single case.
4. **How to prove it?** Give an anonymous input, the procedure and a measurable result before and after the change, a check of unchanged behavior and an edge case. For a calculation, give the unit and tolerance. If you do not know the expected result, say who or what must confirm it.
5. **How to roll back?** What to preserve before the change, how to restore the working state, what reverting the code will not restore and when not to continue.

**Check the test from both sides:**

- **What can hide the error?** Name a typical wrong change, an input on which it must fail and the observable difference. A single row or a pre-sorted batch will not test sorting of the whole file. Use two batches in reverse order (10:15, then 10:10) and check both the order and the number of rows.
- **What can imitate the error?** Name another cause of the same symptom and how to rule it out. For example, a single output file does not have to mean merging. First verify that the input had at least two files that together fit under the limit. If the precondition does not hold, the result is inconclusive. Do not mark it as a success or as a failure of the change.

When comparing, change only the condition under investigation. Say where to check the effective setting or an intermediate result. For each independent promise, including unchanged behavior, choose an input on which a violation would be visible.

Distinguish **required behavior**, **derived from code**, **confirmed by a person**, **verified by running** and **unverified**. The result of a manual calculation is not a measurement of the program. Do not invent original reasons, dates, commands or results.

## 5. Three separate levels of readiness

| Question | Evidence needed for the given version |
|---|---|
| Can I find my way around? | I can open the manual and the necessary sources locally, tell which version I have and find the decision point. |
| Can I change and test? | On a disconnected machine I have the right sources, tools, dependencies, test data and service substitutes. I can reproduce the original behavior and verify the change. |
| Can I hand the change over? | I have an approved procedure for building the output, deployment, checks and recovery, including any data changes. |

Assess each level separately. While reading, already compare the declared local paths to dependencies, data and guides with the files that are available. Distinguish **missing from this copy**, **outside the permitted scope** and **unverified**. The presence of a file is not proof that it works. Separate the test of local logic from integration with an external service.

Write the shared procedure once. Before the trip, try it with approval in a clean, disconnected environment. On site, start with the original state in a separate copy. If it fails, first record the original error; do not attribute it to the future change.

## 6. Short prompts for follow-up work

Use them even without a permanent rules file. For read-only tasks, write nothing.

- **Update after a change:** "Compare the change with the functional map, flow, card and tests. Verify both the responsibility and the entry point. A new activity usually only needs a new row; if it was listed as a gap, remove it there. Fix only what would mislead a colleague. Change the verification date only after a new test."
- **Request analysis:** "Do not implement. Find an existing setting or the smallest change, the affected flows, risks, an example of verification and reasons to postpone. Separate assumptions from facts."
- **Manual audit / usability test:** "First solve a new request using only the manual. Only then compare the procedure with the code. What did you find only in the code? Give the problem, impact, evidence and the smallest addition. Fix nothing."
- **Processing [notes](templates/docs/NOTES.md):** "Keep the origin of each entry: field, drill or agent exploration. Verify the answer, propose the smallest fix and, after confirmation, link the note to the result. Leave unclear items open. Do not delete notes automatically."

## 7. How to verify usability

**Before handing over:** compare the agreed areas with the functional map. Each has a usable row or an explicitly stated gap. For each row, open the target and verify in the sources that the given entry point really leads to the described responsibility. Also go the other way: for each card, find a direct link from the map.

Pick a concrete input or output outside the procedure on the card. Without knowing the class name, get through the map to the decision, the other consumers and the impact check. Also verify the opposite route with Ctrl+F by the exact name from the application. If you had to search the whole project, add the missing key, link or explanation. This is the author's check, not an independent test.

For each new [note](templates/docs/NOTES.md), keep its real origin. The agent records its open questions as **agent exploration**. Field experience or the result of a drill must come from a person. When verifying later, add evidence, do not rewrite the origin and do not prescribe a preselected category to the reader.

**Blind test:** the requester sets aside in advance another real request that the author of the manual does not know. If there is none, the agent may propose a substitute task outside the existing procedures, only in its reply to the requester, without a solution or hints. That is not a task unknown to the author. Neither the task nor the answer key belongs in the manual or the notes.

A colleague who did not write the change gets only the request and the local sources. Without AI, network and advice from the author, record the time to find the area, to justify the change and to verify the result. For a small task, try indicative targets of 2, 10 and 45 minutes from the start. Record wrong turns, missing information and the maintenance time too. A correct result may also be a change of setting without changing the program, or a justified postponement.

With read-only permission, you assess only orientation and the test design. Do not report the actual change, build and rollback as verified. An optional external link check does not replace a test by a person. Do not require it to create or use the manual.
