# Process context handoff

Use this template when leadership or delivery procedures change frequently and a
receiver needs to know which process applies to the current task. Keep stable
repository rules in their owning documentation and ordinary task state in the
existing checkpoint. A small task with a clear, stable process does not need this
file.

This handoff records supported process context; it does not grant implementation,
test execution, publication, deployment, or external-write authority.

## Handoff identity

- Task or project:
- Prepared by:
- Receiving owner or agent:
- Prepared on, including timezone:
- Process effective as of:
- Leadership decision owner:
- Authoritative process source:
- Current mode: investigation / planning / Dev / QA / Full / review only

## Stable constraints

Link rather than copy rules that are expected to remain stable.

- Repository instructions:
- Architecture and coding standards:
- Required repository or CI checks:
- Security, privacy, and data-safety constraints:
- Git, publication, merge, and deployment authority:
- Unrelated work that must be preserved:

## Current operating process

- Definition or spec required for this task:
- Required task-owner decisions:
- Required independent reviews and why they apply:
- QA plan and execution gates:
- Release or handoff sequence:
- Status owner and merge owner:
- Temporary procedures or exceptions:
- Procedures explicitly not required:

## Task-specific contract

- Intended outcome:
- Acceptance criteria:
- In scope:
- Out of scope:
- Current candidate, branch, or revision:
- Material assumptions still awaiting confirmation:

## Process changes relevant to this task

| Effective date | Source and decision owner | Change | Applies to this task? | Supersedes | Required action |
| --- | --- | --- | --- | --- | --- |
| | | | yes / no / unclear | | |

Do not assume that the newest message applies retroactively. Record whether it is
a clarification, task scope change, process change for current work, future-only
change, or unresolved conflict.

## Conflicts and uncertainty

| Conflicting sources or unanswered question | Impact if unresolved | Decision owner | Required decision |
| --- | --- | --- | --- |
| | | | |

Stop only the actions affected by a material unresolved conflict. Continue
independent work that remains within confirmed scope and authority.

## Current work and evidence

- Changed paths and ownership:
- Checks already executed, with candidate and target:
- PASS evidence still applicable:
- FAIL, BLOCKED, interrupted, and NOT RUN checks:
- Review findings and current dispositions:
- Evidence invalidated by a later source, candidate, target, or process change:
- In-flight or externally visible operations that must not be duplicated:

## Next action and authority

- Next concrete action:
- Expected observable result:
- Assigned owner:
- Already authorized actions:
- Actions requiring a new decision:
- Missing prerequisite or access:
- Conditions that require returning to leadership:

## Receiver verification

- [ ] Verify repository, branch, revision, and working-tree state.
- [ ] Open the authoritative process source and confirm its effective date.
- [ ] Confirm whether later guidance applies to work already in progress.
- [ ] Reconcile conflicts before affected implementation, review, QA, or release.
- [ ] Verify that earlier evidence still matches the candidate, target, and process.
- [ ] Preserve unrelated work and existing authorization boundaries.
- [ ] Accept ownership and identify the first observable next action.

## Handling a later directive

Classify a new directive before changing course:

| Directive type | Response |
| --- | --- |
| Clarification | Apply it without restarting unaffected work |
| Task scope or expected-behavior change | Reconcile the task contract and affected evidence before continuing |
| Process change explicitly applying to current work | Update this handoff and rerun only affected gates |
| Future-only operating change | Record it for later tasks; do not disrupt this task |
| Conflict or unclear retroactivity | Ask the decision owner which source wins |

Keep filled work-project handoffs private. Do not include credentials, internal
links, raw conversations, proprietary details, or evidence that the receiver is
not authorized to access. Review any public adaptation against the
[publication boundary](../docs/privacy.md).
