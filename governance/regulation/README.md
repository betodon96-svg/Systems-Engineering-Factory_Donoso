# Source corpus — the obligation text — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Source corpus — the obligation text
path: governance/regulation/README.md
what: The external authority the requirements trace to, kept as originals and as extracted text.
subsystem: data layer · source corpus
pattern: immutable inputs; new versions added beside old ones
confidential: yes — identifies the regulator and the domain
built-with: no Skill — the owner obtains and selects sources
created-by: owner
changed-by: owner (adds a source or a new version)
reviewed-by: none — it is what others are reviewed against
read-by: create-requirements-doc, review-requirements-doc, review-use-case-doc, review-code-change, review-eval-set
owns: REG-x.y (the source's own clause numbering)
references: —
size: — (set when the record is made real)
```

## Purpose

The ground truth of the factory. Requirements are derived from this text, and independent reviewers
re-derive from it without reading the draft first. Nothing in the data layer may stand between a
reviewer and the source.

## What it accomplishes

- Makes **regenerate-and-diff** possible: a reviewer can only derive independently if the source is
  at hand, complete and citable.
- Gives every requirement a `REG-x.y` it can be checked against — the first link of the chain.
- Freezes what was read: if the authority publishes a new version, the old one stays beside it, so
  "what did we comply with on date X" has an answer.

## How to build it

1. The owner obtains each source (regulation, official guide, standard, contract) and decides which
   are binding.
2. Store the original (`.pdf`) and an extracted text (`.txt`, e.g. `pdftotext -layout`), same base
   name. Check the text against the original on a few pages — tables and footnotes break first.
3. Write this README: one row per source with its version and date, and how clauses are cited.
4. Never summarise a source here; summaries become a second, drifting reading.

## What it looks like

| File | Is | Version / date | Clauses cited as |
|---|---|---|---|
| `obligation-main.pdf` / `.txt` | the binding text | <edition> | `REG-<section>.<subsection>` |
| `guide-monthly-format.pdf` / `.txt` | the authority's technical guide for the monthly file | v1.2 | `REG-GM-<section>` |
| `guide-daily-format.pdf` / `.txt` | the same, daily | v1.0 | `REG-GD-<section>` |

## How it is checked

Every `REG-x.y` cited in the requirements resolves to a section of a text file here
(`grep -n "<section heading>" *.txt`). The text and the original agree on the pages spot-checked.
