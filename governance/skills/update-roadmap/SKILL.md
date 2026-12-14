---
name: update-roadmap
description: Update an existing roadmap in place — move a module between Now/Next/Later, unblock a Later item, revise the MVP success definition, or record why a bucket changed. Use at the start of a work session, or whenever a module's status genuinely changes, never for drafting the first version.
---

You are updating an **existing** roadmap, not creating one. If none exists yet, use
`create-roadmap` instead.

## Before you start

1. Read the current roadmap in full — don't assume you remember its state, since it's
   meant to change between sessions.
2. Identify exactly what changed and why: a module finished (moves out of Now), a module
   started (moves into Now), an open item got resolved (a Later module may now be
   unblocked into Next), or the MVP/milestone definition itself changed (rare — treat this
   one especially carefully, since it redefines what "done" means for everyone reading it).

## Making the update

1. **Edit the bucket placement in place** — this is the one artifact in this project where
   in-place editing of the "current state" is correct, not a violation of the
   non-destructive-history convention. The buckets describe *now*, not a record of the
   past.
2. **Still append a revision-history row** stating what moved, and why — a roadmap that
   silently changes with no record of *why* priorities shifted is exactly the kind of
   audit gap this project's conventions exist to prevent. The bucket contents change in
   place; the reasoning trail does not.
3. If a module moves from Later to Next because a blocking open item resolved, cite the
   specific resolution (an ID, a decision, a commit) rather than just moving it silently.
4. If the MVP or milestone success definition itself changes, say so as prominently as any
   other change — this is the highest-impact kind of edit this document can have, since
   everything else in the roadmap is organized relative to it.
5. Don't let this doc drift into duplicating `requirements.md`/`architecture.md` content
   over time — if you're tempted to explain *why* a module is blocked in detail, that
   explanation belongs in those documents' own open-items sections; the roadmap should
   just point there.

## After updating

No tier-2 review step. If the update is substantial (e.g. the MVP definition changed),
flag it to the project owner explicitly rather than letting it pass as a routine bucket
shuffle.
