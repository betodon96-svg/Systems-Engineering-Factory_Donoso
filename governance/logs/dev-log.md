# Dev log — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Dev log
path: governance/logs/dev-log.md
what: Decisions with their reasoning, and lessons, that no other record holds — newest first, pointing at commits and IDs for the rest.
subsystem: data layer · decision records
pattern: append-only
confidential: yes — the project's history
built-with: create-dev-log-entry
created-by: create-dev-log-entry
changed-by: create-dev-log-entry
reviewed-by: none
read-by: build-status-deck (since the last edition), run-tier2-review (surprising results)
owns: —
references: commit SHA, REQ-nnn, MODULE-x
size: — (set when the record is made real)
```

## Purpose

The **why** of the project. Commits say what changed; revision rows say what an item became; the dev
log says why a direction was taken and what was learned — written for a reader with none of today's
context.

## What it accomplishes

- Decisions survive the conversation they were made in.
- Lessons become rules: the reasons behind the Skills' rules start as dev-log entries.
- A deck's "since the last edition" slide is drafted from it.

## How to build it

**`create-dev-log-entry`**, only when a session produced a decision with its reasoning or a lesson no other record holds. Point at commits, IDs and the roadmap; never restate counts or lists, which go stale.

## What it looks like

```markdown
## YYYY-MM-DD — The accumulated figure per equipment is the day's running total
Decision (owner): the figure starts at zero each day and accumulates per movement; lifetime
totals are not required by any clause read. Why: the daily guide asks for the day's traffic; a
lifetime counter would need a history the product does not own. Changed: REQ-0nn rev 3, EVAL-0nn
d–f, report generator @ abc1234, migration 0010. Open: confirm the reading with the authority (REQ-0nn dossier).
```

## How it is checked

Each entry cites the records and commits it explains; no entry restates figures (judgment).
