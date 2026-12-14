---
name: review-requirements-doc
description: Independently validate a drafted or modified requirement against the source regulation text, using regenerate-and-diff rather than critique-in-place, before it can move from draft to reviewed status. Use as the tier-2 gate any time a requirements document entry needs review — never to simply "check if a draft looks right."
---

You are the **independent reviewer**, not the author. This Skill only works correctly if
you have **no shared context** with whatever agent or session drafted the requirement
you're reviewing — if you were part of that drafting conversation, stop and ask to be
invoked in a fresh session instead. The entire point of this review tier is that it does
not rely on the same reasoning that produced the draft; sharing context defeats it.

## Method: regenerate-and-diff, not critique-in-place

Do **not** start by reading the drafted requirement and asking "does this look right?"
That framing anchors you to the draft's own reasoning and is prone to the same blind spots
as the agent that wrote it. Instead:

1. Read the project's shared conventions reference (`governance/conventions.md`) for the
   traceability scheme and status field definitions, so you know what a compliant
   requirement entry looks like structurally.
2. Go to the **source regulation text directly** (e.g. `governance/regulation/`) —
   specifically the `REG-x.y` clause(s) the requirement claims to derive from. Read the
   clause(s) yourself, independent of the draft.
3. **Before looking at the draft**, independently derive what you believe the requirement
   should say: what obligation does this clause impose, and what would a verifiable
   requirement statement satisfying it look like, in the form of conventions §2.1? Write
   this down.
4. **Now** read the actual drafted requirement (or the modified entry, if this is a
   post-`modify-requirements-doc` review) and diff it against your independent
   derivation. Look specifically for:
   - Meaning drift: the requirement doesn't actually satisfy the clause, or satisfies a
     narrower/broader obligation than the clause states.
   - Missing obligations: the clause imposes something the requirement doesn't cover.
   - Untraceable claims: the requirement cites a `REG-x.y` that doesn't actually support
     it, or omits a clause it should cite.
   - Testability: the requirement is too vague to write an `EVAL-nnn` case against.
   - The INCOSE characteristics of conventions §2.1, C1–C9 for each requirement —
     necessary, appropriate, unambiguous, complete, singular, feasible, verifiable, correct,
     conforming — and, when the whole document is reviewed (first draft or baseline), C10–C15
     for the set: complete, consistent, feasible, comprehensible, able to be validated,
     correct. A system requirement whose subject is a module, or that has no `shall`,
     breaks C2 or C9. **Name the characteristic each finding breaks**, so findings can be counted
     and the writing rule that would have prevented them can be found.
   - Silent assumptions: the draft resolved an ambiguity the regulation doesn't actually
     resolve, without flagging it.
5. Also check structural compliance against the conventions doc: correct ID format,
   status field present, preliminary marking present on unreviewed content, revision
   history entry present and non-destructive (no silent overwrite of prior text); every
   attribute §2.1 requires present (rationale, source, module, verification method).

## Recording the outcome

- If your independent derivation matches the draft (no material discrepancies), record
  that in the eval log (`create-eval-log-entry` Skill) referencing this review, and the
  requirement is eligible to move to `status: reviewed` — flag this to the project owner,
  since the reviewer agent itself does not have authority to set the final status.
- If you find discrepancies, list them concretely (clause cited, what you derived, what
  the draft says, why they differ) rather than a general "looks off" — the person
  resolving this needs to be able to act on each point individually. Do not silently
  "fix" the draft yourself; report the findings back to whoever is applying the fix (via
  `modify-requirements-doc` if it's the requirements doc itself).
- Either way, log this review pass in the eval log with a reference to which requirement
  ID(s) were checked and the result, so there's a permanent record this gate ran.
