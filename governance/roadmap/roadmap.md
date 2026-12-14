# Roadmap — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Roadmap
path: governance/roadmap/roadmap.md
what: The living plan and status: milestones, status dashboard, Now / Next / Later, test data, risks routed to who can move them.
subsystem: data layer · status records
pattern: edited in place; every change gets a revision row with its reason
confidential: yes — the product's plan and status
built-with: create-roadmap
created-by: create-roadmap
changed-by: update-roadmap (always, at the end of any work), log-open-issue (risk lines)
reviewed-by: none (internal consistency with requirements and architecture)
read-by: operating-manual (session start), update-module-doc, build-status-deck, generate-synthetic-data (test data)
owns: milestone definitions; the status dashboard
references: MODULE-x, REQ-nnn
size: — (set when the record is made real)
```

## Purpose

Answers "where are we relative to shipping, and what's next" — the question no other record
answers. Read at every session start; the source of every figure in a status deck.

## What it accomplishes

- Falsifiable milestones ("done" means X, checkable), not dates that are fiction three weeks out.
- One dashboard every derived view copies from — so decks and module pages agree.
- Risks routed to **who can move them** (owner, client, authority, carried defects).

## How to build it

First version with **`create-roadmap`**; then **`update-roadmap`** at the end of every piece of work:
bucket moves in place, a revision row saying why. Refresh dashboard figures from the suite and the
requirements before any deck.

## What it looks like

```markdown
## Revision history
| Rev | Date | Change |
| 22 | YYYY-MM-DD | Walkthrough video; no product change |
## What "done" means
Demo (met) → Pilot: one real site, one real month, files the authority would accept → Validated:
the authority accepts a filing → Market-ready
## Status dashboard — as of YYYY-MM-DD, commit abc1234
| Modules built | Requirements done | Tests | Reviews owed |
| 8 of 10 | 40 of 120 | 300 | 3 |
## Now · Next · Later   ## Test data   ## Risks / open items
```

## How it is checked

The dashboard's date is not older than the last product or requirements commit; figures match the suite (`--collect-only`) and the requirements count; module pages agree with it.
