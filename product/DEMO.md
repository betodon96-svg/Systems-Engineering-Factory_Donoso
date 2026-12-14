# Scripted client story — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Scripted client story
path: product/DEMO.md
what: The demonstration as a script: roles, steps and what each shows — automated by the QA story, reused for deck screenshots and video recordings.
subsystem: product workspace (read by the harness)
pattern: edited with the product
confidential: yes — the product's functions
built-with: no Skill — development
created-by: development
changed-by: development
reviewed-by: verify-running-app (the story runs end to end)
read-by: verify-running-app, build-status-deck, build-walkthrough-video
owns: —
references: REQ-nnn
size: — (set when the record is made real)
```

## Purpose

One story told three ways — as an automated test, as deck screenshots, as video — so all three show the same truth.

## What it accomplishes

A demo that cannot drift from the product: if a step breaks, the QA story fails before a client sees it.

## How to build it

Write the story a client should see (wrong password refused → a fault injected → its alarm → a follow-up → a role refused → a report generated and opened); automate it step by step with assertions; reuse it in capture scripts.

## What it looks like

```markdown
| # | Role | Action | The client sees | Requirement |
| 1 | anyone | wrong password | refused, attempt logged | REQ-0nn |
| 2 | admin | inject a 1.2 % fault, close the day | the alarm on that day | REQ-021 |
```

## How it is checked

The QA story script exits 0 (verify-running-app step 4).
