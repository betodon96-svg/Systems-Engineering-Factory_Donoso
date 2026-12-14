# Module page — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Module page
path: governance/modules/MODULE-example.md
what: A derived summary of one module: status, what it implements, tests, last review, what is missing and who moves it.
subsystem: data layer · status records (derived)
pattern: derived view; carries provenance
confidential: yes — module design and status
built-with: update-module-doc
created-by: update-module-doc
changed-by: update-module-doc
reviewed-by: none — agrees with the roadmap or is wrong
read-by: build-status-deck
owns: —
references: MODULE-x, REQ-nnn, EVAL-nnn, eval logs
size: — (set when the record is made real)
```

## Purpose

The page a developer or reviewer opens for one module. It owns nothing: every line summarises a
central record and says which.

## What it accomplishes

Fast orientation without a second source of truth: if it disagrees with the central records, it is stale by definition.

## How to build it

**`update-module-doc`** at the end of any work that changes the module's state; take test counts from the suite, not memory.

## What it looks like

```markdown
# MODULE-balance-engine — daily balance and alarms
status: built · reviewed YYYY-MM-DD · re-review owed (review plan row 1)
as of: YYYY-MM-DD · code: product/apps/balance/ · eval set: evals/eval-sets/balance-engine.md
*Derived from the requirements (§6, §13), architecture §5 and the roadmap dashboard; if they
disagree, they are right.*
## Where it stands — REQ-021–027 built; 41 tests
## Missing / next
- Re-base after a documented loss (REQ-021 dossier) — moved by: client
- Exact alarm set asserted, not "some alarm" (review finding E9) — moved by: us
```

## How it is checked

Status equals the roadmap row; test count equals `pytest --collect-only` for the module; every bullet names its source.
