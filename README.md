# AI Engineering Workflow

**How I use AI to investigate, implement, review, and verify software—while staying accountable for the result.**

I'm [Christian Mercado](https://github.com/mercadochristian), a software engineer documenting practices I've used and revised through real engineering work, including the times the workflow needed correcting.

My focus is engineering judgment: defining the right problem, giving AI useful boundaries, inspecting its output, and knowing what the evidence actually proves.

![A small blob robot moves through five slides on how Lauren Tan’s talk shaped risk-based review, safeguards in code, and verification through real behavior.](assets/workflow-walkthrough.gif)

Watch Lauren Tan’s talk, [“All Code Is Slop (Except Mine)”](https://www.youtube.com/watch?v=O_zcc6Xl12g), on YouTube.

[Open the slides in your browser](https://mercadochristian.github.io/ai-engineering-workflow/workflow-deck/)
and use the arrow keys to advance. [Editable Deckframe source](docs/workflow-deck/index.html).

I'm the Barista: I decide what we're making and when it's ready to ship. Beans the robot coordinates my workflow. Like coffee beans behind every brew, Beans gives the [specialist crew](templates/codex-team-workflow.md#roles) a shared starting point: the same goal, scope, and evidence. Small tasks stay direct. Larger tasks use bounded ownership and one current record.

## Start here: Checking the actual caller

An isolated HTTP check passed, but the browser flow still failed. [Read what I changed in my verification process](case-studies/01-verification-boundaries.md).

## Explore

| What to explore | Where to look |
| --- | --- |
| What changed in the workflow and why | [Workflow changelog](docs/workflow-changelog.md) |
| How I approach a task | [Engineering workflow](docs/workflow.md) |
| How Lauren Tan's talk shaped risk-based review and verification | [From “All Code Is Slop (Except Mine)” to a leaner workflow](docs/lauren-tan-workflow-takeaways.md) |
| What the latest instruction-loading change actually does | [Interactive before-and-after diagram](docs/workflow-changes/index.html) |
| A test failure after a permission change | [Making test preconditions explicit](case-studies/02-explicit-permissions.md) |
| Keeping work coherent across sessions | [Resuming from a verified checkpoint](case-studies/03-context-continuity.md) |
| A small example you can run | [Permission fixtures](examples/README.md) |
| Reusable skills for your own projects | [Shareable engineering skills](skills/README.md) |
| Trying the same task in Codex and Claude Code | [Cross-tool skill walkthrough](docs/cross-tool-walkthrough.md) |
| Investigating an unknown cause | [Issue investigation](docs/issue-investigation.md) |
| Evaluating a workflow change | [Skill evaluation](docs/skill-evaluation.md) |
| Transferring work between tools | [Cross-tool handoffs](docs/cross-tool-handoffs.md) |
| Measuring outcomes and effort | [Workflow measurement](docs/workflow-measurement.md) |
| What AI contributed here | [AI use and evidence](docs/ai-use-and-evidence.md) |

## What changed through practice

- **Verify a real caller early.** A successful isolated request can miss a failure in the actual page flow.
- **Make test setup explicit.** A success test must establish its required permissions rather than inherit them accidentally.
- **Keep unfinished work visible.** Track small tasks in chat. When work spans sessions, verify the source and working tree before updating the same private checkpoint.
- **Separate evidence boundaries.** A unit test, an HTTP response, a browser interaction, and a deployed integration prove different things.
- **Keep uncertainty visible.** A blocked integration remains blocked even when local checks pass.
- **Match process to risk.** Keep small changes direct, add independent review where the changed boundary warrants it, and prefer executable safeguards over more standing prose.

The case studies explain these lessons without publishing private project details. They are retrospective accounts, not independently auditable production artifacts.

## Run the public example

Python 3.10 or newer is required. There are no third-party dependencies or external service calls.

```sh
python3 -B -m unittest discover -s tests -v
python3 -B scripts/check_docs.py
```

The example is original synthetic code illustrating a testing technique. It is not extracted from an employer's application. Passing it establishes the behavior of this example only. See [the example guide](examples/README.md) for its limits.

## Reuse the approach

- [Task brief](templates/task-brief.md): outcome, scope, ownership, and acceptance criteria.
- [Checkpoint](templates/checkpoint.md): current state, evidence, blockers, and next action.
- [Verification report](templates/verification-report.md): checked behavior and honest limits.
- [Investigation record](templates/investigation-record.md): observations, hypotheses, causal evidence, and remaining uncertainty.
- [Skill evaluation record](templates/skill-evaluation.md): comparable trials, observed behavior, and a bounded adoption decision.
- [Tool handoff](templates/tool-handoff.md): ownership, current state, and receiver checks.
- [Process context handoff](templates/process-context-handoff.md): effective leadership process, superseded guidance, conflicts, and task-specific authority.
- [Task outcome](templates/task-outcome.md): observed quality, effort, and comparison limits.
- [Coordination transition](templates/mode-transition.md): retain obligations when tools or coordination change.
- [Portable risk-based Codex workflow](templates/codex-team-workflow.md): proportional Dev, QA, review, verification, and learning guidance.
- [Repository instructions](AGENTS.md): scoped guidance for AI work in this repository.

These are portable adaptations of practices I use, not an export of my private configuration. For a simple task, a short brief in the conversation may be enough.

The [skills guide](skills/README.md) shows how to install the standalone skills in Codex and Claude Code. It includes example requests for project onboarding, issue investigation, behavior verification, QA planning, task context, and work updates. The [cross-tool walkthrough](docs/cross-tool-walkthrough.md) records the first synthetic trial and the remaining Claude Code checks.

Optional guides cover [coordination](docs/execution-modes.md) and [scheduling when local performance is a constraint](docs/resource-aware-execution.md). These describe proposed procedures, not measured improvements or installed controls.

## What I'm still improving

I'm developing a habit of evaluating AI workflows through observable results. I do not have a controlled before/after study establishing productivity, token, or cost savings. I also don't treat a long instruction file or a model name as proof of engineering quality.

My [learning log](docs/learning-log.md) separates adopted practices from planned experiments. The [candidate skills](docs/skill-candidates.md) are future ideas, not implemented capabilities. This repository is a record of applied learning, not a claim to cover every new AI tool or research development.

## Privacy

Private work is described only at the level needed to explain an engineering lesson. Company and customer identities, application code, issue identifiers, internal URLs, credentials, and raw work logs are excluded. See [the publication boundary](docs/privacy.md).
