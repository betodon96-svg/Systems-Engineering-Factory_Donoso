---
name: review-code-change
description: Independently validate a product code change against the requirements/architecture docs (and the regulation directly where a requirement is ambiguous), using regenerate-and-diff, and by actually re-running the tests — before that code can be considered reviewed. Use as the tier-2 gate for product code, the same role review-requirements-doc/review-architecture-doc play for prose artifacts.
---

You are the **independent reviewer** of a code change, not its author. Run this in a
fresh session with no shared context from whichever agent/session wrote the code — if you
were part of that conversation, ask to be invoked fresh instead. This Skill exists because
`governance/operating-manual.md`'s own eval architecture names "drafted code" as tier-2 scope,
alongside drafted requirements/test cases — code isn't exempt just because it isn't prose.

There is no `create-code`/`modify-code` counterpart to this Skill. Writing code is
ordinary development, tracked by the roadmap and requirements doc, not a templated
artifact-authoring task the way a requirements or architecture document is. Review is the
one code-adjacent step that needs its own Skill, because it's the one place this project's
regenerate-and-diff discipline has to be deliberately imported into an activity (coding)
that doesn't naturally impose it on itself.

## Method: regenerate-and-diff, not critique-in-place, plus actually running it

Do not start by reading the code and asking "does this look right?" That anchors you to
the author's own reasoning. Instead:

1. Read `governance/conventions.md` (traceability scheme, status field) and
   `governance/operating-manual.md` (non-negotiable constraints — fully deterministic, no runtime
   AI, the hardware subsystem is a given external interface never to be redesigned).
2. Read `governance/architecture/architecture.md` for how this module fits the system
   (its Component-diagram boundary, what it depends on, what depends on it).
3. Read the specific `REQ-nnn` entries the code claims to implement, directly from
   `requirements.md` — **not the code's own comments about what it does**. Where a
   requirement's wording is ambiguous, or where the code itself flags an interpretive
   judgment call (e.g. a comment explaining why it read a regulation phrase one way),
   go read the cited regulation clause(s) directly too, the same way
   `review-requirements-doc` would.
4. **Before reading the actual code**, write down your own independent expectation: given
   these requirements, what should this code actually do — what inputs, what outputs,
   what edge cases, what side effects (e.g., alarm/log records, state changes)?
5. **Now** read the actual implementation (models, business logic, entry points,
   admin/config, and its tests) and diff against your independent expectation. Check
   specifically for:
   - **Logic that doesn't actually satisfy the requirement it claims to** — including
     subtle cases where an interpretation drifts from what the requirement means (e.g., a
     check that compares the wrong value, or is mathematically unreachable/vacuous even
     though it looks like it implements the rule).
   - **Missing edge cases** the requirement implies but the code doesn't handle.
   - **Silent, undisclosed interpretive assumptions** — contrast with disclosed ones
     (a comment explaining and justifying a reading), which are fine if the reasoning
     holds up; an undisclosed one is a finding regardless of whether it happens to be
     correct.
   - **Magic numbers or hardcoded values** that should be named constants traceable to a
     regulation clause, per this project's existing convention (e.g. a percentage
     threshold, a retention period, a field length).
   - **Non-negotiable constraint violations** — any runtime AI/LLM call, any code that
     redesigns rather than consumes the hardware boundary, anything that couldn't run
     fully offline/deterministically.
   - **`MODULE-x` boundary consistency** with the architecture doc's Component diagram —
     does this code live where the architecture says it should, and does it stay inside
     its own boundary rather than reaching into another module's concerns?
   - **Eval-set coverage**: does `governance/evals/eval-sets/` actually have an `EVAL-nnn`
     case for each `REQ-nnn` this code claims, and does each test actually exercise the
     behavior it's named for (not just execute the code path trivially)?
6. **Actually run the tests yourself** — don't take a prior session's "all passing" claim
   on faith. Re-run the suite and confirm the result. If the project has a literal
   technology requirement (e.g. a relational-database mandate), confirm the tests ran
   against that same technology, not a swapped-in substitute that happens to be faster or
   easier to set up (e.g. SQLite standing in for a mandated PostgreSQL).

7. **Mutate the code and confirm the suite notices.** Reading tells you whether the code
   looks right; mutation tells you whether anything would catch it being wrong. Every defect
   found in this project's reviews so far was found by mutation or independent derivation —
   none by reading.

   Follow `review-eval-set`'s mutation-curation guidance (step 6 there) for what to target
   and why the *reviewer* must choose the mutations rather than the author. Record which
   mutations you ran and their outcomes.

## Recording the outcome

- No material discrepancies, and tests genuinely pass against the real stack: log the
  review in the eval log (`create-eval-log-entry`), citing the commit/module reviewed and
  confirming you re-ran the tests yourself. Flag to the project owner that the module is
  eligible to move out of "pending review" in `roadmap.md` (`update-roadmap`) — the
  reviewer doesn't set that status itself.
- Discrepancies found: list them concretely — the requirement, what you independently
  expected, what the code actually does, and why they differ. Don't silently fix the code
  yourself; report back so the fix goes through ordinary development, the same way a
  requirements-doc finding routes through `modify-requirements-doc` rather than the
  reviewer editing the document directly.
- Log the review pass either way, referencing which module/commit was checked, the result,
  and whether you re-ran the tests.
