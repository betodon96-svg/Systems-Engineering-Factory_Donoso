# Operating manual — conventions and pointers

*The agent's project instruction file, read at every session start (as `CLAUDE.md`, `AGENTS.md` or
the harness's equivalent). Paths are relative to the governance folder; the italic passages are
written by the owner at bootstrap.*

```factory-record
record: Operating manual
path: governance/operating-manual.md
what: The agent's project instruction file, read automatically at every session start: constraints, document index, session-start protocol, the build sequence that invokes the Skills in order, the checking regime in one line each.
subsystem: method (cuts through the data layer and the agentic harness)
pattern: thin — points, never defines; edited by owner rulings
confidential: project paragraph only — the rest is generic
built-with: no Skill — written with the owner at bootstrap
created-by: owner with the producer (bootstrap)
changed-by: owner rulings, recorded by the producer
reviewed-by: none
read-by: every session (start), run-tier2-review, modify-architecture-doc, create-dev-log-entry
owns: the build sequence (steps 1–7)
references: every record in this tree, by path
size: — (set when the record is made real)
```

This file is intentionally **thin**. It holds conventions, process rules, and pointers to other
documents — it never defines a requirement, use case, eval case, or reading of the source
obligation itself. That content lives in the dedicated documents this file points to, each with
its own revision history. The owner rejected embedding requirements here specifically so that a
future edit to this file can never silently supersede or erase a prior requirement as compromises
get made over time. If you're about to write requirement content directly into this file, stop —
go to `governance/requirements/` instead.

## What this project is

*One paragraph, written by the owner at bootstrap: the product, who it serves, the source
obligation it must satisfy, and what the product's core output is.*

## Non-negotiable constraints

- **The shipped product is fully deterministic. No LLM/GenAI runs at runtime in the product.**
  Hard requirement, not a preference — it keeps the product cheap to operate and its behaviour
  fully specifiable and testable.
- GenAI is used **only during development**: drafting and reviewing requirements, code, and
  process artifacts.
- Any future GenAI-powered feature must stay clearly secondary and must never become
  load-bearing for the compliance output.
- **Small team, possibly one person.** The owner may be the entire governance function — no
  separate compliance, legal or QA team. The process rigour in this repository exists to
  substitute for that missing structure and to produce audit evidence.

## Repo layout

- **`product/`** — the deployable source code. Clean release/tag history; no process documents.
- **`governance/`** — source obligation text, meeting transcripts, this file, the requirements
  doc, use-case doc, architecture, roadmap, eval sets, eval logs, bug/change log, dev log, and
  the Skills library.

Governance-side logs reference product changes **by commit SHA**, not by duplicating code.

## Conventions

All shared conventions — the traceability ID scheme (`REG-x.y → REQ-nnn → EVAL-nnn(a/b/…) →
MODULE-x`), the `status: draft | reviewed | approved` field, preliminary-content marking,
baseline/change-control rules and the checking regime — are defined once in
[`conventions.md`](./conventions.md). Every artifact and every Skill follows those rules by
reference; none restates them.

## Document index

| Content | Location |
|---|---|
| Conventions reference (read this first) | `governance/conventions.md` |
| Source obligation text (regulation, standard, contract) | `governance/regulation/` |
| Meeting transcripts | `governance/transcripts/` |
| Requirements doc | `governance/requirements/` |
| Use-case doc | `governance/use-cases/` |
| Architecture doc (C4 + UML, Mermaid) | `governance/architecture/` |
| Roadmap (living Now/Next/Later status) | `governance/roadmap/` |
| Module status pages | `governance/modules/` |
| Open-question dossiers (detail behind the requirements doc's open items) | `governance/open-questions/` |
| Eval sets | `governance/evals/eval-sets/` |
| Eval logs | `governance/evals/eval-logs/` |
| Review plan (owed independent reviews) | `governance/evals/review-plan.md` |
| Bug/change log | `governance/logs/bug-change-log.md` |
| Dev log | `governance/logs/dev-log.md` |
| Skills library | `governance/skills/` |

## Session-start protocol

Read at the start of **every** session, before doing anything else — deliberately short, so it
actually gets done rather than skipped. All three together stay under ~700 lines:

1. `conventions.md` — the traceability and status rules.
2. `requirements/requirements.md` — **in full, including its open items**. This is the master
   document: when a requirement and any other artifact disagree, this one wins. It is short
   enough to read whole, and reading it whole is the point — the open items and cross-module
   blockers are exactly the content a scoped read would skip.
3. `roadmap/roadmap.md` — what's in flight, what's next, and what each module is blocked by.

Read **on demand, scoped to what you're touching** — not on a cadence:

- `architecture.md` — when designing a new module or changing an existing module's design. It is
  a *derived* document, not a session-start read.
- Eval sets, eval logs, dev log, bug log — when working on the specific thing they cover.
- Source obligation text — when deriving or reviewing a requirement, always directly, never via
  another document's summary of it.

Reviewing everything every session is counterproductive and produces perfunctory reading. The
three documents above are in the always-read tier because they are load-bearing for choosing the
next action and cheap to read in full.

## Local dev environment

*Record here any failure that is loud, misleading, and hits at session start before an agent has
reason to open the product README.* For example: a database that is not running in
a fresh container produces a wall of connection errors that look like a broken test suite and are
not; and where the database engine is itself a requirement, a suite that passes against a
substitute is not evidence.

## Building a module — the Skill sequence

Skills are not passive references to consult if remembered; this is the order they run in.
Skipping a step is a process defect, not a shortcut.

**Read each Skill at the point of use, from the file — do not work from your memory of what it
says.** Open it when you reach its step. This binds hardest when *you* wrote the Skill: authoring
one produces a strong sense of knowing its contents, and that is exactly when the gap between what
it says and what you recall goes unnoticed. *Why:* a rule can be written and then broken
by its own author in the same session — codified, but not open at the moment it applied.

1. **Requirements exist and are at least `draft`** — if not, `create-requirements-doc`, then
   `review-requirements-doc`.
2. **`create-eval-set`** — specify the `EVAL-nnn` cases. Usually before implementing, but the
   order is not the rule (`conventions.md` §9.2): the cycle *specify, run, analyse, improve,
   adapt* must run every stage at least once and close in independent review. What the order used
   to guard against — cases shaped by what the code does — is guarded by the source: no expected
   value is ever taken from the code's own output, and every case records where its value comes
   from. When a test is written first (an operation tried together, a failure observed, a
   reviewer's mutation), its row is written before the cycle closes.
3. **Implement** the module, then implement the specified tests. (No `create-code` Skill exists by
   design — writing code is ordinary development, tracked by the roadmap.) Two kinds of code do
   have Skills, because each has rules a review keeps finding broken: a screen —
   **`build-ui-screen`**; the synthetic data feed — **`generate-synthetic-data`**. Anything a user
   sees is not done until **`verify-running-app`** passes against the running server; the suite
   alone has missed logic defects that were visible on screen.
4. **`review-eval-set`** and **`review-code-change`** — both independent, both in a fresh session
   with no shared context from whoever built the module. **Launched only through
   `run-tier2-review`**: the requesting session dispatches the review to an independent reviewer
   and never performs it itself.

   **Pin the revision, not just the tree.** When a review runs in an isolated worktree, tell the
   reviewer the exact commit it must be at and give it a content check it can run — *"`git
   rev-parse --short HEAD` must print X, and `ls <a file that exists only at X>` must succeed."*
   Verifying the worktree *path* is not sufficient and does not fail loudly: worktrees are
   provisioned from the default branch, which can be many commits behind the development branch: a
   reviewer can be sent to audit a module that **does not exist** at the revision it was given, and
   the path check still passes.
5. **Split the findings, then route each half.**
   - **What you will not fix here** — open questions, cross-module blockers, obligations owned by
     an unbuilt module — is *transmitted upstream*: to the requirements doc as a `REQ-nnn`,
     referenced from the affected module's roadmap entry, with a dossier in `open-questions/` if
     the analysis needs more than a line — the **`log-open-issue`** Skill. An eval-set document is
     never a valid final home for an open item.
   - **What you will fix here** — defects — goes to step 6.
6. **Apply the fixes**, then **re-review the changes** — back to step 4, scoped to what changed. A
   full iteration is write → review → fix → **review again**, and it is not finished until a pass
   returns no material findings.

   Not a fixed number of rounds: *review until confident, not to an arbitrary count*. One round is
   the minimum, not the target — a fix is written under the assumption that the reviewer already
   found everything, which is precisely the assumption that lets a fix introduce a new defect
   unexamined. Re-review is cheap because it is scoped to the delta; skipping it is what makes the
   first review's value decay.
7. **Write it down where it belongs** — three checks, each with its own trigger:
   - **`update-roadmap`**, always.
   - **The architecture**: run the architecture inventory
     (`skills/modify-architecture-doc/inventory.py`). If it marks anything (`!!`), or the build
     added a model, command, cross-module import, external input or output, or a scope decision,
     the document is due: **`modify-architecture-doc`**. A revision row alone is not an update.
     *Why: builds logged only as revision rows leave the diagrams describing an older system,
     and a Skill that nothing invokes does not run.*
   - **The dev log**: an entry only when the work produced a **decision with its reasoning, or a
     lesson**, that no other record holds — **`create-dev-log-entry`**. Point at the rest
     (commits, roadmap, requirement and eval IDs) rather than restating it.

   Before showing the result to anyone outside the project: **`stand-up-demo`**.

Deployment and runtime configuration (settings, dev-container, hosting blueprint, deploy scripts)
is code no eval set covers: its independent gate is **`review-deployment-config`** (configuration that
passes its author's checks can still fail in the real service). The current plan of owed reviews, module by module with their Skills, is
`evals/review-plan.md`.

*Why:* a Skill library that nothing invokes lies unused — a module can be read, built, tested and
documented in one session by one agent with the eval and review steps skipped. This section is what
invokes the Skills.

## Evals and the checking regime

Defined in **`conventions.md` §9**. In one line each, so the pointer is usable at session start:

- **The oracle sets the regime.** Executable artifacts: Tier 0, deterministic verification,
  mutation, independent review. Knowledge artifacts: Tier 0 and independent review only — never a
  simulated verification.
- **Tier 0 for everything:** structural checks, and *does it run or render*.
- **The eval is primary** — a specification of the producer; it runs on every change; its log,
  null results included, is what tells a real eval from a tautology.
- **Independence is graded** by what an error would cost, and reviews are dispatched through
  `run-tier2-review`; a good harness is reused across similar artifacts, with tailoring.
- **The owner is not a tier**: direction and adjudication, plus operational validation and
  calibrating the reviewers.

## Explicitly out of scope for this process design

*Listed by the owner at bootstrap.*

## Deferred (not dropped)

Anything deferred out of the first release (for example: security hardening beyond
baseline hygiene, hosting at scale, customer access management) must appear in the
requirements doc as status-tagged deferred requirements so it is never rediscovered from scratch.
