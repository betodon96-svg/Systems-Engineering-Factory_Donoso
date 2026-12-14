# Status deck edition — sources — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Status deck edition — sources
path: communications/presentations/YYYY-MM-DD-status/SOURCES.md
what: Beside each deck edition: the slide-by-slide table of where every figure and screen came from.
subsystem: communications (derived output)
pattern: one folder per edition; immutable
confidential: yes — product status
built-with: build-status-deck
created-by: build-status-deck
changed-by: none
reviewed-by: review-communication (dispatched by run-tier2-review), for editions going outside
read-by: the next edition (since the last edition)
owns: —
references: roadmap dashboard, eval logs, commit SHA
size: — (set when the record is made real)
```

## Purpose

Makes a deck auditable: anyone can check any number on any slide against the repository at a named commit.

## What it accomplishes

Stakeholders see figures that are true on the day shown; an outside edition can be independently checked before it leaves.

## How to build it

Produced with the deck by **`build-status-deck`** (refresh the dashboard first; fresh demo; one generator for all languages).

## What it looks like

| Slide | Content | Source | Commit |
|---|---|---|---|
| 4 | 40 of 120 requirements done | roadmap § dashboard, requirements by status | abc1234 |
| 9 | dashboard screenshot | capture script, fresh demo | abc1234 |

## How it is checked

Every figure on the numbers slides matches its cited source (independent numbers check for outside editions).
