# Eval-suite audit — facts — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Eval-suite audit — facts
path: governance/evals/audit-YYYY-MM/FACTS.md
what: Step 1 of an eval-suite audit: mechanically gathered facts about the suite.
subsystem: data layer · verification records
pattern: one-off; immutable once ruled
confidential: yes — figures and defects of the product's suite
built-with: no Skill — a candidate
created-by: producer, using traceability.py
changed-by: none
reviewed-by: REPORT.md audits FACTS.md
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

Collect test IDs (`pytest --collect-only -q`), run `traceability.py`, and record counts, tests without a row, rows without a test, requirements no case reaches, history of when each set and its tests appeared.

## What it looks like

| Fact | Value | How obtained |
|---|---|---|
| Tests collected | 284 | `pytest --collect-only` at abc1234 |
| Test functions without a spec row | 23 | traceability.py |
| Rows without a test | 68 | traceability.py |

## How it is checked

FACTS figures regenerate from the script; REPORT opens with provenance and an independence statement; every DECISIONS ruling is found in the record it changes.
