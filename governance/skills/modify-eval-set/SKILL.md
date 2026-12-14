---
name: modify-eval-set
description: Update existing eval/test cases (EVAL-nnn) following a requirement change, a bug that revealed a gap in test coverage, or a correction to a previously wrong expected result. Use when eval cases already exist and need to change, never for drafting a requirement's first cases.
---

You are changing **existing** eval cases, not drafting the first set for a requirement —
use `create-eval-set` for that.

## Before you start

1. Read the conventions reference (`governance/conventions.md`) for the baseline/change
   control rule and rationale-logging convention.
2. Identify exactly which `EVAL-nnn(a/b/…)` case(s) are affected, and why: a linked
   `REQ-nnn` changed (cite its revision), a bug in production revealed missing coverage
   (cite the bug log entry), or a case's expected result was itself wrong (cite how that
   was discovered).

## Making the change

1. Append a new revision entry to the affected case(s) rather than silently editing the
   expected result — record date, author, what changed, and why, per the logging
   convention. If a bug revealed the gap, add a new case reproducing it rather than only
   fixing the existing one, so the regression suite would have caught it.
2. Reset `status` to `draft` and reapply preliminary marking on any case whose expected
   behavior changed — it needs to clear tier-2 review again before `reviewed`.
3. Keep the `EVAL-nnn` numbering scheme intact: if you're adding a new case for an
   existing requirement, use the next unused letter suffix; don't renumber existing cases.
4. Keep the specification table and the test code in sync. If the expected behavior
   changed, both the documented Input/Expected columns and the test body change together —
   a spec table describing behavior the tests no longer implement is worse than no table.

## Push findings upstream (mandatory, not optional)

The same rule `create-eval-set` step 5 imposes applies to every change made here. **An
eval-set document is not a valid final home for an open item** — it is too granular to be
read by the builders of other modules, so an item that lives only here is invisible exactly
to the people who need it.

If this change surfaced or altered an unresolved question, a missing input, or a decision
someone must make, write it to `requirements.md` as a `REQ-nnn` open item via
`modify-requirements-doc`, and reference that ID from the affected module's `roadmap.md`
entry via `update-roadmap`. Point to the ID; never restate its text — a second copy is what
causes drift. If a previously-transmitted item is now resolved, close it at its source in
`requirements.md` rather than only removing it from here.

State in the eval-set document where each item was transmitted, so a reader can verify the
transmission rather than trusting that it happened.

## After the change

Flag that the modified/added case needs another tier-2 independent-reviewer pass
(`review-eval-set`) before it can move past `draft`. If the trigger was a production
bug, make sure there's a corresponding `create-bug-log-entry` recording it, cross-linked
by ID.
