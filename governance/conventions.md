# Governance Conventions Reference

*The conventions every record and Skill follows. Adapt the ID scheme and the requirement patterns at
bootstrap; keep the rest.*

```
status: draft
last-updated: <set at bootstrap>
reviewer: (none yet — pending the owner's review)
```

```factory-record
record: Conventions reference
path: governance/conventions.md
what: The single definition of the traceability IDs, status field, preliminary marking, the two change-control patterns, rationale logging, diagramming standard, how to write a Skill, and the checking regime. Every Skill and record points here instead of restating.
subsystem: method (cuts through the data layer and the agentic harness)
pattern: B-like — edited in place with last-updated; amended by owner rulings
confidential: no — generic
built-with: no Skill — written with the owner at bootstrap
created-by: owner with the producer (bootstrap)
changed-by: owner rulings, recorded by the producer
reviewed-by: none yet
read-by: every session (start), every Skill
owns: the ID scheme (REG, REQ, EVAL, UC, MODULE), status values, Patterns A and B, the checking regime
references: operating-manual.md
size: — (set when the record is made real)
```

This is the **single, shared definition** of the conventions used across every artifact
in this project: traceability IDs, the status field, preliminary-content marking, and
baseline/change control. Every Skill and every artifact template **points to this
document** rather than restating these rules. If you find a rule duplicated somewhere
else, that's a bug — fix it by deleting the duplicate and pointing back here.

This document itself follows its own rules below (status field, revision history).

---

## 1. Purpose

The owner may be the sole developer, PM, and governance function of the project. There is no
separate compliance/legal/QA team. These conventions exist to substitute for that missing
organizational structure and to produce audit evidence — the compliance output carries
the owner's personal accountability to the regulator, so every artifact needs to be able to
answer, later, under scrutiny: *what did this say on date X, why did it say that, and
what proves it's correct?*

## 2. Traceability ID scheme

A single chain runs through every artifact:

```
REG-x.y  →  REQ-nnn  →  EVAL-nnn(a/b/…)  →  MODULE-x
```

| ID | Meaning | Format | Lives in |
|---|---|---|---|
| `REG-x.y` | A specific clause/section of the regulation | Matches the regulation's own section/subsection numbering (e.g. `REG-3.2`) | `governance/regulation/` |
| `REQ-nnn` | A requirement derived from one or more `REG-x.y` clauses | 3-digit zero-padded, sequential project-wide, never reused even if a requirement is retired (e.g. `REQ-014`) | `governance/requirements/` |
| `EVAL-nnn(a/b/…)` | One or more test/eval cases proving a `REQ-nnn` is met | Same number as its parent requirement, plus a lowercase letter suffix when a requirement needs more than one case (e.g. `REQ-014` → `EVAL-014a`, `EVAL-014b`) | `governance/evals/eval-sets/` |
| `MODULE-x` | The code module implementing one or more requirements | Short kebab-case module name, not numbered — modules are named architectural components, not a sequential list (e.g. `MODULE-record-export`) | `product/` (referenced by name; the module itself lives in the product repo/directory) |

Rules:

- **Many-to-many is normal.** One `REQ-nnn` may trace to more than one `REG-x.y` clause
  (a requirement synthesizing several related clauses). One `MODULE-x` may implement
  several `REQ-nnn`s, and one `REQ-nnn` may need code in more than one `MODULE-x`. Record
  every link explicitly — don't assume 1:1.
- **IDs are never reused or renumbered.** If a requirement is dropped, its ID is marked
  retired in its revision history (see §5), not deleted, and not reassigned to a new
  requirement.
- **Every artifact that references another artifact does so by ID**, not by restating its
  content. Cross-repo references (e.g. a governance-side log entry pointing at product
  code) use the ID *plus* a commit SHA (see §6).
- **No requirement, eval case, or module linkage is ever defined only in `operating-manual.md`.**
  `operating-manual.md` may point at IDs; it never originates them.

## 2.1 How a requirement is written — the INCOSE form

Requirements follow the INCOSE *Guide to Writing Requirements* (GtWR), version 4
(INCOSE-TP-2010-006-04, July 2023), which is aligned with ISO/IEC/IEEE 29148. The guide calls the
statement together with its attributes a **requirement expression**; this project records both.
The source obligation holds the *needs* (a regulation's clauses, a standard, a contract, a client's
specification); each `REQ-nnn` is the requirement transformed from them, and the transformation is
what the review checks.

**The statement.** One sentence, active voice, exactly one `shall`, and **the system as its
subject**:

```
[When <condition>,] the system shall <action> <object> [<performance, with units and tolerance>].
```

Requirements derived from the source obligation are **system requirements**: they state what the
system of interest must do, and *the system* is their subject — defined once in the glossary as the
product (or written as its defined name). They never name a module: which module satisfies a
requirement is a design decision, recorded in the **Module** attribute as an allocation, and it can
change without the requirement changing. Only a **derived** requirement, written for one element
after the architecture has allocated work to it, takes that element as subject
(*The <element> shall …*) and cites its parent `REQ-nnn` as its source.

Choose the project's agreed set of patterns at bootstrap and list it here — the EARS patterns are a
common choice: ubiquitous (*The system shall …*), event-driven (*When …, the system shall …*),
state-driven (*While …, the system shall …*), unwanted behaviour (*If …, then the system shall …*),
optional feature (*Where …, the system shall …*).
The GtWR's first rule, *Structured Statements*, asks that every statement follow one agreed pattern.
`shall` is the only modal verb in a requirement statement; goals, facts and descriptions are written
elsewhere, not as weaker requirements.

| Not a requirement | Requirement expression |
|---|---|
| *The system should respond quickly and log errors where possible.* | **REQ-031** When a sensor reading is outside its valid range, the system shall mark the sample invalid within 100 ms. *Rationale:* invalid samples must not reach the calculation (REG-4.2). *Module:* MODULE-acquisition. *Verification:* test — EVAL-031a–c. |
| | **REQ-032** The system shall record each invalid sample in the event log with its timestamp and sensor ID. *Rationale:* the audit trail (REG-4.5). *Module:* MODULE-acquisition, MODULE-event-log. *Verification:* test — EVAL-032a. |
| *The acquisition module shall …* in a system requirement | Names a design decision; the subject is the system, and the module is the allocation |

The left-hand sentence breaks four rules at once: a weak modal (*should*), a vague term (*quickly*),
an escape clause (*where possible*), and two obligations joined by *and*.

**The attributes.** Every `REQ-nnn` carries at least:

| Attribute | Content |
|---|---|
| ID | `REQ-nnn` (§2) |
| Statement | in the form above |
| Rationale | why it exists — the intent of the source, or the decision that set a value; the *why* never goes inside the statement |
| Source | the `REG-x.y` clause(s) — or the parent `REQ-nnn` when derived from a higher-level requirement |
| Module | the allocation: the `MODULE-x` (or other configuration item) that will satisfy it — never the statement's subject |
| Verification method | **inspection, analysis, demonstration or test** — and the `EVAL-nnn` cases. For inspection and analysis the case is a check a reviewer performs and logs; for test, an executable case |
| Status · reviewer | §3 |
| Open items | `O-n`, when the statement holds an interim value (below) |
| Revision history | §5 |

The GtWR defines further attributes (priority, risk, stability, owner, and others); add those the
project needs at bootstrap and list them here.

**Unstated values.** A statement that needs a number the source does not give carries an interim
value, marked `(interim, O-n)`, and the open item is registered with what it blocks and who decides
(`log-open-issue`). Never leave *TBD* inside a `shall`: a requirement with a gap cannot be verified.

**The characteristics, and where this method checks each.** The GtWR defines what a well-formed
requirement, and a well-formed set, must be. The rules below produce most of them; the review and
the eval sets check the rest.

| | Characteristic | Checked by |
|---|---|---|
| C1 | Necessary | the Source column: a requirement that traces to no clause is removed, or raised as an open item |
| C2 | Appropriate — to the level of its entity | review: a system requirement has the system as subject and states what it must do, not how; modules appear only in the allocation |
| C3 | Unambiguous | the writing rules below; the reviewer's independent derivation reads it one way only |
| C4 | Complete | conditions, units and tolerances stated; interim values marked and registered |
| C5 | Singular | one `shall`, one capability |
| C6 | Feasible | the architecture and the owner, against the constraints in the operating manual |
| C7 | Verifiable | `create-eval-set`: every requirement gets cases; one no case can check goes back upstream |
| C8 | Correct | `review-requirements-doc`: regenerate-and-diff against the source |
| C9 | Conforming | Tier 0: pattern, ID, attributes present |
| C10 | Complete — the set | the review's *missing obligations* check; the traceability audit from source to requirement |
| C11 | Consistent — the set | one glossary; no conflicts or duplicates — specifying eval cases is where conflicts surface |
| C12 | Feasible — the set | the roadmap and the owner |
| C13 | Comprehensible — the set | grouped by module, with the module index |
| C14 | Able to be validated — the set | the use cases, and an end-to-end case built from the client's own demonstration |
| C15 | Correct — the set | regenerate-and-diff over the whole document at a baseline |

**Writing rules.** The GtWR's rules, by title — their numbers differ between editions, so cite the
edition your organisation uses:

- **Active voice**, *the system* as the subject of a system requirement (the element only in a
  derived requirement); a subject and verb **appropriate** to that level.
- **Defined terms**, used the same way everywhere — one glossary.
- **Quantified**: units, ranges and tolerances; no vague terms (*plausible, fast, adequate,
  user-friendly, robust*).
- **No escape clauses** (*if possible, as appropriate, where practical*) and **no open-ended lists**
  (*including, etc., and so on*).
- **No combinators** joining two obligations (*and, or, and/or*) — split them; **no pronouns** that
  point at another statement; **no purpose phrases** — the *why* is the rationale.
- **Conditions explicit**, stated first; **positive** statements where a positive one can be checked.
- **Absolutes and superlatives** (*all, never, 100 %, best*) only when meant and checkable.
- **Solution-free at its level**: the entity's need, not its design.

## 3. Status field

Every artifact (requirements doc entries, use-case doc entries, eval sets, and the
artifacts' containing documents) carries a status field with exactly one of three values:

```
status: draft | reviewed | approved
```

- **`draft`** — authored (by the owner or AI-assisted), not yet independently checked against
  source material.
- **`reviewed`** — has passed the applicable review (tier-2 independent reviewer agent
  using regenerate-and-diff against the regulation, see the eval architecture in
  `governance/evals/`, and/or the owner's own review) with no open findings.
- **`approved`** — the owner has explicitly signed off; only `approved` content is eligible
  to be included in a named baseline (§5).

Every artifact also carries a **reviewer name/identifier** field alongside status — a
status of `reviewed` or `approved` with no reviewer identified is invalid and should be
treated as still `draft`.

## 4. Preliminary-content marking

Any content that is unconfirmed or has not yet cleared review must be **visually marked**
so it can never be mistaken for settled content, even out of context (e.g. pasted into a
message, or read months later):

- Wrap preliminary passages in *italics*, or
- Prefix the passage/section with an explicit `[PRELIMINARY]` tag.

This is required for `status: draft` content specifically (content that is `reviewed` or
`approved` should not carry the marking — remove it as part of the review step). Use
whichever of the two marking styles fits the artifact's format; be consistent within a
single document.

## 5. Baseline & change control

Follows standard requirements-engineering practice (cf. ISO/IEC/IEEE 29148; the same
pattern used by DOORS/Jama/Polarion):

- **Every requirement (and, by extension, every use-case entry) has a stable ID and a
  full revision history.** When something changes — a bug fix, a new reading of the
  regulation, a client-driven compromise, a scope cut — the change is **appended as a new,
  dated revision with rationale**. The prior revision is never silently edited away or
  overwritten; it stays in the history as the record of what was true when.
- A revision entry, at minimum, records: date, author (human or AI-assisted + who
  reviewed), what changed, and **why** (the rationale — see §6).
- **Named baselines** are frozen periodically as immutable snapshots (e.g.
  `v1.0 — submitted for MVP client validation`). A baseline captures the exact state of
  the requirements doc (and linked use-case doc) at that date, for audit reference — an
  auditor or the regulator may need to know exactly what spec was in effect on a given
  submission date. Only `approved` content goes into a named baseline.
- Baselines are additive markers over the revision history, not separate copies — tag the
  revision history at that point rather than forking the document.

### 5.1 Two change-control patterns, chosen by what the artifact *is*

Not every artifact takes the same treatment. Applying one pattern uniformly is what allows
sections of a document to drift out of agreement with each other unnoticed.

**Pattern A — item registers (in-place, append-only).** Documents that are a *register of
individually-addressable items*: the requirements doc (`REQ-nnn`), the use-case doc, eval
sets (`EVAL-nnn`). Each item carries its own ID, status, and revision history; the file
itself is edited in place at a stable path and never versioned as a whole. A stable path
matters here — `requirements.md` is the master document every other artifact and agent
references by path, and the per-item history already makes each change auditable.

**Pattern B — whole-document statements (in-place, with a version delta).** Currently **the
architecture doc only**. Documents that are a *single coherent statement* whose sections
must agree with each other, rather than a register of independent items.

- The document is **edited in place at its stable filename**
  (`governance/architecture/architecture.md`). No archive copies, no numbered files — git
  already holds every prior state, and `git log -p` already produces the diff between any
  two of them. Duplicating that in the working tree adds files to keep straight and buys
  nothing.
- The document carries a **"Changed since v(n−1)"** section, rewritten each version, stating
  what changed, why, and — critically — **what was checked for consistency and found still
  valid**.
- The version number lives in the revision history, as with Pattern A.

**Why this differs from Pattern A at all**, given both edit in place: the unit of review.
A Pattern A change is scoped to the items it touches — a `REQ-nnn` changes, its own history
records it, and no claim is made about the rest of the document. A Pattern B change obliges
the author to state what *else* they verified still holds, because in a document whose
sections must agree with each other, changing one section can silently invalidate another.

That obligation is the whole pattern, and it is the one thing git cannot supply: a diff
shows what changed, never what the author looked at and found still correct. This project
has already had exactly that failure — `architecture.md` §9 restated `requirements.md`
§13's open items and went stale across two revisions while every other section stayed
accurate, and no revision-history row revealed it.

**Corollary, applying to both patterns: point, never restate.** An artifact that copies
another artifact's content becomes a second source of truth that drifts. Reference the
owning document and ID instead. Where §9 above restated open items, it should have pointed
to them.

## 5.2 Writing a Skill: state a property and its check, not an action

A Skill rule must say what property must hold and how to check it — never only an action to
take or avoid.

"Never import the constant you are testing" describes an action to avoid at a moment you
must first recognise as that moment. "The suite must fail when this constant changes —
verify by changing it" describes a property that can be checked afterward, by anyone, without
having recognised anything at the time. The first depends on recall landing at exactly the
right instant; the second does not depend on recall at all.

Where a rule genuinely cannot be given a mechanical check, say so **inside the rule**, so its
reliance on judgment is visible rather than quietly assumed. A rule that looks enforceable
and isn't is worse than one that admits it needs care, because it buys false confidence.

This convention exists because the failure it describes has already occurred here, and the
instruction being codified did not prevent it — see `operating-manual.md`'s note on reading Skills at
the point of use.

## 5.3 Check the artifact, not an account of the artifact

Every control in this repository rests on one habit: a claim is verified against its
**source**, not against something that describes the source. Requirements are derived from
regulation text rather than from another document's summary of it; reviewers re-derive rather
than reading a draft's own account of itself; `review-eval-set` step 4 requires opening
`requirements.md` to confirm a transmission actually happened rather than trusting the eval
set's claim that it did.

**This applies to review outputs too, and that is the case most easily missed.** A review's
summary compresses away the conditions its findings depend on. Acting on the summary rather
than the log reproduces exactly the failure the review was reporting.

*Why:* a finding "corrected" on the strength of a summary, while the full log that states the
condition is one file read away, reproduces the very error the review reported.

The operational rule: **when a summary and an artifact both exist, read the artifact.** A
summary is a pointer to evidence, never the evidence.

## 6. Rationale-logging convention

Used consistently by the requirements doc's revision history, the bug/change log, and the
dev log — one convention, applied everywhere a "why" needs to be recorded:

- State **what changed**, **why** (the triggering event: bug report, regulation
  re-reading, client request, scope decision, etc.), and **what it affects** (IDs touched,
  using the traceability scheme in §2).
- Cross-repo/cross-artifact references point at other artifacts **by ID**, and at product
  code changes **by commit SHA** — never by duplicating code or requirement text inline.
  Example: `Fixes REQ-014 (see MODULE-record-export @ a1b2c3d)`.
- Rationale is written for a future reader who has none of today's conversational
  context — assume they only have this entry, the ID it points to, and the commit it
  cites.

## 7. Diagramming standard

Architecture is modeled with **C4 + UML, rendered as Mermaid**, stored as text (either
fenced ```mermaid``` blocks inside the architecture doc, or standalone `.mmd` files for
diagrams large enough to clutter the doc). Not SysML: SysML earns its cost when hardware,
mechanical, and software elements are being co-modeled with parametric/requirements
diagrams. Here the hardware is a fixed external interface, not something this project
models, and the `REG-x.y → REQ-nnn → EVAL-nnn → MODULE-x` chain (§2) already does what
SysML's requirements diagrams exist for — a second requirements-modeling layer on top
would just duplicate it.

Text-based diagrams matter here specifically because this project's whole audit posture
depends on artifacts being reviewable and diffable under the same baseline/change-control
rule as everything else — a binary diagramming-tool file doesn't diff meaningfully and
can't be reviewed the way a text artifact can.

- **C4 model** (Context → Container → Component → Code) for the system architecture
  views.
- **UML** for what C4 doesn't cover: sequence diagrams for use-case flows (one per
  significant `UC-nnn`), and class/ER diagrams for the data model.
- **Two audiences, two layers**: Context and Container diagrams are the client-facing
  layer — plain boxes and arrows, no implementation jargon, safe to show in a client
  meeting. Component diagrams, sequence diagrams, and class/ER diagrams are the
  dev-facing layer — assume familiarity with the system.
- Every architecture element that implements a requirement links to its `MODULE-x` ID
  (§2), the same ID used in the eval sets and, eventually, the product code — a Component
  in a diagram and a module in the codebase should be recognizably the same thing under
  the same name.

**Known Mermaid syntax pitfalls** (found the hard way — verify against these before
treating a diagram as done, since GitHub's renderer fails silently-ish with a parse error
rather than a helpful message):

- **No semicolons inside sequence-diagram message text.** `;` is an alternate statement
  terminator in Mermaid's sequence-diagram grammar, same as a newline — a label like
  `Build X; validate; package` gets chopped mid-parse. Use commas instead.
- **No escaped/nested double-quotes inside C4-diagram labels** (`Person(...)`,
  `System(...)`, `Rel(...)`, etc.). A description like `"...the \"program\"..."` crashes
  the C4 renderer. Rephrase without inner quotes rather than escaping them.
- Before treating any diagram as final, render it — either via the Artifact tool (Mermaid
  renders natively there) or `npx @mermaid-js/mermaid-cli`, pointed at the pre-installed
  Chromium (`PLAYWRIGHT_BROWSERS_PATH`) via a puppeteer config — rather than eyeballing
  the syntax. GitHub's renderer and the one used here don't always agree on edge cases.

## 8. Where this document is used

Every Skill in `governance/skills/` links back to this document instead of restating
these rules. If you're writing a new Skill or artifact template and find yourself about
to explain the ID scheme, the status field, preliminary marking, baseline/change control,
or the diagramming standard again — stop, and add a pointer to this file instead.

## 9. Evals and the checking regime

**Eval** here means any check that establishes whether an
artifact meets what it must: an automated test for executable artifacts, an independent
review for knowledge artifacts. The **eval suite** is all of them together.

### 9.1 The oracle sets the regime

What decides how an artifact is checked is not whether it is code but whether it has an
**oracle** — something that objects automatically when it is wrong.

| Artifact class | Oracle | Regime |
|---|---|---|
| **Executable** — product code, scripts, diagrams-as-code, generated decks | Yes: the suite fails, the renderer fails | Tier 0 · deterministic verification · mutation · independent review |
| **Knowledge** — requirements, readings of the regulation, architecture, eval-set specifications, reviews, plans, analyses | No | Tier 0 · independent review in the form that fits (§9.3) · provenance and honest marking |

**Where no oracle exists, verification must not be simulated.** A check that cannot fail is a
non-check, not a weak check — mutation testing does not transfer to prose.

**Tier 0 applies to both classes, and needs no specification.** Minor issues — an ID missing
or malformed, a status field empty, a revision entry absent where the artifact's pattern
requires it, a link that does not resolve — are corrected directly, before any content
review, without launching a deterministic or a judgement check. Unlike the other two tiers,
Tier 0 is not written into an eval set or a Skill: it is **agreed explicitly in session**,
and the owner usually approves it there. **"Does it run or
render", not "does it parse":** a diagram is checked by rendering it, a deck by opening it, a
script by running it against its real consumer. A Tier 0 issue that keeps recurring is no
longer Tier 0: under the promotion rule (§9.8) it becomes a deterministic check.

### 9.2 The eval is primary

*Primary* means the eval is the check that runs, not that it outranks the requirement it derives from.
When an eval and its requirement diverge, either may be the one that is wrong: the divergence is raised as
a change request against that record (`modify-requirements-doc` or `modify-eval-set`) and registered until
resolved. A divergence is a temporary state, never a precedence.

The work is produced by a generator (an agent), whose next output does not exist yet. So an
eval is a **specification of what the producer may be relied upon to produce**, not a check
of one output; the requirement is what it traces back to. Consequences:

- Evals run **continuously** (every change), not at a gate.
- **The cycle, not the order.** An eval goes through *specify, run, analyse, improve,
  adapt*. Every stage runs at least once, but the specification need not come first: an
  operation can be done once, and what proves important and repeatable is then written down
  from what was learned. The cycle **ends in independent review** (§9.3–§9.4), so that no
  unreviewed action reaches the final product. A module is not *reviewed* until its cycle
  has closed.
- **What the order used to protect is protected by the source instead.** Every case records
  where its expected value comes from: the regulation text, a recorded reading, an observed
  failure, or a reviewer's mutation. **Never the output of the code under test** — a value
  copied from what the producer printed confirms itself, whenever it was written (§9.5).
  Holes a late specification might hide are found by an independent derivation (§9.3), not
  by chronology.
- **At the close of the cycle**, every test has a specification row and every row has a
  test. Before that, a test with no row is specification data not yet written down; after
  it, a finding. A case that pins a reading not yet confirmed (by the regulator, a verifier or real
  operation) is marked provisional until §9.9's operational validation confirms it.
- **An eval that has never failed is indistinguishable from a tautology without its record.**
  Its run history — including runs that found nothing — is what separates them (§9.6).

### 9.3 Forms of independent review

Independent review is the regime for knowledge artifacts and the validation half for
executable ones (*was the right thing built?*, checked against the source obligation, not
against the requirements document). Its form depends on the sources available:

- **Regenerate-and-diff** — where a separate source rich enough to re-derive from is held
  (the regulation, the regulator's guides). The reviewer writes its derivation **before opening the draft**;
  without that record, independence cannot be audited and must not be claimed.
- **Conformance audit against an external rubric** — where the source is thin or written by
  the same authors (e.g. requirement quality against the INCOSE characteristics).
- **Claim-level audit** — every factual claim checked against what it cites.
- **Provenance and honest marking** — what is a reading, what is preliminary, what is
  unverified, said where the claim is made.

### 9.4 Independence is graded, and harnesses are reused with tailoring

Absolute independence is not required for every check; the level is chosen per artifact by
what an undetected error would cost, and stated. In ascending strength:

1. **Self-check** by the producer — acceptable for Tier 0 and for low-stakes work, never
   reported as review.
2. **Fresh context** — a separate agent that did not produce the work (`run-tier2-review`).
3. **Fresh context and independently authored framing** — the brief and its focus areas are
   not written by the producer; the task framing is where correlation hides even in a fresh
   session.
4. **Differentiated input** — reviewers given different subsets of the sources, or a
   different model, so they *reach* different conclusions rather than being told to voice
   them. N reviewers with identical input are one check reported N times.
5. **External party** — a verifier, the regulator's acceptance of a filing, real site data.

**Reusing one review harness across many artifacts is good practice when the harness is good
and the artifacts are similar enough.** Each reuse must still ask whether the object under
test is of the same class, and tailor what differs — typically the sources, the access path
to them, the lenses, and where outputs are written. Many reviewers running the same Skill
over many modules is reuse, not redundancy; it is weak only against blind spots the
reviewers share.

### 9.5 Self-reference

**Any check that draws on the same source as the thing it checks degenerates into a
tautology, and the degeneration is not visible from inside the check.** Instances seen
here: a test computing its expected value from the table under test; an author certifying
its own revision; an author choosing the mutation that tests its own test. Property to
check: *what source does this verification draw on, and is it the source of the thing
verified?* It follows that a mutation set is chosen by someone other than the test's author.

### 9.6 Records: logs carry null results, and someone reads them

Eval logs (`evals/eval-logs/`) are append-only and record every run, including runs that
found nothing. They are **inputs**, not archives: the stopping rule (review until a pass
returns nothing material) is evaluated on them, and a finding is closed only when its
transmission upstream (§13, a dossier, a fix) can be found in the repository. *Why:
findings that are logged but never transmitted leave modules shown as reviewed when they are not.*

### 9.7 Provenance of derived values

**A value appearing in two artifacts is generated in at least one of them.** Copying is a
commitment to manual synchronisation that will not be honoured. Every derived artifact
(dashboards, module pages, decks, indexes) opens with a provenance block naming what it is
derived **from**, what **feeds on** it, and its **regeneration command** — or says *not
generated* explicitly. *Why: counts and statuses copied by hand into roadmaps, module pages and decks go
stale.*

### 9.8 Guidance is not control: the promotion rule

A rule that was skipped more than once, that must always hold and that can be checked
mechanically is **promoted to enforcement** — a test, a hook, a check in the start or commit
path — not re-worded. Writing a rule produces a strong sense of knowing it, which suppresses
re-reading exactly when the gap between text and recollection is widest (see §5.2).

### 9.9 The owner is not a tier

The owner is not a sampling or inspection layer in the verification stack. The owner sets
the question, the audience and the boundaries; obtains and selects the sources; **rules where
sources conflict**; and accepts or rejects findings. The stack reports into that function.
Two things remain the owner's to arrange, and are not sampling: **operational validation**
against real data and external authorities (a site's real readings, a filing the regulator accepts,
a verifier's certificate), and **calibrating model-based reviewers** against an expert's
judgement on a sample, so that the reviewers themselves are evaluated (§9.10).

### 9.10 Skills are evaluated too

A Skill is produced through a cycle — specify, execute, analyse, refine, reuse — and analysis
covers three objects: **the artifact** (is it right?), **the process** (time, tokens, tool
calls, errors) and **the Skill** (how did it perform, and why?). For a class of work not done
before, execute first and expect the first Skill to be rewritten, not refined. Skills are
revised after each run from what the run got wrong.

The Skills themselves have no evals yet — the method's largest named inconsistency. For
review Skills, the available instrument is **defect seeding**: plant known defects in a copy
of an artifact and measure which ones the review finds. *Proposal, not yet operated.*

