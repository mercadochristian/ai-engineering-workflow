# Workflow changelog

## December 15, 2026

This entry records changes to the public guidance. The dates describe publication,
not when each practice began. The examples below are synthetic.

| Decision | Why it matters | Where to apply it |
| --- | --- | --- |
| Keep corrections attached to the original task. | A request to fix a label can arrive while a failed save still needs a retest. Both stay visible. | [Context brief](../skills/work-context-brief/SKILL.md) and [handoff](../skills/work-update/SKILL.md) |
| Limit concurrent assignments and explain effort changes. | Two browser workers editing the same record can invalidate each other's results. A model trial for Beans should leave reviewers unchanged. | [Team workflow](../templates/codex-team-workflow.md#assign-people-and-models) |
| Review acceptance criteria before preparing tests. | A revised expected result needs approval. Fixing a selector only requires rerunning the affected case. | [QA planning](../skills/qa-test-plan/SKILL.md#review-changes-to-the-plan) |
| Check what the running application loads. | Two checkouts can share a commit while only one contains the fix. A test script can also create a new environment without the operator noticing. | [Behavior verification](../skills/behavior-verification/SKILL.md#establish-safe-execution-conditions) |
| Attach visual evidence to the tested revision. | A screenshot of the original form cannot verify a later change to its error state. Keep captures private. | [Browser review](workflow.md#design-and-review-web-uiux) |
| Verify identity at each publication step. | The commit author, Git transport account and API account can differ. | [Repository instructions](../AGENTS.md) and [handoff](workflow.md#5-reconcile-and-hand-off) |

### A handoff after a partial run

> The API retained the edited title after reload. The browser still served the
> previous build, so the narrow-screen error state remains unverified. Beans
> will confirm the served build before Latte repeats the failed-save flow and
> captures the result. The API check remains valid while its inputs stay unchanged.

The [workflow](workflow.md) describes my current practice. The linked skills
are portable instructions. Repository checks cover the synthetic example and
documentation structure. They cannot establish how an agent will follow these
instructions in another project.
