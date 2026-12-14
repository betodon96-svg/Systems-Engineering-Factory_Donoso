---
name: create-requirements-doc
description: Draft the initial requirements document from the project's source obligation — a regulation, a standard, a contract or a client specification (and supporting transcripts/notes) — deriving REQ-nnn requirements in the INCOSE form, each traceable back to specific source clauses. Use when a requirements document doesn't exist yet and needs a first, clearly preliminary draft.
---

You are drafting the **first version** of a project's requirements document from its
source regulation. This Skill is domain-agnostic — it does not know or assume anything
about which regulation or industry it's being used for. All project-specific content
(the regulation, prior decisions, scope) comes from the repo's own documents, which you
must read before writing anything.

## Before you start

1. Read the project's shared conventions reference document (in this repo:
   `governance/conventions.md`). It defines the traceability ID scheme
   (`REG-x.y → REQ-nnn → EVAL-nnn(a/b/…) → MODULE-x`), **how a requirement is written
   (§2.1: the INCOSE statement form, its attributes and its writing rules)**, the `status`
   field, the preliminary-marking rule, and the baseline/change-control rule. Follow it
   exactly — do not invent your own variant. If §2.1 does not yet list the project's agreed
   patterns and attributes, stop and ask the owner to choose them: every later requirement
   depends on that choice.
2. Read the project's thin conventions/process file (`governance/operating-manual.md` in this
   repo) for any non-negotiable constraints the requirements must respect (e.g. "the
   product must be fully deterministic" is a constraint every requirement needs to be
   consistent with — don't draft a requirement that implicitly requires runtime AI if the
   project has ruled that out).
3. Locate the source regulation text (e.g. `governance/regulation/`) and any supporting
   transcripts/notes (e.g. `governance/transcripts/`). If the regulation text isn't
   present yet, stop and say so — do not draft requirements from memory or assumption
   about what the regulation "probably" says.
4. Check whether a requirements document already exists. If it does, this is the wrong
   Skill — use `modify-requirements-doc` instead; this Skill is for the first draft only.

## Drafting

1. Work through the regulation systematically, section by section. For each clause that
   imposes an obligation on the product (a record to keep, a field to submit, a validation
   to perform, a retention period, an access control, etc.), assign it a `REG-x.y` ID
   matching the regulation's own numbering.
2. For each `REG-x.y` (or small cluster of related clauses), derive one `REQ-nnn`
   requirement: a specific, verifiable statement of what the product must do to satisfy it,
   **written in the statement form of conventions §2.1** — one sentence, active voice,
   *the system* as subject (*The system shall …*), exactly one `shall`, conditions first,
   units and tolerances stated. Never name a module in the statement: the module goes in
   the Module attribute, as an allocation.
   Prefer one clear requirement over one vague requirement trying to cover multiple
   clauses — but don't artificially split a single obligation into redundant duplicates
   either.
3. Number `REQ-nnn` sequentially project-wide (3-digit zero-padded), never reusing or
   reordering IDs.
4. Every requirement entry needs, at minimum:
   - `REQ-nnn` ID
   - The requirement statement (§2.1 form)
   - Its rationale — why it exists, in the source's terms; never inside the statement
   - Links to the source `REG-x.y` clause(s) it derives from
   - Its verification method — inspection, analysis, demonstration or test
   - `status: draft`
   - A revision history with a single first entry (date, author = AI-drafted, rationale =
     "initial draft from regulation")
5. If the person directing this work has told you certain scope areas are deferred (not
   part of this MVP/phase but must not be forgotten), still record them as requirements,
   tagged with a deferred status/marker — don't silently drop them. Only defer scope
   you've been explicitly told is deferred; don't invent deferrals.
6. Mark the entire document, and every individual entry, with the preliminary marking
   from the conventions doc (italics or `[PRELIMINARY]`) — this is a first draft, not
   reviewed.
7. Where the regulation is ambiguous, contradictory, or silent on something the product
   will need to handle, do not guess silently — flag it explicitly inline (e.g.
   `[PRELIMINARY — ambiguous: regulation does not specify X]`) so it surfaces at review
   rather than being asserted as settled. Where a statement needs a value the source does
   not give, write an interim value marked `(interim, O-n)` and register the open item
   (`log-open-issue`) — never leave *TBD* inside a `shall`.
8. **Check the form before handing off** — a structural check of your own draft, not the
   review: every statement against the writing rules of §2.1 (*the system* as subject;
   one `shall`; no vague terms,
   escape clauses, open-ended lists, combinators or pronouns; conditions first; units
   stated) and every entry against the attribute list. Split what is not singular; rewrite
   what is not verifiable. Whether the requirement is *correct* — the right reading of the
   source — is the independent reviewer's question, not yours.

## After drafting

Tell the person you're working with that this draft needs to go through the tier-2
independent review (`review-requirements-doc` Skill, run in a **fresh session**) before
any requirement's status can move to `reviewed`, and that the review is against the
regulation text directly, not against this draft. Do not mark anything `reviewed` or
`approved` yourself as the drafting agent — only the independent review, followed by the
project owner's sign-off, can advance status.
