# Review plan — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Review plan
path: governance/evals/review-plan.md
what: The work queue of owed independent reviews: target, Skills, pin, areas to cover, and the state of run, findings, fixes and re-review.
subsystem: data layer · orchestration
pattern: living; rows updated in place
confidential: yes — names modules and their weak points
built-with: no Skill — written by the producer at the owner's request; maintained through run-tier2-review
created-by: producer, at the owner's request
changed-by: run-tier2-review
reviewed-by: none
read-by: operating-manual (build sequence), run-tier2-review, build-status-deck
owns: review row numbers
references: MODULE-x, REQ-nnn, eval logs, commit SHA
size: — (set when the record is made real)
```

## Purpose

The factory's verification backlog, made explicit. Every built artifact owes a review; this is where
the debt is listed, ordered, and tracked through to the re-review that closes it.

## What it accomplishes

- Turns "we should review that" into a queue a reviewer can be dispatched from (pin, Skill, focus).
- Is the **main control metric**: rows run but not applied, or applied but not re-reviewed, show
  production outpacing verification — the usual open failure.

## How to build it

No Skill yet (a candidate). By hand: one row per module or document owing a review — first
re-reviews of modules fixed but not re-checked, then first reviews by risk, then documents and
deployment. Write the focus as **questions**, not conclusions. Update the row each time
`run-tier2-review` dispatches, returns, is applied and is re-reviewed.

## What it looks like

| # | Target | Skills | Pin | Areas to cover | Run | Findings | Applied | Re-reviewed |
|---|---|---|---|---|---|---|---|---|
| 1 | MODULE-balance-engine (delta since abc1234) | review-code-change, review-eval-set | def5678 | Does every case assert the exact alarm set? Is the cut-off hour single-sourced? | YYYY-MM-DD | 0 H · 1 M · 2 L | — | — |
| 19 | architecture.md rev 14 | review-architecture-doc | 9ab0cde | Does the deployment section reflect the public demo? | YYYY-MM-DD | 1 H · 3 M · 13 L | — | — |

## How it is checked

Count of rows with findings not applied, and applied not re-reviewed — reported in every status deck; target zero.
