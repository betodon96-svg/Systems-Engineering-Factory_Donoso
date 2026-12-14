# Product README — build, test, demo — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Product README — build, test, demo
path: product/README.md
what: How to build the product's environment from nothing, run the suite on the mandated stack, and bring up the demo.
subsystem: product workspace (read by the harness)
pattern: edited with the code
confidential: yes — product stack and commands
built-with: no Skill — development
created-by: development
changed-by: development
reviewed-by: review-deployment-config
read-by: stand-up-demo, build-demo-video, build-walkthrough-video
owns: —
references: —
size: — (set when the record is made real)
```

## Purpose

The commands behind the operating Skills: a Skill states what must be true; this file holds how to get there on this stack.

## What it accomplishes

Any session — or person — can go from an empty container to a running, tested demo without tribal knowledge.

## How to build it

Write it as the setup script grows: one section each for setup, tests, demo, and the failures that look like something else (e.g. a database not started looks like a broken suite).

## What it looks like

```markdown
## Setup — ./setup.sh (idempotent)
## Tests — run against the mandated database, never a substitute
## Demo — ./setup.sh --demo; credentials in a private, git-ignored file
## Known misleading failures
```

## How it is checked

A fresh container reaches a passing suite and a serving demo by following only this file.
