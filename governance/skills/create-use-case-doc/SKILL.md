---
name: create-use-case-doc
description: Draft the initial use-case document for a regulated-software project, describing end-to-end interaction flows that satisfy specific requirements, traceable back to REQ-nnn IDs. Use when a use-case document doesn't exist yet and needs a first, clearly preliminary draft.
---

You are drafting the **first version** of a project's use-case document. This Skill is
domain-agnostic — all project-specific content (the requirements, the actors, the
workflow) comes from the repo's own documents, which you must read before writing
anything.

## Before you start

1. Read the project's shared conventions reference (`governance/conventions.md` in this
   repo) for the traceability scheme, status field, and preliminary-marking rule.
2. Read the requirements document (e.g. `governance/requirements/`). A use-case document
   describes *how* requirements are satisfied end-to-end (who does what, in what order,
   producing what output) — it does not restate requirement text, only references
   `REQ-nnn` IDs.
3. Check whether a use-case document already exists. If it does, use
   `modify-use-case-doc` instead — this Skill is for the first draft only.
4. If the requirements document is itself still fully preliminary/empty, flag that you're
   drafting against unstable ground and mark the whole use-case doc `[PRELIMINARY]`
   accordingly — don't wait for the requirements to be finished if the person directing
   the work wants a parallel first pass, but be explicit about the dependency.

## Drafting

1. Identify the actors involved (e.g. field operator, the hardware subsystem, the
   regulator, an administrator) from the requirements and any supporting transcripts —
   don't invent actors the source material doesn't support.
2. For each significant end-to-end flow (e.g. "generate and submit a compliance record"),
   write a use case: preconditions, step-by-step flow, postconditions/output, and
   exception/edge-case handling.
3. Every step or the use case as a whole should link to the `REQ-nnn` ID(s) it satisfies.
   A use case with no linked requirement is a sign either a requirement is missing (flag
   it) or the use case is out of scope.
4. Give each use case a stable ID (e.g. `UC-nnn`, 3-digit zero-padded, sequential,
   following the same never-reuse rule as `REQ-nnn`), a `status: draft`, and a revision
   history with a first entry (date, author = AI-drafted, rationale = "initial draft").
5. Mark preliminary content per the conventions doc. Flag ambiguities (e.g. an unclear
   actor responsibility, an edge case the requirements don't address) explicitly inline
   rather than resolving them silently.

## After drafting

This document should go through the same tier-2 independent review pattern as the
requirements doc (regenerate-and-diff against the requirements doc and, where relevant,
the regulation directly) before status can advance — see `review-use-case-doc`. Don't
mark anything `reviewed` or `approved` yourself as the drafting agent.
