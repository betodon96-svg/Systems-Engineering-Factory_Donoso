# Brand assets — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Brand assets
path: communications/brand/README.md
what: The company's logo set, colours and typeface, used by every deck and video.
subsystem: communications (input)
pattern: owner-provided
confidential: yes — identifies the company
built-with: no Skill — owner-provided
created-by: owner
changed-by: owner
reviewed-by: none
read-by: build-status-deck, build-demo-video, build-walkthrough-video
owns: —
references: —
size: — (set when the record is made real)
```

## Purpose

One source for the look of every communication output, so editions are consistent and no third-party mark slips in.

## What it accomplishes

Decks and videos built by agents carry the company's identity, never another's.

## How to build it

Logo variants (full and symbol; colour, mono, white) as SVG and PNG; colour values; typeface; a short usage note (clear space, minimum size, which variant on dark backgrounds).

## What it looks like

| Asset | Formats | Use |
|---|---|---|
| logo, colour | SVG, PNG | light backgrounds |
| logo, white | SVG, PNG | title slides, video |
| symbol | SVG, PNG 32–1024 | icons, slide corners |

## How it is checked

Video and deck checks fail on known third-party marks; the end card is looked at.
