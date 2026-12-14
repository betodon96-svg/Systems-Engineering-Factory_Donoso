# Eval-suite audit — decisions — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Eval-suite audit — decisions
path: governance/evals/audit-YYYY-MM/DECISIONS.md
what: Step 3: the owner's rulings on the audit's recommendations, each with its reason.
subsystem: data layer · verification records
pattern: one-off; immutable once ruled
confidential: yes — figures and defects of the product's suite
built-with: no Skill — a candidate
created-by: owner, recorded by the producer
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

The owner reads the report and rules per recommendation (adopt, adapt, reject, with why); the producer records the rulings and carries them into the conventions and the review plan.

## What it looks like

| Recommendation | Ruling | Why | Carried into |
|---|---|---|---|
| Refuse a test whose spec row came later | rejected | the cycle matters, not the order | conventions §9.2 |

## How it is checked

FACTS figures regenerate from the script; REPORT opens with provenance and an independence statement; every DECISIONS ruling is found in the record it changes.
