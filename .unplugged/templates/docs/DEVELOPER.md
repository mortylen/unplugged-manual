# {{UM:application name}} – developer manual

<!-- Unplugged Manual v1.0 -->
<!-- Replace all UM fields. "Change column order" is only an example:
     change the name in the card and in the link, and update the anchor. Keep the version comment,
     the marker above the map and above each card. Adapt the rows to the implementation. -->

- **Application and sources:** {{UM:version, how to compare it with the deployed version and when not to continue}}
- **Scope:** {{UM:platform, boundaries of the exploration, what the manual does not cover}}
- **Status:** {{UM:what is backed only by reading, what was verified and when, and what is missing}}

## Functional map

<!-- unplugged:map -->

| Functional area | Responsibility | Implementation entry point |
|---|---|---|
| {{UM:name of an existing activity}} | {{UM:which result it determines today}} | `{{UM:symbol or key}}` · [Change column order](#change-column-order) |
| {{UM:another separate activity}} | {{UM:what it does with the input}} | `{{UM:symbol or path}}` · [Flow](#flow-and-change-boundaries) |

[Changes without a card](#changes-without-a-card) · [Working offline](#working-offline)

**Gaps:** {{UM:uncovered areas, unsupported entry points or shared obstacles, and the reason}}

## Flow and change boundaries

{{UM:Input → decision → result → consumer. Show where flows join and where they split. Keep the exact names from the UI, commands, fields and outputs.}}

| Decision | File and symbol | What it affects and what it does not |
|---|---|---|
| {{UM:where the behavior is chosen}} | `{{UM:path from the root#Symbol from the map}}` | {{UM:shared rule, separate branches and impact}} |

{{UM:At the relevant step, give documented limitations, the exact message and a link to a specific chapter of the local guide. For a discrepancy, give both sources, the consequence and what needs to be confirmed.}}

## Changes without a card

1. **Find the closest result.** {{UM:Which name, field or message to search for in the editor, where to start and how to tell the consumers apart.}}
2. **Is a setting or an input change enough?** {{UM:The specific key or input, the sample, the default value, where and when it is loaded, how to find the actual value.}}
3. **Where to add a similar feature?** {{UM:A real pattern in the code: where it is selected or registered → data source → processing → result. Mark the extension point.}}
4. **What will it affect?** {{UM:Which layers need changing and which can just be used. Who would feel a change to a shared rule and which existing test would reveal it.}}

Before changing a copy, decide [what you will compare](#how-to-tell-the-result-is-right) and [how you will roll back](#stop-and-roll-back). If a decisive piece of information is missing, record it and do not continue blindly.

<!-- unplugged:card -->
## Change column order

**Current state:** {{UM:how the part works and where the decision is made}} – `{{UM:path from the root#Symbol from the map}}`.

**Goal and source:** {{UM:what should change and what stays the same; request, documented change or illustrative example}}

### Check first

- {{UM:How to reproduce the original state on a copy and verify the effective setting or input.}}
- {{UM:What else causes the same symptom, where to check it and when the test is inconclusive.}}

### Smallest change

1. {{UM:Where to start, what to change and why exactly here. Link to an existing pattern.}}
2. {{UM:Another necessary step, or the condition under which the change alone is not enough.}}

**Do not change:** {{UM:a shared part, another consumer or a rule that must be preserved}}

**Watch out:** {{UM:related risks, their shared consequence and what to confirm with a person if there is a discrepancy}}

### How to tell the result is right

{{UM:Shared preconditions, the checked intermediate result and the single condition you change between attempts.}}

| Test | Input | Expected result | Source and status |
|---|---|---|---|
| Change | {{UM:concrete input}} | {{UM:before → after, with unit and tolerance if relevant}} | {{UM:derived, confirmed or tried}} |
| Original behavior | {{UM:input that reveals an unwanted impact}} | {{UM:what must stay unchanged}} | {{UM:source and status}} |
| Edge case | {{UM:e.g. empty input or the first point}} | {{UM:expectation or what needs clarifying}} | {{UM:source and status}} |

**Which error the test reveals:** {{UM:typical wrong change → which input reveals it → what exactly will be different}}

### Stop and roll back

{{UM:When not to continue, what to preserve beforehand, how to restore and check the original state, and what reverting the code will not restore.}}

## Working offline

### Can I find my way around?

{{UM:Where the right sources and the necessary local materials are. What was verified.}}

### Can I change and test?

{{UM:Tools and versions, packages, local data and service substitutes. What is present, what is missing in this copy and what could not be checked. How to prepare a clean working copy.}}

{{UM:Working folder, commands and expected result. What I verify locally, what only with the external service, status of the disconnected test.}}

### Can I hand the change over?

{{UM:Conditions for handover, checks, data recovery and the limit of permitted deployment. What is missing or unverified.}}

If the manual was not enough, write down in the [notes](NOTES.md) what was missing. Choose the real origin of the entry: field, drill or agent exploration.
