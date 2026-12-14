# Requirements document — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Requirements document
path: governance/requirements/requirements.md
what: The master record: every requirement derived from the source, with ID, text, source clauses, module, status, reviewer and revision history — plus the register of open items.
subsystem: data layer · knowledge records
pattern: A — item register, append-only revisions
confidential: yes — the product's specification
built-with: create-requirements-doc
created-by: create-requirements-doc
changed-by: modify-requirements-doc, log-open-issue
reviewed-by: review-requirements-doc (dispatched by run-tier2-review)
read-by: operating-manual (session start), create-use-case-doc, create-architecture-doc, create-roadmap, create-eval-set, modify-eval-set, review-use-case-doc, review-architecture-doc, review-code-change, review-eval-set, update-module-doc, build-status-deck
owns: REQ-nnn; the open-items register
references: REG-x.y, MODULE-x, UC-nnn
size: — (set when the record is made real)
```

## Purpose

The single source of truth for **what** the product must do and **why** (which clause demands it).
Read in full at every session start, because its open items and cross-module blockers are exactly
what a scoped read would miss. When it and another record diverge, neither wins by rank: the divergence is raised as a change request against whichever is wrong, and stays registered until it is resolved.

## What it accomplishes

- The first two links of the traceability chain: `REG-x.y → REQ-nnn`, and `REQ-nnn → MODULE-x`.
- An audit answer: each requirement's revision history says what it said on any date and why it
  changed (a regulation re-reading, a client compromise, a scope cut, a bug).
- One **register of open items**: nothing is open unless it is here, each line says what it blocks
  — so work continues past unknowns without losing them.

## How to build it

With the Skill **`create-requirements-doc`**: read the conventions and the operating manual's
constraints; work through the source section by section; one verifiable `REQ-nnn` per obligation,
written in the INCOSE statement form with its attributes (conventions §2.1); mark everything preliminary; flag ambiguities inline instead of resolving them. Then dispatch
**`review-requirements-doc`** through `run-tier2-review` — the reviewer derives from the source
before opening the draft. Changes afterwards only through `modify-requirements-doc`; open items
through `log-open-issue`.

## What it looks like

```markdown
## 1. Document-level revision history
| Rev | Date | Change | Trigger | IDs |
|---|---|---|---|---|
| 7 | YYYY-MM-DD | REQ-022 tolerance reading changed from absolute to relative | owner ruling after review | REQ-022, EVAL-022c |

## 6. MODULE-balance-engine
| ID | Requirement | Rationale | Source | Module | Verification | Status | Reviewer |
|---|---|---|---|---|---|---|---|
| REQ-021 | When the daily cut-off hour is reached, the system shall compute the calculated balance as opening stock + receipts − deliveries. | The regulation's daily reconciliation | REG-3.2.1 | MODULE-balance-engine | test — EVAL-021a–b | reviewed | review log YYYY-MM-DD |
| REQ-022 | When the calculated and measured balances differ by more than 0.5 % of the measured balance, the system shall raise a reconciliation alarm. | The regulation's tolerance; percentage relative per owner ruling, rev 7 | REG-3.2.4 | MODULE-balance-engine | test — EVAL-022a–c | reviewed | review log YYYY-MM-DD |

## 13. Open items
- **REQ-089** — Opening balance at go-live: measured or declared? *Blocks:* nothing; interim:
  measured. Dossier: `open-questions/REQ-089-opening-balance.md`. Who: client.
```

## How it is checked

- Structure (Tier 0): every entry has ID, statement, rationale, source, module, verification method,
  status and reviewer; one `shall` per statement; no `reviewed` without a reviewer.
- Form: the INCOSE characteristics and writing rules of conventions §2.1 — the reviewer names the
  characteristic each finding breaks.
- Content: an independent regenerate-and-diff review per change, logged in `evals/eval-logs/`.
- Traceability: `governance/evals/audit-YYYY-MM/traceability.py` lists requirements no tested case reaches.
