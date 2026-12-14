# Walkthrough video edition — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Walkthrough video edition
path: communications/videos/YYYY-MM-DD-walkthrough/README.md
what: Beside the walkthrough MP4: the coverage table, the product commit, how to regenerate; the recorder, timeline builder, renderer and check; the timeline JSON kept for audit.
subsystem: communications (derived output)
pattern: one folder per edition; immutable
confidential: yes — product functions
built-with: build-walkthrough-video
created-by: build-walkthrough-video
changed-by: none
reviewed-by: none — check.py compares the coverage table with the chapters
read-by: build-walkthrough-video (next edition)
owns: —
references: commit SHA
size: — (set when the record is made real)
```

## Purpose

Every function shown in use, with its result — the detailed answer to "what does it do?".

## What it accomplishes

A coverage table that says what is shown and what is not, checked against the chapters.

## How to build it

**`build-walkthrough-video`** on a freshly reset demo.

## What it looks like

| Function | Chapter | How it is seen |
|---|---|---|
| Manual capture | 4 · Manual capture | form filled; record appears in movements and the audit log |
| Global invoice button | — not in this edition | visible, not pressed |

## How it is checked

check.py: every table row names a chapter, every chapter is in the table, captions readable, duration matches.
