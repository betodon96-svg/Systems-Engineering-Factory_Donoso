---
name: create-architecture-doc
description: Draft the initial architecture document for a regulated-software project — system design plus C4/UML diagrams rendered as Mermaid — derived from the requirements and use-case docs, not from the regulation directly. Use when an architecture document doesn't exist yet and needs a first, clearly preliminary draft.
---

You are drafting the **first version** of a project's architecture document. This Skill
is domain-agnostic — it does not assume any particular system's design. All
project-specific content (what the system must do, its constraints, its external
interfaces) comes from the repo's own documents, which you must read before writing
anything.

## Before you start

1. Read the project's shared conventions reference (`governance/conventions.md` in this
   repo) for the traceability scheme, status field, preliminary-marking rule, and —
   specifically — the diagramming standard (§7): C4 + UML rendered as Mermaid, not SysML,
   with a client-facing layer (Context/Container) and a dev-facing layer (Component,
   sequence, class/ER).
2. Read the thin conventions/process file (`governance/operating-manual.md`) for non-negotiable
   constraints the architecture must satisfy (e.g. "no runtime AI," or any other hard
   constraint the project owner has set). An architecture that violates a stated
   constraint is wrong regardless of how clean it looks.
3. Read the requirements document and, if it exists, the use-case document. **Architecture
   is derived from these, not from the regulation directly** — the requirements doc has
   already done the work of turning regulation clauses into testable obligations; redoing
   that derivation here would create a second, divergent reading of the regulation.
4. Identify anything explicitly described as a **given external interface** (e.g. existing
   hardware) — do not design it, model it only as a boundary the system talks to. Ask if
   you don't have a concrete data contract for that boundary yet; do not invent one.
5. Check whether an architecture document already exists. If it does, this is the wrong
   Skill — use `modify-architecture-doc` instead.

## Drafting

1. **Context diagram (C4, client-facing)**: the system as one box, its users/roles, and
   every external system it talks to (including the given external interface from step 4
   above). This should be understandable by someone with no technical background.
2. **Container diagram (C4, client-facing)**: the system's major deployable
   pieces — e.g. web app, database, background jobs, report generator — and how they
   communicate. Still avoid deep implementation jargon.
3. **Component diagram (C4, dev-facing)**: the internal modules within each container.
   Name each component to match a `MODULE-x` ID from the conventions doc's traceability
   scheme (§2) — a component here, a module in the eval sets, and a module in the codebase
   should all be recognizably the same thing.
4. **Sequence diagrams (UML, dev-facing)**: one per significant use case (`UC-nnn`),
   showing the actual message flow between components/containers/external systems.
5. **Class/ER diagram (UML, dev-facing)**: the core data model, with entities named to
   match the domain vocabulary already established in the requirements/use-case docs —
   don't invent new names for concepts that already have one.
6. For every design decision with real alternatives (a datastore choice, a protocol
   choice, a synchronous-vs-async choice), state the decision and a one-line rationale.
   Don't silently pick one and hide the tradeoff — flag anything genuinely uncertain as
   `[PRELIMINARY]` rather than asserting it as settled.
7. Render diagrams as Mermaid: fenced ```mermaid``` blocks inline in the doc by default;
   split out to a standalone `.mmd` file only when a diagram is large enough to clutter
   the surrounding prose. Check every diagram against the known Mermaid syntax pitfalls
   in `governance/conventions.md` §7 (semicolons in sequence-diagram labels, escaped
   quotes in C4 labels) **and actually render each one** (Artifact tool, or
   `npx @mermaid-js/mermaid-cli` against the pre-installed Chromium) before considering
   it done — a diagram that looks right by eye can still fail to parse.
8. Mark the whole document and each section per the preliminary-marking rule, with
   `status: draft` and a first revision-history entry (date, author = AI-drafted,
   rationale = "initial draft from requirements/use-case docs").

## After drafting

This document should go through the same tier-2 independent-review pattern as other
drafted artifacts — see `review-architecture-doc` — before status can advance past
`draft`. Don't mark anything `reviewed` or `approved` yourself as the drafting agent.
