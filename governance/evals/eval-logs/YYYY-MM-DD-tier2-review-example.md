# Eval-log entry — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Eval-log entry
path: governance/evals/eval-logs/YYYY-MM-DD-tier2-review-example.md
what: The permanent record of one check that ran: a suite run or an independent review — pinned commit, the reviewer's own derivation, the diff, the suite re-run, mutations, recommendation.
subsystem: data layer · verification records
pattern: append-only; one file per run, never edited
confidential: yes — findings about the product
built-with: create-eval-log-entry
created-by: create-eval-log-entry (written by the reviewer under run-tier2-review)
changed-by: none — corrections are new entries
reviewed-by: none — it is the review
read-by: run-tier2-review (routing), update-roadmap, update-module-doc, build-status-deck
owns: finding IDs within the log
references: REQ-nnn, EVAL-nnn, MODULE-x, commit SHA
size: — (set when the record is made real)
```

## Purpose

Evidence that a check ran, what it was pinned to, what the reviewer derived independently, and what
it found — including **null results**. A check with no log cannot be told apart from one that never
ran, and an eval that has never failed cannot be told apart from a tautology without its record.

## What it accomplishes

- Auditable independence: the derivation is written before the draft is opened.
- The stopping rule ("review until a pass returns nothing material") is evaluated on these logs.
- Findings carry enough to be acted on one by one, and to be routed (fix here, or upstream).

## How to build it

Written by the **reviewer**, following **`create-eval-log-entry`**, as the single file it may write
under `run-tier2-review`. The requester copies it unchanged into the working tree and never edits it.
Name: `YYYY-MM-DD-<tier>-<kind>-<target>.md`.

## What it looks like

```markdown
# Eval log — independent review: MODULE-balance-engine (re-review of the delta)
## Revision reviewed — abc1234 (verified: rev-parse, and a file only at abc1234 exists)
## Independent derivation (written before opening the code)
Expected: compute at the cut-off; compare; one alarm per day above tolerance; not-checkable state …
## Diff against the implementation — findings: 3 (0 high, 1 medium, 2 low)
- M1 — EVAL-021b asserts *some* alarm, not exactly one: a duplicate alarm passes. Source REG-3.2.4. Route: fix here.
- L1 — the cut-off hour is a literal in two places … Route: fix here.
- L2 — opening balance at go-live undefined … Route: upstream (REQ-089).
## Suite run — 300 passed on the mandated database (not a substitute)
## Mutations — M01 caught · M02 survived · M04 caught outside the transaction only
## Recommendation — needs rework (M1); could not run: hardware-signal alarms (no signal source)
```

## How it is checked

Each log names its pinned commit and Skill; each finding has a route; the review-plan row cites the log.
