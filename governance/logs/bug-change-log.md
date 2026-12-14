# Bug / change log — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Bug / change log
path: governance/logs/bug-change-log.md
what: Every bug found and every change decision not captured by a document's own history: what, why, affected IDs and commits, status and how the fix was verified.
subsystem: data layer · decision records
pattern: append-only
confidential: yes — the product's defects
built-with: create-bug-log-entry
created-by: create-bug-log-entry
changed-by: create-bug-log-entry
reviewed-by: none
read-by: modify-requirements-doc, modify-eval-set
owns: —
references: REQ-nnn, EVAL-nnn, UC-nnn, MODULE-x, commit SHA
size: — (set when the record is made real)
```

## Purpose

The defect history, cross-linked to the requirement it violated and the case that now reproduces it.

## What it accomplishes

Each bug leaves a permanent regression case and a trail an auditor can follow from symptom to fix.

## How to build it

**`create-bug-log-entry`** whenever a bug is found or a change decision is made outside a document's own revision history; the fix itself goes through the matching `modify-*` Skill.

## What it looks like

```markdown
## YYYY-MM-DD — Demo reset failed on protected daily submissions
What: the reset deleted reports before their submission records → integrity error.
Why found: public demo rebuild. Affects: MODULE-simulator, SIM-16 (new) @ abc1234.
Status: fixed — SIM-16 reproduces it and passes.
```

## How it is checked

Each fixed entry names the case that reproduces it; that case exists in an eval set.
