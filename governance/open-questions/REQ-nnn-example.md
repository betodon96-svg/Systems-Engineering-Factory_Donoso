# Open-question dossier — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Open-question dossier
path: governance/open-questions/REQ-nnn-example.md
what: The analysis behind one open item: the question written for an outsider, candidate answers, interim assumption, and the resolution when settled.
subsystem: data layer · knowledge records
pattern: living until resolved; resolution appended
confidential: yes — questions about the client, domain and obligation
built-with: log-open-issue
created-by: log-open-issue
changed-by: log-open-issue (closing)
reviewed-by: none — the register is authoritative
read-by: review-architecture-doc, build-status-deck (decisions we need)
owns: —
references: REQ-nnn
size: — (set when the record is made real)
```

## Purpose

Holds what has been established about an open question when a line in the register is not enough —
and, once settled, the reasoning an auditor will ask for.

## What it accomplishes

- Lets work continue on an explicit interim assumption that is findable in the code.
- Turns a vague worry into a question a client or expert can answer cold, with the cheapest
  evidence that would settle it.
- Keeps the reasoning behind settled decisions instead of losing it.

## How to build it

**`log-open-issue`**: register line first (in the requirements), then the dossier if needed, the interim assumption marked in code with the REQ ID, and a roadmap risk line routed to whoever can move it.

## What it looks like

```markdown
# REQ-089 — Opening balance at go-live: measured or declared?
status: open · blocks: nothing; interim: measured value at the first cut-off
## The question, for someone outside the project
On the first day, the system has no history. Should the opening balance be the first measurement,
or a figure the operator declares from their records? A: measured … B: declared … What changes: …
Cheapest settling evidence: one accepted filing from an operator already reporting.
## What has been established
## Interim assumption — `grep -rn REQ-089 product/` finds it in the onboarding command
## Resolution (appended when settled)
```

## How it is checked

The register contains the item; the code contains the REQ ID where the assumption lives; the roadmap has a risk line pointing at the register.
