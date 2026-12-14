# Eval-suite audit — report — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Eval-suite audit — report
path: governance/evals/audit-YYYY-MM/REPORT.md
what: Step 2: the independent judgement of the suite against the checking regime.
subsystem: data layer · verification records
pattern: one-off; immutable once ruled
confidential: yes — figures and defects of the product's suite
built-with: no Skill — a candidate
created-by: an independent auditor dispatched through run-tier2-review
changed-by: none
reviewed-by: none
read-by: owner; the conventions were amended from it
owns: —
references: EVAL-nnn, REQ-nnn, tests
size: — (set when the record is made real)
```

## Purpose

An audit asks whether the **eval suite itself** can be trusted: are expected values independent of
the code, do the specifications precede or merely index the tests, does anything run the checks
automatically. Three files separate facts, judgement and rulings so each can be challenged on its own.

## What it accomplishes

Evaluates the evaluator — the step the method names as its largest gap (Skills and suites with no evals of their own) — and produces rulings that change the method.

## How to build it

Dispatch an independent auditor like a review: provenance block first; a claim-level audit of FACTS; a classified sample of tests by the source of their expected value; mutation evidence from the logs; compliance per principle (met / partial / not met); prioritised recommendations.

## What it looks like

```markdown
## Executive summary
1. Most cases are strong; reviewers' mutations survived 30 of 120 (25 %)…
## Compliance with the checking regime — met 0 · partial 7 · not met 3
## Recommendations — (1) run suite, Tier 0 and traceability on every commit …
```

## How it is checked

FACTS figures regenerate from the script; REPORT opens with provenance and an independence statement; every DECISIONS ruling is found in the record it changes.
