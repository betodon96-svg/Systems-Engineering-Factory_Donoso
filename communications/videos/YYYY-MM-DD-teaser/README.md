# Teaser video edition — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Teaser video edition
path: communications/videos/YYYY-MM-DD-teaser/README.md
what: Beside the teaser MP4: what it shows, the product commit, how to regenerate; the narration script; the source tooling.
subsystem: communications (derived output)
pattern: one folder per edition; immutable
confidential: yes — product screens
built-with: build-demo-video
created-by: build-demo-video
changed-by: none
reviewed-by: none — check.py and a sampled contact sheet
read-by: build-demo-video (next edition)
owns: —
references: commit SHA
size: — (set when the record is made real)
```

## Purpose

A short, true video of the product as it is on the day made.

## What it accomplishes

Prospects see real screens, never mock-ups; the next edition starts from this one's tooling.

## How to build it

**`build-demo-video`**.

## What it looks like

```markdown
# Teaser — YYYY-MM-DD · 75 s · product commit abc1234
Real screens on a fresh demo; synthetic data labelled. Regenerate: capture → preview → render → music → mix → check.
```

## How it is checked

check.py prints its all-clear; ffprobe; a contact sheet of the final file looked at.
