# Use-case document — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Use-case document
path: governance/use-cases/use-cases.md
what: End-to-end flows — actors, steps, outputs, exceptions — each satisfying named requirements.
subsystem: data layer · knowledge records
pattern: A — item register
confidential: yes — the product's workflows
built-with: create-use-case-doc
created-by: create-use-case-doc
changed-by: modify-use-case-doc
reviewed-by: review-use-case-doc (dispatched by run-tier2-review)
read-by: create-architecture-doc, review-architecture-doc, create-eval-set
owns: UC-nnn
references: REQ-nnn
size: — (set when the record is made real)
```

## Purpose

Describes **how** requirements are satisfied end to end — who does what, in what order, producing
what — without restating them. The bridge from requirements to sequence diagrams, eval cases that
test flows, and the demo story.

## What it accomplishes

Exposes requirements that are missing (a step no requirement covers) or orphaned (a requirement no
flow uses), and gives tests and demos a shared script.

## How to build it

With **`create-use-case-doc`** once requirements exist: identify actors from the requirements and
transcripts; one use case per significant flow; link each step to its `REQ-nnn`; mark preliminary;
review with `review-use-case-doc`.

## What it looks like

```markdown
### UC-004 — Close the day and raise an alarm
status: reviewed · reviewer: log YYYY-MM-DD · satisfies: REQ-021, REQ-024, REQ-030
Actors: scheduler, supervisor
Preconditions: readings received for the day; cut-off hour reached
1. The scheduler computes the calculated balance (REQ-021) …
2. A difference above tolerance writes an alarm to the audit log (REQ-024) …
3. The supervisor opens a follow-up with probable cause (REQ-030) …
Postconditions: the day is closed; the alarm awaits follow-up
Exceptions: readings missing → the day is marked not checkable, not "within tolerance"
```

## How it is checked

Each step cites a REQ; each REQ with user-visible behaviour appears in some flow (judgment); independent review per change.
