# Consolidated review findings — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Consolidated review findings
path: governance/evals/review-findings-YYYY-MM-DD.md
what: After a batch of reviews: every finding in one table, deduplicated, with severity, proposed disposition and the owner's ruling.
subsystem: data layer · verification records
pattern: one file per batch; rulings appended
confidential: yes — defects of the product
built-with: no Skill — a candidate
created-by: producer after a review batch
changed-by: producer, recording the owner's rulings
reviewed-by: none
read-by: update-roadmap, build-status-deck
owns: decision IDs (D1, D2, …)
references: eval logs, REQ-nnn, MODULE-x
size: — (set when the record is made real)
```

## Purpose

When many reviews return at once, the owner needs one place to rule on all findings, not fifteen logs.

## What it accomplishes

Deduplicates findings shared across modules, separates defects from decisions, and records each ruling — the input for fixes and for the requirements.

## How to build it

By hand: read every log of the batch (the logs, not their summaries); one row per distinct finding
with the logs that raised it; propose a disposition (fix here · upstream · owner decision); present
the decisions with their options; record each ruling as `D<n>` and carry it into the records.

## What it looks like

| Finding | Raised in | Severity | Proposed disposition | Ruling |
|---|---|---|---|---|
| Alarm tests assert "some alarm", not the exact set | 3 module logs | M | fix in each eval set | — |
| Read-only role can reach an admin page | web-app log | H | fix here | — |
| Opening balance at go-live undefined | balance log | — | owner decision | D4: measured, YYYY-MM-DD |

## How it is checked

Every finding of every log in the batch appears once; every ruling is found in the record it changes.
