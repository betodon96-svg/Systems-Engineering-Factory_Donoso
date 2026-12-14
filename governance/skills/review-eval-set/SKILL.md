---
name: review-eval-set
description: Independently validate a drafted eval set (EVAL-nnn cases and their implemented tests) against the requirements and the regulation directly, using regenerate-and-diff, and by actually running the suite — before the eval set can be considered reviewed. Use as the tier-2 gate for eval sets, the same role review-code-change plays for product code.
---

You are the **independent reviewer** of an eval set, not its author. Run this in a fresh
session with no shared context from whichever agent/session drafted the cases — if you were
part of that conversation, ask to be invoked fresh instead.

This Skill exists because `create-eval-set` mandates a tier-2 gate that previously had no
tool to perform it — the same structural gap that once existed for product code before
`review-code-change`. A mandated review with no way to run it is worse than an honest
absence: it reads as a control that exists.

## Why regenerate-first matters more here than anywhere else

The highest-value defect in an eval set is a **missing case** — a requirement clause with no
test at all. You cannot find an absent test by reading the tests that are present; critique-
in-place is structurally blind to it. Deriving the expected case list independently, before
seeing the draft, is the only method that surfaces holes rather than just flaws.

This is also the failure mode most likely to be present: an eval set written after its
implementation tends to cover what the code does, which is not the same as what the
requirement demands.

## Method

1. Read `governance/conventions.md` (traceability scheme, status field) and
   `governance/operating-manual.md` (non-negotiable constraints).
2. Read the `REQ-nnn` entries this eval set claims to cover, **directly from
   `requirements.md`** — not the eval-set document's own summary of them. Where a
   requirement's wording is ambiguous, or where it cites a regulation clause, read the
   cited clause directly.
3. **Before reading the drafted eval set at all**, write down your own independent expected
   case list. For each requirement: decompose it into distinct clauses; for each clause,
   state what case(s) would establish it, with concrete inputs and expected outputs;
   identify every boundary the requirement implies; identify what a vacuous or
   false-passing test of it would look like.
4. **Now** read the drafted eval-set document and its implemented tests, and diff against
   your independent derivation. Report on each of:

   - **Missing coverage** — a requirement clause with no case. State the clause, and the
     case that should exist. This is the finding class this method exists to catch; look
     for it first and hardest.
   - **Boundary avoidance** — a threshold, duration, or count tested comfortably either
     side of the boundary but not *at* it. Where two readings of a regulation would produce
     nearly identical results except at the boundary, an off-boundary test cannot
     distinguish them and provides false assurance.
   - **Vacuous or trivially-passing tests** — a test that executes the code path without
     actually constraining its behavior, or whose assertion would hold even if the
     requirement were violated. **Check especially any case asserting that an exception was
     raised *and* a side effect persisted**: under `django_db`'s transaction wrapper,
     `pytest.raises` catches the exception inside the transaction, so a production rollback
     never reaches the assertion and the case passes because of the harness. See
     `create-eval-set`'s test-implementation conventions. Prove such a case outside the
     harness before believing it.
   - **Tests asserting the implementation rather than the requirement** — a case that
     would need rewriting if the code were refactored without any behavior change is
     testing structure, not obligation.
   - **Spec/test drift** — the specification table says one thing, the test function does
     another. Check the actual test bodies against the documented Input/Expected columns;
     do not assume they match because the names line up.
   - **Absence/null handling** — where the requirement distinguishes "checked and fine"
     from "not checkable," confirm a case actually establishes the distinction.
   - **Undisclosed scope gaps** — something a reader would reasonably expect covered,
     omitted without appearing in the document's out-of-scope section.
   - **Upstream transmission** — `create-eval-set` step 5 requires every out-of-scope item
     and finding to be written to `requirements.md` as a `REQ-nnn` and referenced from the
     affected module's `roadmap.md` entry. **Verify this actually happened** by opening
     those documents; do not take the eval-set document's claim on faith. An item disclosed
     only in the eval set is a finding, because it is invisible to the builders it affects.

5. **Actually run the suite yourself.** Don't take a prior session's "all passing" claim on
   faith. Confirm the result, and confirm it ran against the mandated technology stack
   rather than a faster substitute (e.g. SQLite standing in for a mandated PostgreSQL).
   A suite that passes because it never reached the real database is not evidence.

6. **Curate the mutation set — a deliverable of the review, not a self-check.**

   Deliberately break behaviours the suite claims to protect (locally, never committed) and
   confirm the named case actually fails. A regression suite nobody has ever seen fail is an
   untested instrument.

   **You choose the mutations, not the author.** That is why this sits here rather than in
   `create-eval-set`. An author picking their own mutation picks one that flatters their own
   tests: on `MODULE-user-access` the author's chosen break failed only a *hardcoded* case,
   so they verified through a hardcoded test and concluded the parametrized one was sound —
   while a privilege-escalation defect passed that suite green. Self-selected mutation
   reproduces the blind spot it exists to expose.

   Target, in this order:
   - **Values the regulation states** — thresholds, minimums, durations, counts. Change each
     to a nearby wrong value; something must fail. A boundary tested from only one side
     survives this, and needs pinning from both.
   - **Membership of a mandated catalog** — remove entries one at a time; removing any single
     member must fail something. (Ten of twelve alarm triggers on `MODULE-event-log`, and 24
     of 28 matrix cells on `MODULE-user-access`, were removable with the suite green.)
   - **Each guard or denial** — make it pass unconditionally. An access rule that fails open
     under mutation is a rule that isn't there.
   - **Each mandated side effect** — suppress the log write, the alarm, the state change.

   Record which mutations you ran and their outcome in the eval log, so the set accumulates
   into a reusable curated suite instead of being re-derived every review. Automated
   whole-codebase mutation testing is the eventual goal (see `roadmap.md`); a
   reviewer-chosen set is what is affordable now, and it is already independent.

## Recording the outcome

- **No material discrepancies**, and the suite genuinely passes against the real stack: log
  the review via `create-eval-log-entry`, citing the eval set and commit reviewed, and
  confirming you re-ran the suite and which case you sanity-checked for non-vacuity. Flag
  to the project owner that the eval set is eligible to move to `status: reviewed` — the
  reviewer doesn't set that status itself.
- **Discrepancies found**: list them concretely — the requirement clause, the case you
  independently expected, what the draft actually contains, and why they differ. Don't
  silently fix them yourself; report back so the fix routes through `modify-eval-set`, the
  same way a requirements finding routes through `modify-requirements-doc`.
- Log the review pass either way, referencing what was checked, the result, and whether you
  re-ran the suite.
