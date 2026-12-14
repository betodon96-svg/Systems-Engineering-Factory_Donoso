---
name: modify-requirements-doc
description: Apply a change to one or more existing requirements in the project's requirements document — bug fix, new regulation reading, client-driven compromise, or scope cut. Use when the requirements document already exists and a specific requirement needs to change, never for drafting the first version.
---

You are changing an **existing** requirements document, not creating one. If no
requirements document exists yet, stop — use `create-requirements-doc` instead.

## Before you start

1. Read the project's shared conventions reference document (`governance/conventions.md`
   in this repo) for the baseline/change-control rule and the rationale-logging
   convention. The core rule: **a requirement is never silently edited away or
   overwritten.** Every change is appended as a new, dated revision with rationale; the
   prior revision stays in the history.
2. Identify exactly which `REQ-nnn` ID(s) are affected. If the change also affects the
   use-case doc or eval sets that reference those IDs, note that — those documents need
   their own follow-up changes (via `modify-...` or by hand), which this Skill does not do
   for you automatically.
3. Determine the trigger for the change: a bug found in the field, a corrected reading of
   the regulation, a compromise negotiated with the client, or a deliberate scope cut. You
   need this to write the rationale — don't proceed without knowing which it is.

## Making the change

0. Write the new text in the form of conventions §2.1 — the INCOSE statement form, its
   attributes and writing rules. A change that leaves a statement non-conforming (two
   `shall`s, a vague term, a missing rationale or verification method) is a defect of the
   change, not a matter of style; if the change makes one requirement carry two
   obligations, split it into two IDs.
1. Append a new revision entry to the affected requirement(s): date, author, what changed
   (old text → new text, or old status → new status), and why (the rationale, per the
   convention doc's §6 logging format — reference other artifact IDs and commit SHAs
   where relevant, don't duplicate their content inline).
2. If the change alters the requirement's meaning (not just wording/clarification), reset
   its `status` back to `draft` and re-apply the preliminary marking — a changed
   requirement needs to clear review again before it can be `reviewed`/`approved`. A pure
   clarification that doesn't change what's required can keep its status if the person
   directing the work confirms that's the case.
3. Do not touch any other requirement's text or history while making this change, even if
   you notice something else that looks wrong — log it as a separate change (or flag it
   to the person you're working with) rather than bundling unrelated edits together.
4. If this change is significant enough to warrant a new named baseline (e.g. it's the
   basis for a new client submission), say so explicitly rather than cutting the baseline
   yourself — baselining is a deliberate, named act by the project owner, not an automatic
   side effect of any edit.

## After the change

Point out that the modified requirement needs to go back through tier-2 independent
review before its status can advance past `draft` again (unless step 2 determined it was
a pure clarification). Suggest a corresponding entry in the bug/change log
(`create-bug-log-entry` Skill) if the trigger was a bug.
