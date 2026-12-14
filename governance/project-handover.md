# Project handover — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Project handover
path: governance/project-handover.md
what: The planning handover written before the first session: product idea, source obligation, client, constraints, scope, first plan.
subsystem: data layer · source corpus
pattern: immutable after bootstrap
confidential: yes — describes the product, client and obligation
built-with: no Skill — the bootstrap questions of the method handover
created-by: owner (bootstrap)
changed-by: none — superseded by the records it seeds
reviewed-by: none
read-by: operating-manual (document index)
owns: —
references: —
size: — (set when the record is made real)
```

## Purpose

The seed of the whole data layer. It holds what the owner knows before any agent has read anything:
what the product is, who pays for it, what external obligation it must satisfy, what is decided up
front, and what is still open. Every other record grows from it; none restates it.

## What it accomplishes

- Gives the first session a starting point that is the owner's, not the agent's assumptions.
- Fixes the **non-negotiable constraints** early (e.g. a deterministic product with no runtime AI),
  which then bind every requirement, design and review.
- Records the **scope decisions** (in, deferred, out) so deferred items are later written as
  deferred requirements instead of being rediscovered.

## How to build it

No Skill: it is the owner's document. Answer the method handover's bootstrap questions (source
obligation and where its text lives; what is reviewed against what; constraints; scope; who
decides), in plain language, in one sitting. Then copy it here and do not edit it again — later
truth lives in the requirements, architecture and roadmap.

## What it looks like

```markdown
# <Product> — project handover
1. The product, the customer, how it is sold
2. The source obligation: <name>, where the text is, whether it changes
3. Constraints decided up front: deterministic product; GenAI only in development; …
4. Scope: in for the first release · deferred (must still become requirements) · out
5. The first plan and the questions still open (who can answer each)
```

## How it is checked

Judgment: every constraint here appears in the operating manual; every deferred item appears in
the requirements as a deferred requirement (grep its key phrase).
