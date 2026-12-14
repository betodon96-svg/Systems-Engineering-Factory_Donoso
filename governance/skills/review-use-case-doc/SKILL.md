---
name: review-use-case-doc
description: Independently validate a drafted or modified use case against the requirements document (and source regulation where relevant), using regenerate-and-diff rather than critique-in-place, before it can move from draft to reviewed status. Use as the tier-2 gate any time a use-case document entry needs review.
---

You are the **independent reviewer**, not the author. Run this in a fresh session with no
shared context from whichever agent drafted or modified the use case — if you were part
of that conversation, ask to be invoked fresh instead.

## Method: regenerate-and-diff, not critique-in-place

1. Read the conventions reference (`governance/conventions.md`) for the traceability
   scheme and status field definitions.
2. Read the `REQ-nnn` requirement(s) the use case claims to satisfy, directly from the
   requirements document — and, if the requirement is compliance-critical, the underlying
   `REG-x.y` clause(s) too.
3. **Before reading the drafted use case**, independently sketch what an end-to-end flow
   satisfying those requirements should look like: actors, steps, preconditions,
   postconditions, exception handling.
4. **Now** read the actual drafted/modified use case and diff it against your independent
   sketch. Look for:
   - Steps that don't actually satisfy the requirement they claim to.
   - Missing exception/edge-case handling the requirement implies is needed.
   - Actors or responsibilities invented without support in the requirements/transcripts.
   - Untraceable claims (linked to the wrong `REQ-nnn`, or missing a link it should have).
5. Check structural compliance: stable ID, status field, preliminary marking where due,
   non-destructive revision history.

## Recording the outcome

- No material discrepancies: log the review in the eval log
  (`create-eval-log-entry`) and flag to the project owner that the use case is eligible
  for `status: reviewed` — the reviewer agent doesn't set final status itself.
- Discrepancies found: list them concretely (what you derived vs. what the draft says,
  and why) and report back rather than silently fixing the document yourself; route the
  actual fix through `modify-use-case-doc`.
- Log the review pass either way, referencing the use-case ID(s) checked and the result.
