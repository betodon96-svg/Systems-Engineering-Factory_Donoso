# How to capitalize the SE Factory

*A starting point for a practitioner or a team building their own enabling system for their
product workflows. Written for two readers: engineers deciding what to take, and the agents they
will direct. §9 is the agent's protocol.*

---

## 1. What you are taking

The SE Factory is an **enabling system**: the system that develops, verifies, documents and
communicates a product — the *system of interest*. It is engineered like a product, and it has
three parts:

| Part | What it is | Where it is here |
|---|---|---|
| **Data layer** | Every artifact as versioned text with an ID, a status and a history. It is the project's memory: an agent arriving cold rebuilds the state of the work from it alone | `governance/` (records), `product/`, `data/`, `research/`, `communications/` |
| **Agentic harness** | The producer session, independent reviewers dispatched in fresh contexts, research agents — their tools and runtime | `governance/harness-runtime.md`, `governance/skills/run-tier2-review/SKILL.md` |
| **Method** | The schema (`governance/conventions.md`), the procedures (`governance/skills/`, 31 Skills) and the sequence (`governance/operating-manual.md`). It cuts through both subsystems | `governance/` |

Every record opens with a `factory-record` header saying what it is, which Skill builds it, and
which Skills change, review and read it. Records that held product data are **placeholders** with
five fixed sections — Purpose, What it accomplishes, How to build it, What it looks like, How it is
checked — so the tree is a template: each placeholder tells you how to make the real record.
`ARCHITECTURE.md` is the full description; `governance/MANIFEST.md` is the records × Skills map.

**What it is built for.** One product with a written source obligation — a regulation, a
standard, a contract, or a client specification — delivered as software, by a small team or one
practitioner directing agents.

**What it does not bring.** Your domain knowledge, your source obligation, your agent runtime, and
record types for systems that are not software (§8).

---

## 2. Before copying anything: answer the bootstrap questions

Ask these in plain language, of the person who owns the product, and write the answers down. A
wrong assumption here is copied into every record that follows.

| Question | Why it matters | The answer goes to |
|---|---|---|
| **What is the source obligation?** A regulation, a standard, a contract, a client specification — one or several? Where does it live; is it fixed or versioned? | Every requirement traces to it; a requirement that traces to nothing is not necessary | `governance/regulation/` and its README |
| **What is the system of interest, and where is its boundary?** What is in scope, what is out? | Scope cuts become explicit decisions, not silent omissions | `governance/project-handover.md` |
| **What are the non-negotiable constraints?** Deterministic or AI at runtime, where it runs, data handling, language, stack | Every requirement and every design is checked against them | `governance/operating-manual.md` |
| **What does "correct" mean, per deliverable, and against what?** Code against requirements, requirements against the source | Each answer becomes a review Skill and its oracle | `governance/conventions.md` §9 |
| **Who owns, who produces, who reviews?** Is there real organizational independence already? | The owner rules between sources; reviewers are never the author. Where a real second reviewer exists, use them | `governance/project-handover.md` |
| **How critical is the domain?** | Rigor follows risk. Applying all of this to a low-stakes product is a failure mode too | `governance/project-handover.md` |
| **What must stay confidential, and from whom?** | Re-checked before every external output, not once | `governance/project-handover.md` |
| **What already exists?** Legacy requirements, code, notes | Absorb it, don't duplicate it | the first dev-log entry |

Also choose, now, **how requirements are written**: the statement patterns and attributes in
`governance/conventions.md` §2.1 (the INCOSE *Guide to Writing Requirements* form). Every later
requirement depends on that choice.

---

## 3. Copy the whole tree, then make records real in order

Copy the folder to the new project's repository. Keep every placeholder: a placeholder is a
promise with instructions, and the traceability check passes with placeholders in place. Then make
each record real **when its trigger arrives**, by running the Skill its header names in
`created-by`:

| When | Records | Built with |
|---|---|---|
| **Day one — bootstrap** | `governance/project-handover.md` · `governance/regulation/` · `governance/conventions.md` (IDs, §2.1 patterns) · `governance/operating-manual.md` · `governance/logs/dev-log.md` (the bootstrap answers) · `governance/harness-runtime.md` | the owner with the producer; §2 above |
| **Define** | `governance/requirements/requirements.md` with its open items · `governance/use-cases/use-cases.md` · `governance/architecture/architecture.md` · `governance/evals/eval-sets/` · `governance/roadmap/roadmap.md` · `governance/open-questions/` | `create-requirements-doc`, `create-use-case-doc`, `create-architecture-doc`, `create-eval-set`, `create-roadmap`, `log-open-issue` |
| **Every build** | `governance/evals/eval-logs/` · `governance/modules/` · `governance/logs/bug-change-log.md` · `governance/evals/mutation-sets/` · `governance/evals/review-plan.md` · `product/` · `data/` | `create-eval-log-entry`, `update-module-doc`, `create-bug-log-entry`, `review-eval-set`, `review-code-change`, `generate-synthetic-data` |
| **When needed** | `governance/transcripts/` (meetings) · `research/` · `governance/evals/audit-YYYY-MM/` (periodic audits) · `communications/` (decks, videos, analyses) · `product/deploy/` | the owner; `build-status-deck`, `build-demo-video`, `build-walkthrough-video`, `review-deployment-config` |

Then adapt:

- **The source folder.** `governance/regulation/` holds whatever the source obligation is; its
  README says what it holds and how clauses are cited (`REG-x.y` for a regulation, `SPEC-n` for a
  client specification). The source is never edited — a change arrives as a new version beside it.
- **The operating manual.** Replace its first section with your product, its constraints and its
  document index. Keep the build sequence and the session-start protocol: they are what makes the
  Skills run in order instead of being remembered.


Run `python tools/check_traceability.py` after copying and after every record you make real. It
must print `traceability complete`.

---

## 4. Run the sequence

Twelve stages from request to delivery, each a Skill or a record a Skill builds. The order is the
operating manual's; the reason for each is what to keep when you adapt it.

| # | Stage | Skill | Why it exists |
|---|---|---|---|
| 1 | Source | — (owner) | One fixed source: every requirement cites a clause |
| 2 | Bootstrap | — (owner with producer) | Any agent starts cold and rebuilds the project from the repository |
| 3 | Requirements | `create-requirements-doc` | Verifiable statements in the INCOSE form; unknowns become registered questions, not guesses |
| 4 | Use cases | `create-use-case-doc` | Proves the requirements add up to what the user does |
| 5 | Architecture | `create-architecture-doc` | Boundaries and rules that protect the product's purpose, decided while they cost a line |
| 6 | Eval sets | `create-eval-set` | Defines correct from the source, before code can shape it — and reviews the requirements by another route |
| 7 | Build | — (development) | A module is done when its eval cases pass |
| 8 | Independent review | `run-tier2-review` → `review-*` | The producer never checks its own work |
| 9 | Fix and re-review | `modify-*`, `log-open-issue` | The loop closes when a pass finds nothing material |
| 10 | Running-app check | `verify-running-app` | Tests miss what is visible on screen |
| 11 | Demo and video | `stand-up-demo`, `build-walkthrough-video` | The client's own demonstration, on the real product |
| 12 | Delivery | — | The product, with the evidence that it meets each clause |

After every build, three records are kept current by their own triggers: the roadmap
(`update-roadmap`, always), the architecture (`modify-architecture-doc`, when its inventory marks a
change), and the dev log (`create-dev-log-entry`, only for a decision or a lesson no other record
holds).

---

## 5. Set up the harness

The method needs four capabilities from whatever agent runtime you use. Describe yours in
`governance/harness-runtime.md` before the first independent review.

1. **A project instruction file read at every session start** — the operating manual, or a short
   file that points to it.
2. **Dispatching a fresh agent** with no shared context, on an isolated copy of the repository
   pinned to an exact commit, which it verifies by content before starting. This is
   `run-tier2-review`; a fork of the producer's own conversation is not independent.
3. **A reviewer that writes one file**: its findings, and nothing else.
4. **Discipline enforced, not remembered**: a hook or check that refuses to end a session with
   uncommitted work, because the record is the memory. Secrets stay outside the repository.

---

## 6. Keep it under control

- **Guidance becomes control** when a rule has been skipped twice and can be checked mechanically:
  write the check, and make it fail without anyone remembering to run it.
- **Every record has a header; every Skill is named by a record.** Add a record type by writing its
  header and five sections, its Skill by stating each rule as a property and its check
  (`governance/conventions.md` §5.2). Regenerate the manifest with
  `python tools/check_traceability.py --manifest`.
- **Independence is graded by what an error would cost** (`governance/conventions.md` §9): not
  every artifact needs the same reviewer.
- **Review capacity is the bottleneck.** Size it to production from the start; it is the usual
  limit.

---

## 7. Taking it to a team

**Roles.** Owner → the chief engineer or product owner of one system of interest. Producers →
engineers, each directing an agent session on a module. Reviewers → dispatched by anyone, never by
the author. The review plan becomes the team's shared queue.

**Quick gains, before adopting the rest** — each useful on its own, each costs days:

1. Regenerate-and-diff review of an existing requirements document against its source — it finds
   missing obligations a read-through does not.
2. The INCOSE form (`governance/conventions.md` §2.1) applied to existing requirements, with the
   characteristic each finding breaks — a measurable quality baseline.
3. Reviewer-chosen mutation on an existing test suite — it measures what the suite protects.
4. Status decks generated from the record — no hand-copied figures that drift.
5. The open-items register, with what each item blocks and who decides — work continues past
   unknowns without losing them.

**Preconditions.** Confidentiality of sources and code inside the agent runtime; review capacity
sized to production; an owner with authority to rule between sources; and committing everything.

---

## 8. Beyond software

The chain `REG-x.y → REQ-nnn → EVAL-nnn → MODULE-x` holds for any system; the record types here
assume the configuration item is code. For a system with hardware, suppliers or physical
verification, extend the data layer rather than bending it:

| Add | Why | Ties into |
|---|---|---|
| **System breakdown** — elements, and which are bought, built or reused | `MODULE-x` becomes any configuration item, not only a code module | requirements' Module attribute; the architecture |
| **Interface control** — one record per interface, with its owner on each side | Most integration defects live between elements | architecture; eval sets for interface cases |
| **Hazard and risk log** — hazards, causes, mitigations as requirements | Safety requirements need their own source of necessity | requirements (Source = hazard ID) |
| **Verification matrix** — each requirement's method (inspection, analysis, demonstration, test), level and evidence | Not every requirement is proven by an executable test | eval sets and eval logs |
| **Configuration items beyond files** — drawings, part numbers, test rigs, software versions on a target | The baseline must name what was actually verified | conventions §5 baselines |

Each new record type gets a header, the five sections, and — once it recurs — a create, modify
and review Skill. The traceability check enforces the rest.

---

## 9. For agents: protocol for starting a new project from this folder

1. **Read first**: this file, `governance/conventions.md`, `governance/operating-manual.md`,
   `ARCHITECTURE.md` §5 and §8.
2. **Ask the bootstrap questions (§2) and wait for answers.** Do not infer the source obligation,
   the constraints, the confidentiality rules or the requirement patterns. Write the answers into
   `governance/project-handover.md` and the first dev-log entry.
3. **Copy the whole tree** to the new project; run `python tools/check_traceability.py`.
4. **Make records real only through the Skill in their header's `created-by`**, in the order of §3.
   Read each Skill from its file at the point of use — not from memory, and especially not if you
   wrote it.
5. **Examples in these files are illustrations.** Never take one as a fact of the new project.
6. **Never review your own work.** Dispatch reviews through `run-tier2-review` to a fresh agent
   pinned to a commit.
7. **What you cannot settle goes to the open-items register**, with what it blocks and who decides
   (`log-open-issue`) — not into a guess, and not into an eval set or a log.
8. **Before anything leaves the project**, re-check the confidentiality answers from step 2.
9. Run the traceability check after every record; commit after every step.
