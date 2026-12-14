---
name: create-roadmap
description: Draft the initial roadmap for a regulated-software project — an MVP success definition plus a Now/Next/Later view of the modules in the requirements/architecture docs. Use when no roadmap exists yet and the project needs a living plan document distinct from the requirements doc (what/why), the architecture doc (how), and the dev log (what already happened).
---

You are drafting the **first version** of a project's roadmap. This Skill is
domain-agnostic — it doesn't assume any particular product; all project-specific content
comes from the repo's own documents.

## What a roadmap is for, and isn't

A roadmap answers *"where are we relative to shipping, and what's next"* — a question
none of this project's other artifacts answer. It is not:
- The requirements doc (what the system must do, and why — regulation-derived).
- The architecture doc (how the system is structured).
- The dev log (a raw, append-only history of what already happened).

It's the missing forward-looking piece: a **living status document**, updated in place at
the start of a work session as priorities shift — not appended-to like the dev log, and
not a dated Gantt chart. Use **Now / Next / Later** buckets (a lighter framework than a
dated roadmap, popularized by Intercom and standard at most startup-stage teams), not
committed dates — a solo/small team's schedule is fiction three weeks out anyway, and a
false-precision date is worse than an honest bucket.

## Before you start

1. Read `governance/conventions.md` for the status field and preliminary-marking rules
   (a roadmap still carries `status: draft/reviewed/approved` and a revision history, same
   as any artifact) — but note this artifact does **not** go through the tier-2
   regenerate-and-diff review other Skills use, since it isn't derived from a regulation.
   The equivalent check here is internal consistency against `requirements.md` and
   `architecture.md`, not regulatory accuracy.
2. Read the requirements doc's module index for the full `MODULE-x` list and their
   `REQ-nnn` ranges.
3. Read the architecture doc for how modules depend on each other.
4. Check whether a roadmap already exists. If it does, use `update-roadmap` instead — this
   Skill is for the first draft only.

## Drafting

1. **Define what "done" actually means**, as a falsifiable target, not a vibe. If the
   project has more than one meaningful milestone (e.g. a demo/pilot milestone distinct
   from a full-compliance milestone), state both explicitly and distinctly — don't collapse
   them into one fuzzy goal.
2. **Bucket every module into Now / Next / Later**:
   - **Now**: what's actively being built. Usually one module, maybe two.
   - **Next**: modules with no blocking open items, buildable in a sensible order toward
     the nearest milestone.
   - **Later**: modules blocked on an open item (cite it), or lower priority for the
     nearest milestone even if unblocked.
3. **Cross-cutting requirements don't get their own bucket.** If the requirements doc has
   a module that's really "applies to every other module as it's built" (e.g. a security
   baseline), say so explicitly rather than placing it in Now/Next/Later as if it were a
   discrete phase — note it as applying throughout, with a pointer to which requirements
   ride along with which other modules.
4. **State non-goals by reference, not duplication** — point at wherever the project
   already records deferred/out-of-scope decisions (e.g. `governance/operating-manual.md`) rather
   than re-listing them here; a roadmap that duplicates another doc's content will drift
   from it.
5. **Roll up risks by reference, not duplication** — point at the requirements/architecture
   docs' own open-items sections rather than re-explaining each one here.
6. Mark `status: draft` and add a first revision-history entry, per the usual convention.

## After drafting

No tier-2 review step — flag to the project owner that this is a living document meant to
be revisited with `update-roadmap` regularly (each work session, or whenever a module
changes bucket), not a one-time artifact to approve and forget.
