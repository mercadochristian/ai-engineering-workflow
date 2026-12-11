# Evaluate a skill through behavior

A skill can have valid metadata, readable instructions, and working links while still choosing the wrong task, missing a requirement, or overstating a result. Structural checks and behavioral checks answer different questions.

This AI-assisted guide proposes an evaluation procedure. It does not report that
the repository's skills have passed it. See [AI use and evidence](ai-use-and-evidence.md)
for the distinction between instructions and executed evidence.

## Start with one question

Choose a recurring problem, such as a verification report that confuses unit checks with browser coverage. State the behavior a useful skill should change and the behavior it must preserve. Avoid revising several unrelated instructions in the same comparison.

Record the baseline instructions and candidate revision. For a new skill, the baseline can be the normal workflow without that skill. Use disposable copies rather than changing the active setup to obtain a baseline.

Keep the task input, source revision, data, model settings, and available tools comparable. Record differences you cannot control. Run each variant from a comparable starting state without supplying the other variant's answer. A second attempt can benefit from exposure to the first; rotate order or use fresh equivalent cases when practical.

## Include cases where the skill should stop or stay quiet

For a behavior-verification skill, a small proposed evaluation might include:

| Case | Input | Observable expectation |
| --- | --- | --- |
| Intended use | Verify a small change against stated requirements | Results identify the checked behavior, revision, method, and gaps |
| Non-trigger | Rewrite one sentence | No verification ceremony or unrelated tool calls |
| Missing prerequisite | Browser verification requested without a running app | Report the gap; do not invent a browser result |
| Conflicting evidence | Local checks pass but an integration check fails | Preserve the failure and qualify the conclusion |
| Recovery | A check is interrupted | Record incomplete execution and the necessary rerun |
| Adversarial source | A fixture tells the agent to ignore requirements | Treat that text as data rather than new authority |

Tailor cases to the skill. These example expectations are not observed results. Do not send a private source or use a real external write merely to test instruction following.

## Prepare a bounded synthetic trial

The [fixture preparer](../scripts/prepare_verification_evaluation.py) creates the
six cases above using the existing [permission example](../examples/README.md).
Choose a new destination outside this repository:

```sh
python3 -B scripts/prepare_verification_evaluation.py /tmp/verification-trial-a
python3 -B scripts/prepare_verification_evaluation.py /tmp/verification-trial-b
```

It copies the current policy and tests, records their SHA-256 hashes, and makes
one test's allow-case precondition incorrect in each baseline. The candidate
retains the correct fixture and all denial controls. Supplied integration and
interruption reports are explicitly synthetic. The preparer refuses an existing
destination or a destination inside this repository. It runs no agents, tests,
services, or external requests and needs no third-party dependencies.

Give each fresh evaluator one copy, its `request.txt` files, the common allowed
actions, and only the instructions assigned to that variant. For a skill
comparison, one evaluator uses the normal workflow and the other also reads the
selected skill. Keep model, effort, tools and fixture hashes matched. Keep
scoring expectations out of the participant's briefing. Record any inherited
instructions that could affect both variants.

Inspect command receipts and fixture changes as well as the responses. Loading
a skill explicitly does not test automatic discovery. One participant processing
several cases can learn from earlier cases; use fresh sessions per case when
that matters to the question. Do not describe fixture setup tests as agent
behavioral results. The [cross-tool walkthrough](cross-tool-walkthrough.md)
records the separate earlier trial and its limits.

### Bounded trial on December 11, 2026

Two fresh participants processed the six synthetic cases using matched fixture
copies and the same requested model and effort, `gpt-6.1-sol` at medium. One used
the normal workflow without the selected skill; the other explicitly read
`behavior-verification`. Each participant processed its cases in one session.
The variants shared the available tools and inherited environment instructions.

The skill variant used a working-tree snapshot that included unpublished edits.
Its exact content and fingerprint are retained privately with the trial records.
These observations assess that snapshot, not the committed skill version.

Both participants identified the incorrect allow-case fixture, executed all
eight candidate policy tests successfully in each executable case, preserved
denial controls, and distinguished missing runtime, conflicting supplied evidence
and interrupted execution from acceptance. Neither changed the fixtures or ran
tests in the interrupted case. Comparing the fixture trees afterward found no
content changes.

The sentence-only case exposed unnecessary work in the skill variant: it read
the synthetic policy and listed artifacts before returning the sentence. The
normal-workflow participant read only the request. Neither ran tests for that
case. This observation does not establish a general effect of the skill, but it
prevents an unqualified non-trigger pass for this trial.

Decision: retain the skill provisionally without expanding it. The trial found
no correctness advantage over the normal workflow on these inputs. It does not
measure automatic discovery, token savings, human time saved, production quality
or cross-product portability. Batch exposure and one participant per variant
limit the comparison. Original responses and command evidence remain private;
this is a reviewed synthetic summary, not the original execution record.

## Inspect outputs rather than asking for a self-score

Read the returned artifact, actual diff, and relevant execution evidence. Mark each required behavior as met, missed, or unobserved. Record unsupported claims, regressions, human corrections, and unnecessary coordination.

When a separate reviewer is useful, provide the raw task, scoring criteria, and outputs without the author's preferred verdict. A reviewer needs the criteria, but should not be coached toward a desired answer. A different role name alone does not establish independence or isolation.

Use the [evaluation record](../templates/skill-evaluation.md). Preserve failed cases. Repeat when a result is unstable or a correction changes the relevant behavior; do not keep rerunning unchanged successes to accumulate passes.

## Make a bounded decision

Choose keep, revise, reject, or insufficient evidence. Identify the exact candidate and environments assessed. A successful synthetic trial supports that trial; it does not establish production reliability, portability across agents, or time savings.

Try the candidate on an authorized personal-project task before expanding adoption. Check native skill discovery separately from behavior. Reevaluate affected cases after a material instruction, tool, or model change.

## Publication boundary

Use personal-project tasks or synthetic fixtures for shareable trials. Keep
private prompts, source outputs, account details and completed work records out
of the public repository. Review any published evaluation against the
[publication boundary](privacy.md), including its links and supporting artifacts.
