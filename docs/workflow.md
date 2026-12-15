# How I work with AI

This is my current working approach, revised after real mistakes. It is guidance I
apply with judgment, not proof that every past task followed it perfectly.

## 1. Define the outcome

Start with the behavior someone needs and the conditions under which it should
hold. Identify scope, constraints, and a way to observe success. Clarify a material
decision; resolve routine implementation details through the existing project.

Separate investigation, planning, implementation, testing, and publication
authority. A request for a QA plan ends with the plan. I review it before anyone
writes acceptance tests, creates fixtures or runs cases. Execution also needs
authorization. If I change one expectation, the team can continue unaffected
cases under the original approval.

I keep the agreed work in order in chat. A correction changes the affected item
immediately. A new request joins the queue unless I change priorities or cancel
something. When a check is blocked, Beans keeps it open and continues independent
work. If several decisions need my input, I take the hardest to reverse first.

## 2. Inspect the owning source

Read applicable repository instructions, the current implementation, affected
callers, and relevant tests. Where a project already has a code relationship graph,
use it to orient the investigation, then verify against current source. A stale
index or a prior conversation is a lead, not runtime evidence.

For a bug, identify the trigger and failure mechanism. If the original user
sequence is unknown, say so rather than inventing a reproduction. The
[investigation guide](issue-investigation.md) explains how to compare hypotheses
and distinguish reproducing a symptom from establishing its cause. Use the
[investigation record](../templates/investigation-record.md) when durable private
notes will help.

## 3. Make a bounded change

Handle a focused task directly. For separate implementation surfaces or a useful
independent perspective, assign a specialist clear ownership, allowed actions,
requirements, evidence, and a deliverable. Avoid overlapping writers and nested
coordination. Keep the existing dependencies when they are sufficient.

Match definition and review effort to the changed behavior rather than the ticket
label or line count. A clear, localized change with minor bounded risk can stay
direct. Ordinary feature and bug work with meaningful regression risk benefits
from a concise reviewed spec and one independent behavior/maintainability review.
Authorization, sensitive data, migration, broad contracts, difficult recovery,
or a material UI journey need deeper definition and the independent perspectives
implicated by those boundaries. Security and UI/UX reviews are conditional, not
default ceremony.

Use the conversation for a small task. When work needs a durable record, keep
scope, decisions, evidence, and next action together in one private checkpoint;
link existing plans or logs instead of copying them into parallel status files.
Use only the template sections the task needs. A specialist should resolve a
specific uncertainty or own a separate deliverable.

The [coordination guide](execution-modes.md) describes reviewable slices and how
to change coordination while retaining task obligations.

For consequential changes, inspect failure and recovery behavior before editing
and obtain independent review when available. Disclose when that review is missing.

## 4. Verify the affected behavior

Trace one real response through its actual caller early in a change that spans
boundaries. Then cover the relevant success, failure, restriction, and recovery
cases. Establish test preconditions explicitly and verify the target is safe.

Before a write, I match the branch, revision and local edits to the code the
running service actually loads. I check the database, account, seed scripts and
external substitutes. I reuse running project containers. Creating one, even
indirectly through a test script, needs my explicit instruction.

For permission, default or migration changes, I list the callers before planning
the fix. I define who should succeed and who should be denied, how to isolate the
records and how to recover from a failed setup. I check fresh seeds separately
from existing records and include unaffected roles when their access is at risk.

Match the conclusion to the method:

| Method | Useful evidence | Limit |
| --- | --- | --- |
| Static check | Syntax, types, configured style | Does not execute the user flow |
| Unit test | A rule under controlled inputs | Does not establish HTTP or UI integration |
| HTTP check | Status, response, and relevant stored state | Does not establish browser behavior |
| Browser check | Actual interaction and visible outcome | Does not establish every role or live provider |
| Independent review | A separate assessment of risks and assumptions | Does not replace execution |

A failed assertion is information. Diagnose the product, fixture, locator, or
environment instead of weakening an expected outcome to get a green run. Compare
with an unchanged base under comparable conditions before calling a failure
pre-existing. Rerun affected checks after relevant changes.

Reuse a passing result while its relevant source, setup, and target remain
unchanged. Rerun checks whose inputs changed and preserve required repository
checks; repeated unchanged runs do not add coverage.

### Prefer executable prevention

For a severe or repeated failure whose safeguards are absent or ineffective, fix
and verify the current task first. Then prefer the smallest compatible prevention
mechanism in the owning system: a clearer API or architecture, an enforceable type
or schema, a dependency or static rule, or a focused automated/runtime test. Use
prose for judgment and limits that executable checks cannot establish. Preserve
legitimate cases and keep a proposal provisional when causal evidence is missing.

This preference does not authorize a broad refactor or a new project convention.
The repository's requirements and established architecture remain authoritative.
See [how Lauren Tan's talk informed this revision](lauren-tan-workflow-takeaways.md).

When a performance issue affects execution, the optional
[scheduling guide](resource-aware-execution.md) describes how to adjust
concurrency while preserving required checks and service dependencies.

### Design and review web UI/UX

Use the [FP8 UI/UX Quality Checklist](https://fp8.co/articles/Establishing-Objective-Criteria-for-Good-Taste-in-Web-UI-UX)
when designing, implementing, and reviewing web interfaces. Before building,
identify the user's task and choose criteria that fit the affected flow, such as
clear action hierarchy, consistent controls, keyboard access, or recovery from
failed input. Use the project's design system and accessibility requirements to
decide what the implementation needs to meet.

In review, exercise the affected flow in the browser at relevant viewport sizes
and capture evidence for findings. Connect each finding to the observed behavior,
the affected state, and the impact on the user. Treat the article's layout,
typography, and framework suggestions as guidance. Verify any standards or
framework requirements against their primary sources when they affect a finding.

For material layout, interaction or accessibility changes, an independent
reviewer exercises the flow. A copy edit gets a focused browser check. I include
screenshots in the private handoff with the route, state, viewport, target and
tested revision plus relevant local edits. If safe capture is unavailable, I
mark visual evidence blocked and say what is missing.

## 5. Reconcile and hand off

Compare the final diff with the requested behavior, affected callers, and test
setup. Report what changed, the target and checks, observed results, and limits.
Separate implementation readiness from acceptance completion. Publishing is a
separate authorized action. Before committing, I check both author and
committer. Before pushing, I check the effective destination and the account
authenticated on that transport. I verify the API account separately for a
repository write. I stop if any identity is wrong or unknown.

End with the next action, who owns it and what they need. If all agreed work
and checks are complete, say that the queue is clear.

### Review after creating or updating an MR

After creating a merge request (MR / pull request), or pushing commits to an
existing one, review it again before handing off. Use the current MR head and
target branch: inspect the complete diff, the newly pushed changes, reviewer
comments, unresolved threads, and available automated review and CI results.
Earlier approval does not establish that the updated candidate is ready.

Address valid concerns within the authorized scope, rerun affected checks, and
review the resulting diff again. If a finding needs no change, record the reason
and supporting evidence in the handoff. Keep unresolved concerns, pending checks,
and unavailable reviews visible; do not describe them as passed or resolved.

Each authorized push starts another review pass. Continue until no actionable
findings remain and required checks pass, or report the concrete blocker.
Preserve independent review requirements and distinguish self-review from a
separate assessment. Creating an MR does not authorize later commits, pushes,
review replies, or thread resolution; follow the user's existing authorization.

For work that spans sessions, update one private checkpoint with current state and
the next action. On resume, verify the branch, files, and evidence before relying
on it. The [checkpoint template](../templates/checkpoint.md) supports that record.
Summarize the outcome in the handoff and link the evidence already recorded.
For transfer to another coding tool, use the [handoff guide](cross-tool-handoffs.md)
and its receiver checks.

## Keep specialized instructions conditional

Keep shared purpose, safety boundaries and routing in a skill's entrypoint.
Substantial procedures needed only for a particular task can live in references
with explicit read-before-use conditions. Move the procedure together with its
route so required checks remain discoverable. A shorter entrypoint alone does
not establish a better workflow or lower token use.

My installed verification skill now uses this structure for API/client target
preparation and permission/default/migration work. The
[interactive explanation](workflow-changes/index.html) distinguishes the activated
loading change from existing delivery rules and evaluation tooling. It is a
public adaptation, not an export of installed instructions.

## Evaluate a workflow change

Before adopting a new or revised skill, define the behavior it should improve and
the requirements it must preserve. Compare representative cases, including
missing prerequisites, conflicting evidence and interruption. The
[skill evaluation guide](skill-evaluation.md) and
[evaluation record](../templates/skill-evaluation.md) describe the method. The
guide records one bounded synthetic comparison and its unresolved findings;
neither the method nor that comparison establishes improved productivity.

The [measurement guide](workflow-measurement.md) and
[task outcome record](../templates/task-outcome.md) describe how to collect
quality and effort observations before making efficiency claims.
