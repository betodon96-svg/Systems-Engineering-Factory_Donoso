# The Systems Engineering Factory — Architecture

```
status:      template — adapt at bootstrap
companions:  governance/ — the method (operating manual, conventions, Skills) and the data
             layer's records, real or placeholder, each with a record header · product/ and
             communications/ — placeholders for the records the harness reads and produces there ·
             governance/MANIFEST.md — records × Skills, generated · tools/ — traceability check
```

---

## 0. Summary

The factory is an **enabling system** in the ISO/IEC/IEEE 15288 sense: a system that supports a
*system of interest* — a product under development — through its life-cycle stages without being
part of what is delivered. What it produces is the product **and the evidence that the product is
right**: requirements traced to their source, verification records, review logs, decisions with
their reasons, and communication material generated from the live product.

It has **two main subsystems, and a method that cuts through both**:

| Element | What it is | Where it lives |
|---|---|---|
| **Data layer** — subsystem | The record, and it is vast: the source corpus, every knowledge, verification, status and decision record as versioned text with stable IDs, status and revision history (some 30 record types) — and, inside it, the orchestration: the review plan as work queue, the scripts that read the code back against the documents | a git repository |
| **Agentic harness** — subsystem | The agents that produce and check, under human direction: a producer session, independent reviewer agents with no shared context, parallel research agents, and their tools and runtime | an agent runtime with isolated containers |
| **Method** — cross-cutting | The rules that bind the two: the conventions define the data layer's schema (IDs, status, change control, provenance); the Skills are the harness's procedures, each naming the records it reads and writes; the operating manual sequences both at every session start | `governance/operating-manual.md`, `governance/conventions.md`, `governance/skills/` |

```mermaid
flowchart LR
  D["DATA LAYER — subsystem<br/><br/>source corpus<br/>knowledge records<br/>verification records<br/>status and decision records<br/>orchestration: queue and checks"]
  M{{"METHOD<br/>cuts through both<br/><br/>conventions<br/>Skills<br/>operating manual"}}
  H["AGENTIC HARNESS — subsystem<br/><br/>producer session<br/>reviewer agents<br/>research agents<br/>tools and runtime"]
  D ~~~ M ~~~ H
  M -. "schema of every record" .-> D
  M -. "procedures and sequence" .-> H
  H == "reads, writes, pins, reviews" ==> D
  D == "state, work queue, evidence" ==> H
```

The owner is not a layer of the stack: they set direction, adjudicate between sources, accept or
reject findings, and arrange validation against the real world.

It matures like any system: §14 lists the criteria by which its maturity is judged.

---

## 1. Scope and terms

**In scope:** the development, verification, documentation and communication of a software
product whose correctness against an external obligation (a regulation, a standard, a contract)
*is* the product. The factory's design assumes a small team — possibly one person — substituting
process for missing organisation.

**Out of scope:** the product's own runtime. A non-negotiable rule separates them: **the shipped
product is deterministic; generative AI runs only in the factory, never in the product** (§3, P1).

| Term | Meaning |
|---|---|
| System of interest | The product under development |
| Enabling system | The factory: supports the product's life cycle, is not delivered with it |
| Owner | The accountable engineer: directs, adjudicates, approves, validates externally |
| Producer | The agent session that builds or changes an artifact |
| Reviewer | An agent with no shared context with the producer, working on a pinned revision |
| Skill | A narrow, named procedure in a file, read at the point of use; states properties and their checks |
| Record | Any artifact in the data layer: versioned text with ID, status, revision history |
| Oracle | Something that objects automatically when an artifact is wrong (a test suite, a renderer) |
| Eval | Any check that establishes whether an artifact meets what it must; the eval suite is all of them |
| Source obligation | The external authority the requirements trace back to |

---

## 2. Stakeholders and concerns

| Stakeholder | Concern | Addressed by |
|---|---|---|
| Owner / chief engineer | Every decision carried through every affected record; nothing silently lost; accountability defensible | Change control (§7.3), decision propagation (§8.4), revision histories |
| Regulator or auditor | *What did the spec say on date X, why, and what proves it?* | Traceability chain (§7.1), baselines, eval logs with null results |
| Client / users | The product does what the obligation requires, and can be run | Requirements from source, verification regime (§9), running-app checks |
| Independent verifier | Evidence that can be checked without trusting the producer | Pinned revisions, regenerate-and-diff logs, mutation records |
| Team members (when adopted) | Know what to do next and how, without tribal knowledge | Session protocol, build sequence, Skills at point of use |
| Prospects, partners | What the product does today, truthfully | Decks and videos generated from the live product (§8.6) |
| Future maintainers | Why it is the way it is | Dev log (decisions and lessons only), dossiers for settled questions |

---

## 3. Architectural principles

Each principle is defined once in `governance/conventions.md`; the section is given.

| # | Principle | Consequence in the architecture |
|---|---|---|
| P1 | **Deterministic product; GenAI only in development** (operating manual) | The factory may be probabilistic; everything it ships must be specifiable and testable |
| P2 | **A thin operating manual that points, never defines** | No requirement can be silently superseded by an edit to instructions |
| P3 | **One source of truth per fact; point, never restate** (§5.1) | Derived views carry provenance (§9.7); copies are defects even when currently right |
| P4 | **The oracle sets the regime** (§9.1) | Executable artifacts get deterministic verification and mutation; knowledge artifacts get independent review — never simulated verification |
| P5 | **The eval is primary** (§9.2) | An eval specifies what the producer may be relied on to produce; it runs on every change; its log, null results included, separates a real eval from a tautology |
| P6 | **No self-reference** (§9.5) | A check never draws on the source of the thing it checks; the reviewer, not the author, chooses mutations |
| P7 | **Independence is graded** by what an undetected error costs (§9.4) | Five levels, from self-check to external party; stated per review |
| P8 | **Check the artifact, not an account of it** (§5.3) | Reviewers re-derive from sources; a summary is a pointer to evidence, never evidence |
| P9 | **A Skill states a property and its check, not an action** (§5.2) | Rules can be verified afterwards by anyone, without recall at the right instant |
| P10 | **Guidance is not control: the promotion rule** (§9.8) | A rule skipped twice that can be checked mechanically becomes a test, hook or script |
| P11 | **The owner is not a tier** (§9.9) | Human effort goes to direction, adjudication, external validation and reviewer calibration — not to sampling |
| P12 | **Skills are evaluated too** (§9.10) | Each Skill run is analysed for artifact, process and Skill; Skills are rewritten from what runs get wrong |

---

## 4. Context view

```mermaid
flowchart LR
  owner["Owner<br/>direction, rulings,<br/>approval, external validation"]
  sources["Source obligation<br/>regulation, standards,<br/>contracts, guides"]
  client["Client and domain experts<br/>answers to open questions,<br/>real operating data"]
  authority["External authority<br/>regulator, verifier,<br/>certification"]
  audience["Audiences<br/>team, prospects,<br/>partners"]
  runtime["Agent runtime<br/>models, isolated containers,<br/>sub-agents"]
  hosting["Hosting<br/>demo and production<br/>environments"]

  subgraph F["SE Factory — enabling system"]
    factory["Data layer · Agentic harness<br/>Method across both"]
  end
  product["Product under development<br/>system of interest"]

  owner -->|decisions, sources, approvals| factory
  factory -->|options, findings, status| owner
  sources -->|text read directly| factory
  client -->|answers, data| factory
  factory -->|questions a non-developer can answer| client
  runtime -->|producer and reviewer agents| factory
  factory -->|builds, verifies, documents| product
  product -->|deployed to| hosting
  product -->|filings, certificates| authority
  authority -->|acceptance or rejection| owner
  factory -->|decks, videos, reports| audience
```

Two loops cross the boundary and matter most. The **inner loop** (factory ↔ product) runs many
times a day. The **outer loop** (product → authority → owner → factory) is the only one that
validates against reality.

---

## 5. Building blocks

```mermaid
flowchart TB
  subgraph D["DATA LAYER — git repository"]
    SRC["Source corpus<br/>obligation text, transcripts,<br/>project handover"]
    KN["Knowledge records<br/>requirements and open-items register,<br/>use cases, architecture, dossiers"]
    VR["Verification records<br/>eval sets, eval logs, review findings,<br/>suite audits"]
    ST["Status records<br/>roadmap and dashboard,<br/>module pages and index"]
    DC["Decision records<br/>dev log, bug-change log,<br/>revision rows"]
    OR["Orchestration<br/>review plan as work queue,<br/>inventory, traceability and consistency checks, hooks"]
    DV["Derived views<br/>manifest, decks, videos"]
  end
  subgraph M["METHOD — cuts through both"]
    CV["Conventions<br/>schema of every record"]
    OM["Operating manual<br/>session protocol, build sequence"]
    SK["Skills<br/>29 procedures, each naming<br/>the records it reads and writes"]
  end
  subgraph H["AGENTIC HARNESS — agent runtime"]
    PR["Producer session"]
    RV["Reviewer agents<br/>fresh context, pinned revision"]
    RS["Research agents<br/>parallel, source-cited"]
    TL["Tools<br/>test runner, browser automation,<br/>renderers, media pipeline"]
    RT["Runtime<br/>isolated containers, credentials,<br/>network policy, session hook"]
  end
  P["Product workspace<br/>system of interest"]

  CV -.schema.-> KN
  CV -.schema.-> VR
  OM -.sequence.-> PR
  SK -.procedure.-> PR
  SK -.procedure.-> RV
  PR -->|writes| KN
  PR -->|writes| ST
  PR -->|dispatches| RV
  PR -->|fans out| RS
  RV -->|reads a pinned copy| KN
  RV -->|one log| VR
  RS -->|cited notes| KN
  OR -->|queue and gaps| PR
  PR -->|builds| P
  RV -->|runs and mutates| P
  P --> DV
  ST --> DV
  PR --- TL
  PR --- RT
```

### 5.1 Data layer — the first subsystem

The data layer is the factory's memory and most of its mass. Everything is **plain text under
version control**, so every record can be diffed, reviewed, pinned and audited. The commit SHA is
the factory's clock: logs cite it, reviews are pinned to it, decks record it. An agent arriving
cold reconstructs the whole state of the work from the repository alone — which is what lets the
factory survive ephemeral containers and context limits.

| Record family | Records (see `governance/MANIFEST.md`) | Change pattern |
|---|---|---|
| Source corpus | Obligation text and guides (original + text), meeting transcripts, project handover, test and operating data (synthetic; real, private and pseudonymised) | Immutable inputs |
| Knowledge | Requirements with the open-items register (`REQ`), use cases (`UC`), architecture (C4 + UML in Mermaid), open-question dossiers, research reports with their cited notes | A: item registers · B: whole-document statement |
| Verification | Eval sets (`EVAL`) and the module test suites that execute them, reviewer mutation sets, eval logs (append-only, null results included), consolidated review findings, suite audits (facts, report, owner decisions) | Specs as registers; logs append-only |
| Status | Roadmap with status dashboard, module pages and index | Edited in place, each change with a revision row |
| Decisions | Dev log (decisions and lessons only), bug/change log, revision rows | Append-only |
| Orchestration | Review plan (the queue), architecture inventory, traceability audit, structural rule tests, consistency checks, the agent runtime description and its session-end hook | Living; scripts |
| Derived views | Manifest, decks with their sources table, videos with their coverage table, independent analyses | Regenerated; carry provenance | 4 deck editions, 2 videos, 1 analysis |

**Every record opens with a record header** — a `factory-record` block stating what it is, its
subsystem and change pattern, whether it is confidential, which Skills create, change, review and
read it, which IDs it owns and references. The headers make the data layer self-describing:
`tools/check_traceability.py` checks them against the Skills library and every cited path, and
generates the manifest. Records that hold project data start as **placeholders**: each keeps
the header and explains, in five fixed sections, the record's purpose, what it accomplishes, how to
build it (with its Skill, or by hand where none exists yet), what it looks like (a generic example)
and how it is checked — the check fails a placeholder missing any of them. The factory can be
migrated to another project or demo with its traceability intact.

**Orchestration lives in the data layer, not in a separate engine.** The repository holds the
program the agents follow: the session protocol says what to read first; the build sequence says
which Skill runs next; the review plan is the queue of owed independent reviews; scripts read the
code back against the documents; a hook refuses to end a session with uncommitted work.

### 5.2 Agentic harness — the second subsystem

- **Producer session** — one agent session under the owner's direction. It authors, builds,
  dispatches reviews, routes findings, and keeps the records current. It never reviews its own
  work.
- **Reviewer agents** — launched by `run-tier2-review`: a fresh agent (never a fork of the
  producer's conversation), on a `git worktree` pinned to a commit and verified by content, with
  its own test database, given only a brief: the Skill to follow, the scope, the areas to cover
  *as questions*. It may write exactly one file — its log, which carries the mutations it chose
  and their outcomes (`governance/evals/mutation-sets/`) — and never edits, commits or pushes.
- **Research agents** — fanned out in parallel for questions that need many sources; each returns
  cited notes, synthesised by the producer into a report (`research/`). Independent analysts are
  briefed the same way for an outside view of the product (`communications/analyses/`).
- **Tools** — the test runner against the mandated stack, browser automation (smoke matrix,
  screenshots, scripted client story, step-by-step video recording), diagram and document
  renderers, deck generator, media pipeline.
- **Runtime** — isolated, ephemeral containers; credentials injected by the runtime, never typed
  into chat; a network allow-list; the session-end hook. The runtime is the one part of the harness
  that is not in git, so it is described as a record of its own (`governance/harness-runtime.md`,
  §12).
- **Direction channel** — the owner's messages. Decisions arrive as plain language and are carried
  by the producer into every affected record (§8.4).

### 5.3 Method — cutting through both

The method is not a third box beside the subsystems; it is what makes them one system.

| Method element | In the data layer | In the agentic harness |
|---|---|---|
| **Conventions** | The schema: ID scheme, status values, revision rows, Patterns A and B, provenance blocks, record headers | What a reviewer checks structurally (Tier 0); what independence level a review must state |
| **Operating manual** | The document index; which three records are read in full at every start | The build sequence: which Skill runs at which step; that reviews are dispatched, never self-performed |
| **Skills** | Each Skill names the records it creates, changes, reviews or reads — the manifest's matrix | Each Skill is the procedure an agent follows at the point of use, stating properties and their checks |

Because the method is written into the data layer (the Skills and conventions are records too),
it is versioned, reviewed and migrated with everything else — and a change to it is visible in
the same history as the work it governs.

### 5.4 Product workspace

The system of interest. Besides the product code, it holds the assets through which the harness
builds, runs and checks it — each a record with its placeholder under `product/`:

| Asset | Role in the factory | Built with |
|---|---|---|
| Module test suites (`product/apps/<module>/tests/`) | The executable half of the eval sets: one test per specified case, named after its ID | `create-eval-set` (implement step) |
| Structural rule tests (`product/apps/tests/`) | Where guidance became control: architecture boundaries (`ARQ-nn`), screen rules — fail on any violation | development, when a rule is promoted (§10) |
| Synthetic-data simulator (`product/apps/simulator/`) | Demo and test data whose faults the real engine must detect; deterministic; contained by demo mode | `generate-synthetic-data` |
| QA scripts (`product/tools/qa/`) | Smoke matrix, screenshots in both themes and widths, the scripted client story | `verify-running-app` |
| Environment bootstrap (`product/ENVIRONMENT.md`) | Idempotent setup script and safe-default settings: the workbench back in minutes after a container recycle | development |
| Scripted client story (`product/DEMO.md`) | One story told three ways — automated test, deck screenshots, video | development |
| Deployment configuration (`product/deploy/`) | Per-environment settings, the public demo's start script, demo/production guards | development; gated by `review-deployment-config` |

Test and operating data sit beside it (`data/`): synthetic sets from the simulator, and real
operating data kept private and pseudonymised before any demo use. Pushes to the development
branch can auto-deploy a public demo.

### 5.5 Derived outputs

Status dashboards, module pages, bilingual status decks, a teaser and a walkthrough video,
independent analyses — all generated from the data layer and the running product on the day they
are made, each with its sources recorded (placeholders under `communications/`). A figure on a slide traces to a line in
the dashboard, which traces to the suite or the requirements register.

---

## 6. The Skills library

### 6.1 Catalogue

| Family | Skill | Fires when | Gate it provides |
|---|---|---|---|
| **Author** | `create-requirements-doc` | No requirements exist | First draft from the source text, all preliminary |
| | `create-use-case-doc` | No use cases exist | Flows traced to `REQ` |
| | `create-architecture-doc` | No architecture exists | C4 + UML derived from requirements, every diagram rendered |
| | `create-roadmap` | No roadmap exists | Falsifiable "done"; Now/Next/Later |
| | `create-eval-set` | A requirement has no cases, or tests exist without rows | Spec table with value sources; coverage obligations; upstream transmission |
| **Change** | `modify-requirements-doc` · `modify-use-case-doc` · `modify-eval-set` | An existing item must change | Appended revision with trigger; status reset to draft when meaning changes |
| | `modify-architecture-doc` | A build added a module, table, command, call, boundary | Properties checked against the code by the inventory; "changed since" with what was found still valid |
| | `update-roadmap` · `update-module-doc` | Status genuinely changed | In-place state, recorded reason |
| **Verify** | `run-tier2-review` | Any independent review is due | Dispatch to a fresh, pinned reviewer; the requester never judges |
| | `review-requirements-doc` · `review-use-case-doc` · `review-architecture-doc` | Knowledge artifact needs review | Regenerate-and-diff from sources, derivation written before opening the draft |
| | `review-code-change` · `review-eval-set` | Code or eval set needs review | Re-derive, re-run the suite on the real stack, reviewer-chosen mutations |
| | `review-deployment-config` | Deployment or runtime config changed | Expected configuration per environment, then run it |
| | `verify-running-app` | Before a demo or any UI change | Smoke matrix, screenshots looked at, scripted client story |
| **Record** | `create-eval-log-entry` · `create-bug-log-entry` · `create-dev-log-entry` | A check ran · a bug or decision · a lesson | Append-only, by ID and SHA |
| | `log-open-issue` | An assumption, a deferred defect, a question for outside | Register entry, "blocks", interim findable in code, routed to who can move it |
| **Build** | `build-ui-screen` · `generate-synthetic-data` | Touching screens or the simulator | Rules a review kept finding broken, enforced by structural tests |
| **Operate** | `stand-up-demo` | Before showing the product | Properties that must hold at handover |
| **Communicate** | `build-status-deck` · `build-demo-video` · `build-walkthrough-video` | A stakeholder edition is due | True on the day: every figure and screen traced |

### 6.2 Anatomy of a Skill

A Skill is a Markdown file with a name and a **description written as a trigger** ("Use when…").
Its body states **properties and their checks**, not actions (P9); where a check is judgment, the
rule says so. Each rule carries its reason — the lesson travels
with the rule. Skills reference the conventions instead of restating them.

### 6.3 Life cycle of a Skill

```mermaid
flowchart LR
  A["Execute the work once<br/>for a new class of task"] --> B["Write the Skill<br/>from what was learned"]
  B --> C["Run it at the point of use"]
  C --> D["Analyse three objects<br/>artifact, process, Skill"]
  D -->|rule skipped twice and checkable| E["Promote to control<br/>test, hook, script"]
  D -->|rule wrong or missing| B
  D -->|works| C
  E --> C
```

The first video Skill was written after one teaser; the walkthrough was judged a different class
of work and got its own Skill after its first run. Skills need evals of their own; for review
Skills the instrument is **defect seeding** (§14).

---

## 7. Information model

### 7.1 Traceability chain

```mermaid
erDiagram
  SOURCE_CLAUSE ||--o{ REQUIREMENT : "derives (REG-x.y)"
  REQUIREMENT ||--o{ USE_CASE : "satisfied by (UC-nnn)"
  REQUIREMENT ||--o{ EVAL_CASE : "proven by (EVAL-nnn a/b)"
  REQUIREMENT }o--o{ MODULE : "implemented in (MODULE-x)"
  EVAL_CASE ||--|| TEST : "executed as test_eval_id"
  TEST }o--|| MODULE : "exercises"
  EVAL_CASE ||--o{ EVAL_LOG : "run recorded in"
  EVAL_LOG }o--|| COMMIT : "pinned to"
  REVIEW_FINDING }o--|| EVAL_LOG : "reported in"
  REVIEW_FINDING ||--o| OPEN_ITEM : "routed upstream as"
  REVIEW_FINDING ||--o| COMMIT : "fixed in"
  OPEN_ITEM }o--|| REQUIREMENT : "registered under"
  OPEN_ITEM ||--o| DOSSIER : "analysed in"
  DECISION }o--o{ REQUIREMENT : "revises"
  MUTATION }o--|| TEST : "caught by, or survived"
  MUTATION }o--|| MUTATION_SET : "curated in"
  MUTATION ||--o| EVAL_CASE : "survivor becomes"
  TEST }o--o{ DATASET : "runs on fixture"
  ARCH_RULE ||--|| STRUCTURAL_TEST : "enforced by (ARQ-nn)"
  RESEARCH_REPORT ||--o{ RESEARCH_NOTE : "synthesises, cited"
  DECISION }o--o{ RESEARCH_REPORT : "informed by"
```

Rules: many-to-many is normal and every link is explicit; IDs are never reused or renumbered;
references are by ID, and to code by commit SHA; every eval row records the **source of its
expected value** — never the code's own output.

### 7.2 Status of an item

```mermaid
stateDiagram-v2
  [*] --> draft : authored (marked preliminary)
  draft --> reviewed : independent review, no material findings
  reviewed --> approved : owner signs off
  reviewed --> draft : meaning changed
  approved --> draft : meaning changed
  approved --> baselined : included in a named baseline
  baselined --> [*]
```

A `reviewed` or `approved` status with no reviewer named is invalid. Only `approved` content
enters a named baseline, which is a tag on the history, not a copy.

### 7.3 Two change-control patterns

- **Pattern A — item registers** (requirements, use cases, eval sets): edited in place at a stable
  path; each item carries its own revision history; a change makes no claim about other items.
- **Pattern B — whole-document statements** (the architecture): edited in place; each version
  carries a *"Changed since"* section stating what changed **and what was checked and found still
  valid** — the one thing a diff cannot supply.

### 7.4 Provenance of derived values

A value that appears in two artifacts is generated in at least one of them. Every derived view
opens with a provenance block: derived from, feeds, regeneration command — or "not generated"
said explicitly. Every record also opens with a `factory-record` header (§5.1); the skeletons of
the confidential records are in their placeholders.

### 7.5 Record catalogue

The full list — 41 records, each with the Skills that build, change, review and read it — is
generated into `governance/MANIFEST.md` from the record headers. In summary:

| Built by | Records |
|---|---|
| **A Skill** (21) | requirements, use cases, architecture, roadmap, module pages and index, dossiers and their index, eval sets and index, module test suites, reviewer mutation sets, eval logs, dev log, bug/change log, simulator, QA scripts, module code READMEs, deck sources, teaser, walkthrough |
| **No Skill, by nature** (12) | owner inputs (project handover, source corpus, transcripts, brand, real operating data); the two method documents, written with the owner; product assets written in ordinary development (README, environment bootstrap, demo story, deployment, structural rule tests) |
| **No Skill yet — candidates** (8) | review plan; consolidated review findings; the three files of a suite audit (facts, report, decisions); research outputs; the agent runtime description; independent analyses |

Each placeholder of the last two groups states the manual procedure in its *How to build it*
section, so the gap is a known, written procedure rather than tacit knowledge.

---

## 8. Dynamic views

### 8.1 Session start

```mermaid
sequenceDiagram
  participant O as Owner
  participant P as Producer session
  participant R as Repository
  O->>P: task in plain language
  P->>R: read conventions, requirements in full, roadmap
  R-->>P: rules, open items, what is in flight and blocked
  P->>R: read on demand only what the task touches
  P->>O: plan or question, if a decision is the owner's
```

Three documents, under ~700 lines together, read in full every time; everything else scoped. A
cold session therefore starts from the same state as a warm one.

### 8.2 Building a module

```mermaid
sequenceDiagram
  participant P as Producer
  participant S as Skills
  participant C as Code and tests
  participant Q as Review plan
  participant V as Reviewer
  participant R as Records
  P->>S: requirements at least draft (create or review)
  P->>S: create-eval-set (spec rows with value sources)
  P->>C: implement module and specified tests
  P->>C: verify-running-app for anything a user sees
  P->>Q: add rows for review-code-change and review-eval-set
  P->>V: run-tier2-review (pinned commit, brief only)
  V->>C: re-derive, re-run suite, mutate
  V-->>R: one eval-log entry
  P->>R: route findings (open items up, defects to fix)
  loop until a pass returns nothing material
    P->>C: apply fixes
    P->>V: scoped re-review of the delta
  end
  P->>R: update-roadmap, inventory check, dev log if a lesson
```

### 8.3 Independent review: dispatch and closure

```mermaid
sequenceDiagram
  participant P as Producer
  participant G as Git
  participant V as Reviewer agent
  participant L as Eval logs
  P->>G: worktree add --detach at commit X
  P->>V: brief: Skill, scope, focus as questions, pin check, output path
  V->>G: rev-parse must print X, a file only at X must exist
  V->>V: write own derivation before opening the draft
  V->>V: diff, run suite, choose and run mutations, revert probes
  V->>L: write the single log file
  V-->>P: pinned commit, findings by severity, recommendation, what could not run
  P->>L: copy log unchanged into the working tree
  P->>G: worktree remove
```

What the producer must **not** pass: its own explanation of the code, its expectations, or
conclusions phrased as facts. Surprising results are information about the **Skill**, not only
the artifact.

### 8.4 An owner decision propagates

```mermaid
flowchart LR
  D["Owner decision<br/>in plain language"] --> I["Identify every record it touches"]
  I --> RQ["modify-requirements-doc<br/>revision with trigger"]
  I --> EV["modify-eval-set<br/>cases and tests together"]
  I --> AR["modify-architecture-doc<br/>if a boundary or design changed"]
  I --> CODE["Code change"]
  RQ --> RVW["Review owed<br/>row in review plan"]
  EV --> RVW
  CODE --> RVW
  AR --> RVW
  I --> RM["update-roadmap<br/>always"]
  I --> DL["dev log<br/>only the reasoning"]
```

Example: the owner redefines what a per-equipment accumulated figure means; the
requirement, its eval cases, the report generator, a migration, the roadmap and the next status
deck change in one pass, each citing the decision.

### 8.5 Routing a finding

```mermaid
flowchart TD
  F["Finding from a review"] --> Q{"Will it be fixed here?"}
  Q -->|yes: a defect| FX["Fix through modify-* or development"]
  FX --> RR["Scoped re-review"]
  Q -->|no: open question, blocker,<br/>obligation of another module| UP["log-open-issue"]
  UP --> REG["Requirements register entry<br/>with what it blocks"]
  UP --> DOS["Dossier if it needs more than a line"]
  UP --> RM["Roadmap risk line,<br/>routed to who can move it"]
  REG -.never.-> ES["Eval-set document<br/>is not a valid final home"]
```

### 8.6 From evidence to communication

```mermaid
flowchart LR
  REPO["Repository at commit X"] --> DASH["Status dashboard<br/>refreshed first"]
  DEMO["Fresh demo<br/>rebuilt from scratch"] --> SHOTS["Screenshots and<br/>recorded interactions"]
  DASH --> DECK["Status deck<br/>one generator, all languages"]
  SHOTS --> DECK
  SHOTS --> VID["Teaser and walkthrough<br/>rendered frame by frame"]
  DECK --> SRC["SOURCES: slide to file, section, commit"]
  VID --> COV["Coverage table checked<br/>against chapters"]
```

---

## 9. Verification and validation architecture

### 9.1 The regime follows the oracle

| Artifact class | Oracle | Regime |
|---|---|---|
| Executable — product code, scripts, diagrams-as-code, generated decks and videos | Yes: suite, renderer, consistency check | Tier 0 · deterministic verification · mutation · independent review |
| Knowledge — requirements, readings of the source, architecture, eval specifications, reviews, plans | No | Tier 0 · independent review in the form that fits · provenance and honest marking |

**Tier 0** applies to everything: IDs, status fields, links, *does it run or render* — fixed
directly, agreed in session. A Tier 0 issue that recurs is promoted to a deterministic check.

### 9.2 Forms of independent review

- **Regenerate-and-diff** — where a source rich enough to re-derive from exists; the derivation is
  written before the draft is opened, or independence cannot be claimed.
- **Conformance audit** against an external rubric (e.g. requirement-quality characteristics).
- **Claim-level audit** — every factual claim checked against what it cites.
- **Provenance and honest marking** — what is a reading, preliminary, unverified, said in place.

### 9.3 Independence ladder

| Level | Form | Used for |
|---|---|---|
| 1 | Self-check by the producer | Tier 0, low-stakes work — never reported as review |
| 2 | Fresh context (a separate agent) | Default for every review in the plan |
| 3 | Fresh context and independently authored brief | Where the framing could carry the producer's bias |
| 4 | Differentiated input (different source subsets or models) | Where reviewers must *reach* different conclusions |
| 5 | External party (verifier, authority acceptance, real operating data) | Operational validation — the owner arranges it |

### 9.4 Mutation as the measure of a suite

The reviewer, not the author, chooses the mutations: values the source states, members of
mandated catalogues, each guard, each mandated side effect. Authors' own
mutations are almost always caught; **mutations chosen by a reviewer from the source** are where a
suite's real gaps show — the plainest evidence for P6.

Mutations are kept as a record, the **reviewer mutation set** per module
(`governance/evals/mutation-sets/`): each mutation, the case expected to catch it, the outcome.
The set accumulates across reviews, so the next review re-runs it before adding new ones, and
every survivor becomes a specified case.

### 9.5 Stopping rule

Review until a pass returns nothing material — not a fixed number of rounds. One round is the
minimum. A finding is closed only when its fix or its upstream transmission can be found in the
repository.

---

## 10. Control architecture

The factory distinguishes **guidance** (a rule someone must remember) from **control** (a check
that fails without anyone remembering).

| Control point | Kind | What it enforces |
|---|---|---|
| Structural rule tests (`product/apps/tests/`) | Test | Every screen behind the authorization gate, no data access in views, offline assets, architecture boundaries (`ARQ-nn`; no network client in the product) |
| Architecture inventory (`governance/skills/modify-architecture-doc/inventory.py`) | Script | Every module, table, command, call and architecture test named in the architecture document |
| Traceability audit (`governance/evals/audit-YYYY-MM/traceability.py`) | Script | Every test has a spec row, every row a test, which requirements nothing reaches |
| Factory traceability (`tools/check_traceability.py`) | Script | Every record header complete; every placeholder has its five sections; every Skill it names exists; no Skill unnamed by any record; every path the method cites exists; generates the manifest |
| Reviewer mutation sets (`governance/evals/mutation-sets/`) | Record | What the suite catches; survivors become cases |
| Consistency checks in each communication edition | Script | Timings, coverage table, reading time, third-party marks, duration |
| Session-end hook | Hook | No session ends with uncommitted or unpushed work |
| Status validity | Convention | `reviewed` without a named reviewer is `draft` |

Guidance until promoted, and therefore the usual next promotions: running the suite, Tier 0
and the traceability audit on every commit (CI); recording every run; checking
that each review finding has a disposition.

---

## 11. Orchestration and roles

| Role | Does | Never does |
|---|---|---|
| Owner | Sets question, audience and boundaries; obtains sources; rules where sources conflict; accepts or rejects findings; approves; arranges external validation; calibrates reviewers | Sample-inspect as a substitute for the verification stack |
| Producer agent | Authors, builds, dispatches, routes, records; asks when a decision is the owner's | Reviews its own work; edits a reviewer's findings; patches a derived figure instead of its source |
| Reviewer agent | Re-derives, runs, mutates, logs one file | Edits, commits, pushes; asks the producer for its reasoning |
| Research agents | Search, read, cite, return notes | Decide; write to the record except their notes |

Direction is **human, in plain language**; execution is agentic; adjudication is human. One
human can direct many concurrent reviewer agents.

---

## 12. Runtime and deployment of the factory

Described in two records: `governance/harness-runtime.md` (the agents' side) and
`product/ENVIRONMENT.md` (the product's side).

- **Where it runs:** cloud agent sessions in isolated, ephemeral containers. The container is
  reclaimed after inactivity, so **the repository is the only durable state**: anything not
  committed and pushed is lost. The session-end hook exists for this reason.
- **Rebuilding the workbench:** an idempotent setup script recreates the product's environment
  (virtual environment, database, role, demo) from nothing; the operating manual records failures
  that are loud and misleading at session start.
- **Data:** synthetic data is generated and shareable; real operating data is used only with the
  owner's consent, kept private, never edited, and pseudonymised before any demo use — a test fails
  if a real identifier reaches the demo fixture (`data/`).
- **Secrets:** never in chat, never in the repository; entered through the runtime's credential
  form and injected by the network proxy; demo credentials generated per demo and kept out of git.
- **Network:** an allow-list per environment; research agents work within it and report what they
  could not reach.
- **Product environments:** local development, a public demo that auto-deploys from the
  development branch (rebuilding its synthetic history only when its data version changes), and
  production.

---

## 13. Mapping to ISO/IEC/IEEE 15288 processes

| 15288 process | Factory element |
|---|---|
| Stakeholder needs and requirements definition | `create-requirements-doc`, transcripts, open-question dossiers for the client |
| System requirements definition | Requirements register with `REG → REQ` trace, review against source |
| Architecture definition | `create/modify/review-architecture-doc`, C4 + UML, inventory |
| Design definition | Component and sequence views; `build-ui-screen` rules |
| Implementation | Producer session, product workspace |
| Integration | Running-app verification, scripted client story |
| Verification | Eval sets and module test suites, structural rule tests, reviewer mutation sets, independent review |
| Validation | Regenerate-and-diff against the source obligation; operational validation by the owner |
| Configuration management | Git, commit SHA references, pinned reviews, named baselines |
| Information management | Data layer, record headers and manifest, provenance blocks, derived views, research outputs with cited notes |
| Project assessment and control | Roadmap, status dashboard, review plan |
| Decision management | Owner rulings, dev log, revision rows with triggers |
| Risk management | Requirements register "blocks", roadmap risks routed to who can move them |
| Quality assurance | Checking regime, promotion rule, audits of the eval suite |
| Knowledge management | Skills whose rules carry their reasons, lessons in the dev log |

---

## 14. Maturity criteria

| Criterion | How it is shown |
|---|---|
| **Verification keeps pace with production** | The review backlog is at zero and held there |
| **A Skill is reproduced by a fresh session** | Two sessions run it; their results are compared |
| **The outer loop closes** | An external authority accepts a real output; a real site runs a real period |
| **The quality system is itself evaluated** | Skills have evals; reviewers are calibrated against an expert (defect seeding) |
| **Throughput is measured** | Decision-to-deployment time, findings per change, escaped defects |
| **Every recurring record is built by a Skill** | No record relies only on a written manual procedure (§7.5) |

---

## 15. Deploying it on a systems engineering team

*The practical starting point — bootstrap questions, records by trigger, the harness, extensions
beyond software, and the agent protocol — is [`HOW-TO-CAPITALIZE.md`](./HOW-TO-CAPITALIZE.md).*

**Role mapping.** Owner → chief engineer or product owner for one system of interest. Producer
sessions → engineers, each directing their own agent session on a module. Reviewer agents →
dispatched by anyone, never by the author. The review plan becomes the team's shared queue.

**Bootstrap** (the method handover, §1 questions first): name the source obligation and where it
lives; decide what is reviewed against what; set the non-negotiable constraints; then scaffold the
data layer, copy the conventions and Skills, and run `create-requirements-doc` on the first
source.

**Quick gains, in order of effort:**
1. Regenerate-and-diff reviews of existing requirements against their source — finds missing
   obligations a read-through does not.
2. Reviewer-chosen mutation on an existing test suite — measures what the suite actually protects.
3. Status decks and dashboards generated from the record — removes hand-copied figures that drift.
4. The open-items register with "blocks" and routing — work continues past unknowns without losing
   them.

**Preconditions and risks:** confidentiality of sources and code in the agent runtime; review
capacity sized to production (the usual limit); an owner with authority to rule
between sources; and the discipline to commit everything, since the record is the memory.

---

## Appendix A — Folder index

| Path | Content |
|---|---|
| `HOW-TO-CAPITALIZE.md` · `CLAUDE.md` | The starting point for building your own enabling system; agent instructions for this folder |
| `ARCHITECTURE.md` | This document |
| `governance/operating-manual.md` | Method: the thin operating manual — protocol, build sequence |
| `governance/conventions.md` | Method: IDs, status, change control, diagramming, Skill writing, checking regime |
| `governance/skills/<name>/SKILL.md` | Method: the Skills |
| `governance/skills/modify-architecture-doc/inventory.py` | Architecture inventory (Django-style layout) |
| `governance/MANIFEST.md` | Records × Skills, generated from the record headers |
| `governance/<record>` | Data layer: every record type, as a placeholder with header, structure and skeleton |
| `governance/evals/audit-YYYY-MM/traceability.py` | Traceability audit: tests ↔ spec rows ↔ requirements |
| `product/…`, `data/…`, `research/…`, `communications/…` | Placeholders for the product-side assets (tests, structural rules, simulator, QA, environment, deployment), test and operating data, research outputs, and communication editions |
| `tools/check_traceability.py` | Factory traceability check and manifest generator |
