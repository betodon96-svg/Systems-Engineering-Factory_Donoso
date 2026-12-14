# Research outputs — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Research outputs
path: research/README.md
what: Deep-research reports and the source-cited notes behind them, produced by parallel research agents on questions that need many sources (hosting options, prior art, market).
subsystem: data layer · knowledge records (research)
pattern: one folder of notes + one report per question; immutable once delivered
confidential: yes — the product's options and plans
built-with: no Skill in the repository — the runtime's deep-research procedure
created-by: research agents, synthesised by the producer
changed-by: none — a new question is a new report
reviewed-by: none — claims cite their sources
read-by: owner (decisions), build-status-deck
owns: —
references: external sources (cited)
size: — (set when the record is made real)
```

## Purpose

Answers a question the owner must decide on, from many external sources, with every claim traceable to one.

## What it accomplishes

- Decisions (e.g. where production runs) rest on cited evidence, not memory.
- Notes are kept beside the report, so a later reader can check any claim at its source.
- Sources that could not be reached are named, not silently skipped.

## How to build it

The producer splits the question into independent angles; one research agent per angle searches,
reads and writes a note with a citation per claim; the producer synthesises the report (options,
trade-offs, a recommendation, what could not be verified). Store as `research/notes/<question>/`
and `research/reports/<question>.md`.

## What it looks like

```markdown
# Production hosting options — report
Question · Options compared (table: cost per month, availability, security baseline, data residency)
· Recommendation and why · What could not be verified (hosts unreachable) · Sources
notes/: pricing.md · security-baseline.md · availability.md · residency.md · alternatives.md · operations.md
```

## How it is checked

Every figure in the report cites a note, and every note claim cites a source URL and date (spot-check).
