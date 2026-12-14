# Eval-set index — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Eval-set index
path: governance/evals/eval-sets/README.md
what: The list of eval sets, one per module, with the case-ID ranges each holds and their review status.
subsystem: data layer · verification records
pattern: index, edited in place
confidential: yes — names modules and case ranges
built-with: create-eval-set
created-by: create-eval-set
changed-by: create-eval-set, modify-eval-set
reviewed-by: none
read-by: review-eval-set, review-code-change
owns: —
references: EVAL-nnn ranges, MODULE-x
size: — (set when the record is made real)
```

## Purpose

The map of the eval suite: which module's behaviour is specified where, under which IDs, and how far each set has got through its cycle.

## What it accomplishes

A reviewer or auditor finds the specification for any test ID in one step; gaps (a module with no set) are visible.

## How to build it

Add a row whenever `create-eval-set` creates a set; update the status column when a review closes its cycle.

## What it looks like

| Eval set | Module | IDs | Cycle |
|---|---|---|---|
| `balance-engine.md` | MODULE-balance-engine | EVAL-021–027 | reviewed, re-review owed |
| `web-app.md` | MODULE-web-app | WEB-01–19 | specified, review owed |
| `simulator.md` | simulator (demo only) | SIM-01–15 | reviewed |

## How it is checked

Every eval-set file has a row; every module in the requirements has a set or a stated reason why not.
