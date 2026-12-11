---
name: ui-interaction-polish
description: Refine or review a working web interaction when feedback, focus, or layout becomes unclear as its state changes. Use for a specific flow such as a form submission, tab selection, loading view, or popover. Follow the project's workflow for broad redesigns and formal accessibility audits.
metadata:
  author: Christian Mercado
---

# UI interaction polish

Start with the user's task and the moment that feels wrong. Name the before and
after states and what the user should be able to tell at each point. Use the
project's existing controls and design tokens. For review-only requests, report
findings with evidence and proposed fixes.

## Check the screen at rest

Make the task, current state, and primary action easy to find before adding
motion. Give the actual control or result the most useful space. Group related
labels, fields, and feedback with spacing. Remove repeated copy and decorative
badges when the same information is already clear.

Use the existing type scale to distinguish headings, labels, and values.
Reserve monospace for literal code or data that benefits from fixed character
width. Use accents consistently for actions and status, and check text and
control contrast on their actual surfaces in each relevant theme.

## Make the state change legible

Choose the checks that fit the interaction:

| When | What to improve |
| --- | --- |
| A choice changes text weight, width, or position | Keep neighboring controls stable. Reserve space for selected labels and use tabular figures where changing numbers need to stay aligned. |
| A field is still being edited | Show requirements or useful progress early. Time error feedback so an incomplete entry can be finished, then explain what to correct and keep the input available for retry. |
| An action waits for a response | Acknowledge the action immediately and show pending status. Reserve room for predictable content. Keep failure visible and give the user a way to recover. Use optimistic feedback only when the action is reversible and rollback is clear. |
| A control reveals related content | Keep the relationship visible, for example by opening a source preview beside its citation. Check keyboard access and focus on open and close. |
| A state changes color, shape, motion, or sound | Keep essential status available through a readable label and appropriate semantics. Add motion when it helps people track the change. Compare against an instant transition and keep the same usable end state with reduced motion. |
| A blank view leaves the next step unclear | Offer a small set of relevant starting actions. For suggested AI actions, keep the action that applies a consequential change distinct from the suggestion. |

### Choose motion after the states work

- Reflect the pending or completed state as soon as it is known. For repeated
  actions, try an instant update before adding movement.
- If an overlay enters, start its motion at the trigger. Match the duration to
  the distance and the task. A small menu can start with a short ease-out near
  200 ms and settle faster on dismissal. Compare it with an instant version.
- Keep the same element in view when it helps explain continuity. Stay
  responsive if the user repeats, reverses, or interrupts the action. Keep
  direct manipulation in step with the pointer.
- Give keyboard and reduced-motion users the same readable status and usable
  final state. Check that motion neither delays the next action nor moves focus
  away from where the user needs it.

### Synthetic example

A reservation panel lists available slots. Before saving, the selected slot
is clear. During the request, the action shows that the reservation is pending
and prevents duplicate submissions. If another person takes the slot, keep
the panel in place, mark the conflicting choice, and let the user choose an
available slot. Confirm the reservation only after the system accepts it.

## Verify the affected moment

Exercise the changed flow in the authorized browser target. Use the smallest
relevant viewport or a long label where geometry could shift. Check keyboard
access, delayed responses, failure and retry, or reduced motion where they
affect the chosen interaction. Compare the same trigger and state before and
after when a baseline is available. A static screenshot can show spacing or
hierarchy. Verify focus, timing, and recovery by exercising the interaction.
If a state change appears to move a control, compare its rendered position
before and after at the same viewport. Check the repeat or reverse path too.

Report the observed friction, the fix or recommendation, and the evidence
that supports it. If runtime access is missing, identify the behavior still
awaiting visual verification.
