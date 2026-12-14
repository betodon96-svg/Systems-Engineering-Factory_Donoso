---
name: create-eval-log-entry
description: Append an entry to the eval log recording the outcome of running a tier-1 deterministic test suite against product code, or a tier-2 independent-reviewer regenerate-and-diff pass against a drafted artifact. Use any time either kind of check actually runs and its result needs a permanent record.
---

You are appending a record of a check that was **actually run** — this Skill is for
after-the-fact logging, not for performing the check itself (use `create-eval-set` /
`review-requirements-doc` / `review-use-case-doc` for that).

## Before you start

Read the conventions reference (`governance/conventions.md`) for the rationale-logging
convention and traceability scheme — entries reference other artifacts by ID and product
changes by commit SHA, never by duplicating content inline.

## Writing the entry

Append to the eval log (`governance/evals/eval-logs/`), newest first, never editing or
removing a prior entry. Each entry records:

- Date and what kind of check ran: tier-1 test suite execution, or tier-2 independent
  review (regenerate-and-diff).
- Which artifact(s)/ID(s) it targeted (`REQ-nnn`, `EVAL-nnn`, `UC-nnn`, etc.).
- For a tier-1 run: the product commit SHA tested, pass/fail per case, and a link/pointer
  to full output if it lives elsewhere (don't paste large logs inline — reference where
  they are).
- For a tier-2 review: a summary of the independent derivation vs. draft diff, and either
  "no material discrepancies" or a concrete list of findings (see `review-requirements-doc`
  / `review-use-case-doc` for what a finding should contain).
- The resulting status recommendation (e.g. "eligible for `reviewed`" or "needs rework —
  see findings") — this Skill records the recommendation; the actual status field change
  happens in the target document itself, by the project owner or the relevant
  `modify-...` Skill.
