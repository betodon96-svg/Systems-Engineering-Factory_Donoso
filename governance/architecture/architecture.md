# Architecture document — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Architecture document
path: governance/architecture/architecture.md
what: The system design as one coherent statement: constraints, C4 views, components, data model, sequences, decisions, and what changed since the last version.
subsystem: data layer · knowledge records
pattern: B — whole-document statement with a version delta
confidential: yes — the product's design
built-with: create-architecture-doc
created-by: create-architecture-doc
changed-by: modify-architecture-doc (fired by the inventory after every build)
reviewed-by: review-architecture-doc (dispatched by run-tier2-review)
read-by: review-code-change, review-architecture-doc, review-deployment-config, build-status-deck, create-roadmap
owns: ARQ-nn (architecture rules enforced by tests)
references: REQ-nnn, UC-nnn, MODULE-x
size: — (set when the record is made real)
```

## Purpose

Says how the product is built and why, for two audiences: client-facing context and container views,
and dev-facing components, data model and sequences. It makes falsifiable claims about the code,
and the factory checks them.

## What it accomplishes

- A `MODULE-x` in a diagram, an eval set and a code folder are recognisably the same thing.
- Boundaries are explicit: every input, every output, where the product's responsibility ends.
- Each version states **what changed and what was checked and found still valid** — the one thing a
  diff cannot supply.

## How to build it

First version with **`create-architecture-doc`**, derived from requirements and use cases (never from
the source directly). After every build, run `governance/skills/modify-architecture-doc/inventory.py`;
anything it marks `!!` makes **`modify-architecture-doc`** due. Render every diagram. Review with
`review-architecture-doc` — the reviewer sketches its own design first, then verifies claims
against the code.

## What it looks like

```markdown
1. Revision history · 2. Constraints · 3. Context (client-facing) · 4. Containers (client-facing)
5. Components (dev-facing) — every MODULE-x with its directory · 6. Data model — ER diagrams
7. Sequences — one per significant flow · 8. Decisions — alternatives and rationale
9. Open items — pointers to the requirements register, never copies
10. Changed since rev N — what changed · checked and still valid · not verified
```
```mermaid
flowchart LR
  user["Operator"] --> app["Web app"]
  meters["Meters (given interface)"] --> ingest["MODULE-ingest"]
  ingest --> engine["MODULE-balance-engine"] --> report["MODULE-report-generator"] --> file["File ready for the authority"]
```

## How it is checked

The inventory names nothing `!!`; every Mermaid block renders; `grep` for stale phrases ("not built",
"pending", "rev N") finds only true ones; independent review per version.
