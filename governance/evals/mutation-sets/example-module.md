# Reviewer mutation set — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Reviewer mutation set
path: governance/evals/mutation-sets/example-module.md
what: The curated set of deliberate defects an independent reviewer injected into one module, and which case caught each — kept so the set accumulates instead of being re-derived every review.
subsystem: data layer · verification records
pattern: append-only per review
confidential: yes — the product's weak points
built-with: review-eval-set (step 6) and review-code-change (step 7) — recorded today inside eval logs
created-by: review-eval-set, review-code-change
changed-by: review-eval-set, review-code-change
reviewed-by: none — it is review evidence
read-by: create-eval-set (survivors become rows), modify-eval-set
owns: M-nn mutation IDs per module
references: EVAL-nnn, MODULE-x, eval logs
size: — (set when the record is made real)
```

## Purpose

Measures what the test suite actually protects. A suite nobody has seen fail is an untested
instrument; a mutation set is the record of it failing on purpose — chosen by the reviewer, because
an author choosing their own mutation picks one that flatters their own tests.

## What it accomplishes

- Turns "the tests pass" into "the tests catch these 40 specific wrong versions of the code".
- Makes survivors actionable: each surviving mutation is a missing or vacuous case, to be specified.
- Lets the next review re-run the curated set first, then add new mutations, instead of starting over.

## How to build it

During `review-eval-set` / `review-code-change`, the reviewer targets, in order: values the source
states (change each to a near wrong value), members of mandated catalogues (remove one at a time),
each guard or denial (make it pass unconditionally), each mandated side effect (suppress it). For
each: the diff (as a patch or a one-line description), the case expected to catch it, the outcome.
Revert every probe. Copy the table here, appending per review.

## What it looks like

| ID | Mutation | Should be caught by | Outcome | Review |
|---|---|---|---|---|
| M01 | tolerance 0.5 % → 0.6 % | EVAL-021c | caught | YYYY-MM-DD |
| M02 | remove alarm category "inconsistency" from the catalogue | EVAL-024b | **survived** → new row EVAL-024f | YYYY-MM-DD |
| M03 | read-only role check returns True | EVAL-039a | caught | YYYY-MM-DD |
| M04 | audit write suppressed on refused edit | EVAL-021e | caught only outside the transaction | YYYY-MM-DD |

## How it is checked

Each survivor has a new specified case or a recorded reason; the survival rate per module is reported in the next deck.
