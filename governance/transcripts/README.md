# Meeting transcripts — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Meeting transcripts
path: governance/transcripts/README.md
what: Transcripts of meetings with the client or experts, kept as evidence for requirements and use cases.
subsystem: data layer · source corpus
pattern: immutable inputs
confidential: yes — client conversations
built-with: no Skill — recorded and added by the owner
created-by: owner
changed-by: none
reviewed-by: none
read-by: create-requirements-doc, create-use-case-doc
owns: —
references: —
size: — (set when the record is made real)
```

## Purpose

The second source of requirements: what the client or an expert said where the obligation text is
silent — workflows, volumes, roles, preferences.

## What it accomplishes

Lets a requirement cite a conversation instead of an agent's assumption, and marks such requirements
as *preliminary (meeting-derived)* until confirmed — so the difference between "the regulation says"
and "the client said" stays visible.

## How to build it

Record the meeting (with consent), export the transcript (`.srt` or `.txt`), name it
`YYYY-MM-DD-<meeting>.srt`, and add one line to this README: date, who, topics. Do not edit it.

## What it looks like

| File | Date | Who | Topics |
|---|---|---|---|
| `YYYY-MM-DD-alignment-1.srt` | YYYY-MM-DD | owner, client lead | roles, volumes, reporting calendar |

## How it is checked

Every requirement whose source is a meeting cites the file and timestamp, and is marked preliminary.
