# Open questions — detailed dossiers

```factory-record
record: Open-questions index and rules
path: governance/open-questions/README.md
what: The rule that splits the register of open items (in the requirements document) from the dossiers here, how a question is closed, and the index of current dossiers. The rules are generic; the index is project data.
subsystem: data layer · knowledge records
pattern: rules fixed; index living
confidential: index only — the rules below are generic
built-with: log-open-issue
created-by: log-open-issue
changed-by: log-open-issue
reviewed-by: none
read-by: log-open-issue, review-architecture-doc
owns: —
references: REQ-nnn
size: — (set when the record is made real)
```

## What lives here, and what does not

The requirements document's open-items section is the **register**: the authoritative list of
what is unresolved, one line each, with a `REQ-nnn` where the question has one. It stays the
single source of truth, and a question is not "open" unless it appears there.

This directory holds the **dossier** for questions whose analysis doesn't fit in a line: what
was already tried, what the candidate answers are, what evidence would settle it, and who can
settle it. One file per question, named for its `REQ-nnn` where it has one.

The split exists to avoid a known failure: a document that restates the register's open items
instead of pointing at them goes stale while every other section stays accurate. So:

- **The register says *that* something is open.** A dossier says *what has been established
  about it*.
- **A dossier never restates the requirement.** It cites the `REQ-nnn` and adds analysis.
- **The register links to the dossier** where one exists. One direction of truth, both ways
  navigable.

If a dossier and the register ever disagree about whether something is open, the register wins
and the dossier is stale.

## Closing a question

Record the resolution and its reasoning at the bottom of the dossier, mark the file
`status: resolved` with the date, and update the `REQ-nnn` and the register. Don't delete the
dossier — the reasoning behind a settled decision is exactly what a future session or an auditor
needs, and it is the part that is otherwise lost.

## Current dossiers (project data — placeholder)

| File | Question | Blocks |
|---|---|---|
| [`REQ-nnn-example.md`](./REQ-nnn-example.md) | <the question in one line> | <module, or "nothing; interim: …"> |
