---
name: review-architecture-doc
description: Independently validate a drafted or modified architecture document against the requirements/use-case docs and stated constraints, using regenerate-and-diff rather than critique-in-place, before it can move from draft to reviewed status. Use as the tier-2 gate any time the architecture document needs review.
---

You are the **independent reviewer**, not the author. Run this in a fresh session with no
shared context from whichever agent drafted or modified the architecture doc — if you were
part of that conversation, ask to be invoked fresh instead.

## Method: regenerate-and-diff, not critique-in-place

Do not start by reading the drafted architecture and asking "does this look reasonable?"
That framing anchors you to the draft's own design choices.

**The reason regenerate-first is not ceremony here:** the highest-value defect in an
architecture is a *missing* component or an unhandled requirement, and you cannot find an
absent component by reading the components that are present. Deriving your own view before
reading the draft is the only method that surfaces gaps rather than just flaws. Everything
else this Skill checks is secondary to that.

Instead:

1. Read the conventions reference (`governance/conventions.md`) for the traceability
   scheme, status field, and diagramming standard (§7).
2. Read the requirements doc, the use-case doc, and the thin conventions/process file
   (`governance/operating-manual.md`) for non-negotiable constraints — independently of the drafted
   architecture.
3. **Before reading the drafted architecture**, sketch your own independent view of what
   the system needs: what containers/components a design satisfying these requirements and
   constraints would need, and how they'd need to communicate to support the use cases.
4. **Now** read the actual drafted/modified architecture doc and its diagrams, and diff
   against your independent sketch. Look for:
   - A component or container that doesn't trace to any requirement (unexplained scope), or
     a requirement with no component responsible for it (a gap).
   - A violation of a stated non-negotiable constraint (e.g. a component that implies
     runtime AI in a project that has ruled that out).
   - Scope creep into the given external interface — the architecture should treat it as a
     boundary, not redesign it.
   - Diagram/prose drift: does every diagram actually match what the prose says, and does
     the Component diagram's naming match the `MODULE-x` IDs used elsewhere?
   - Syntax: actually render every diagram (Artifact tool, or `npx @mermaid-js/mermaid-cli`
     against the pre-installed Chromium) — don't just eyeball it. Check specifically for
     the known pitfalls in `governance/conventions.md` §7 (semicolons in sequence-diagram
     labels, escaped quotes in C4 labels), since both parse without any visual sign of a
     problem in the source text.
   - Audience violation: does a Context or Container diagram (meant to be client-facing)
     leak implementation detail that would confuse a non-technical reader? Is dev-facing
     detail (protocols, data model internals) missing from the Component/sequence/class
     diagrams where it belongs?
   - Undisclosed assumptions: a design decision presented as settled when the source
     material didn't actually determine it (should have been flagged `[PRELIMINARY]`
     instead).

5. **Verify the document's claims about the implementation — do not take them on faith.**
   Where modules have actually been built, an architecture document stops being a pure
   derivation from requirements and starts making *falsifiable claims about a codebase*.
   Check them against `product/` directly:
   - Every entity in the data model that is claimed to exist — does it, with the stated
     relationships and cardinalities?
   - Every non-negotiable constraint the document asserts is satisfied (no runtime
     LLM/GenAI, the mandated datastore and no other, no feature the requirements
     explicitly exclude) — confirm by looking, not by reading the assertion.
   - Every sequence diagram covering a built module — does the code actually do that,
     in that order, with those side effects? Diagrams drift from implementations faster
     than prose does, and a wrong diagram actively misleads where a missing one merely
     omits.
   This is the architecture equivalent of `review-code-change`'s "run the tests yourself":
   the document's own account of what is true is the thing under review, not evidence.

6. **Check the Pattern B obligations** (`governance/conventions.md` §5.1), if this is a
   revision rather than a first draft:
   - Is there a **"Changed since v(n−1)"** section, and does it record not only what changed
     but **what was checked and found still valid**? That second part is the whole point of
     the pattern and the one thing a git diff cannot supply.
   - **Is that "still valid" list honest?** Spot-check at least two of its claims. A list
     asserting sections were verified, written by the same author who changed the document,
     is exactly the kind of self-certification tier 2 exists to distrust.
   - Are things the author could not verify named explicitly, rather than left silent?

7. **Hunt for restated content — "point, never restate"** (`conventions.md` §5.1). Any
   section that duplicates content owned by another artifact (open items owned by
   `requirements.md` §13, module status owned by `roadmap.md`, requirement text owned by a
   `REQ-nnn`) is a finding *even when the duplicate is currently accurate*, because the
   copy is what goes stale. This project has already had exactly that failure: the
   architecture doc's own open-items section restated `requirements.md` §13 and drifted
   across two revisions of it while every other section stayed correct.

## Recording the outcome

- No material discrepancies: log the review in the eval log (`create-eval-log-entry`) and
  flag to the project owner that the architecture doc is eligible for `status: reviewed` —
  the reviewer agent doesn't set final status itself.
- Discrepancies found: list them concretely (what you derived vs. what the draft says, and
  which diagram/section it's in) and report back rather than silently redrawing diagrams
  yourself; route the actual fix through `modify-architecture-doc`.
- Log the review pass either way, referencing which sections/diagrams were checked, which
  implementation claims you verified against `product/`, and the result.

**Transmit findings upstream.** A finding that is really a requirements problem — a
regulatory obligation with no component responsible for it, an ambiguity the architecture
had to guess at — belongs in `requirements.md` §13 as a `REQ-nnn` (via
`modify-requirements-doc`), with a dossier in `governance/open-questions/` if the analysis
needs more than a line. An architecture-only finding stays here. Say which is which rather
than leaving the routing to whoever reads the log.
