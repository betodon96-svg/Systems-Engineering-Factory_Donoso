# Workflow map — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Workflow map
path: communications/workflow-maps/YYYY-MM-DD-map/README.md
what: One page of process and function diagrams of an AI-assisted workflow that has run — the owner's inputs, the runs, the committed record, and where errors entered and were caught — with its standalone HTML copy.
subsystem: communications (derived output)
pattern: one folder per map; immutable
confidential: no — but check it names no product, client or person before sharing
built-with: build-workflow-map
created-by: build-workflow-map
changed-by: none
reviewed-by: none — every figure reproduced by the commands in the Skill
read-by: owner, colleagues
owns: —
references: commit range, reports, briefs, correction notes
size: — (set when the record is made real)
```

## Purpose

Shows how an AI-assisted workflow actually went: who decided what, what the agents did, what was
kept, and how the work corrected itself.

## What it accomplishes

Makes a burst of agent work legible to someone who was not in the conversation — and to the owner,
who sees the effect of their own feedback.

## How to build it

With the Skill **`build-workflow-map`**: gather the runs and figures from the commit history and
file counts, group the runs into kinds drawn as functions, fill the Skill's `template.html`, publish
it, and commit a standalone copy here.

## What it looks like

```markdown
Headline: what the period produced, and how it was corrected
Board: you · runs · record — five runs in commit order, the owner's inputs in the accent colour
Functions: "Research a question", "Review a communication" — inputs, controls, mechanisms, outputs
Run by run: inputs · actions · outputs
Errors: error · entered at · caught by · fix (done / awaiting you)
```

## How it is checked

Every figure is reproduced by a command; every correction note of the period appears in the errors
table; the committed copy opens with no script errors at 400 px and on a laptop.
