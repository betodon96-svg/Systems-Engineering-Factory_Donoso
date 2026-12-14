# SE Factory

A foundational enabling system for end-to-end systems engineering with AI agents: the system that
develops, verifies, documents and communicates a product. Two main subsystems — the **data layer**
(the record, with its orchestration) and the **agentic harness** (producer, reviewer and research
agents with their tools) — and a **method** that cuts through both. Generic and ready to onboard
into a new project.

## What is here

| Path | What |
|---|---|
| [`HOW-TO-CAPITALIZE.md`](./HOW-TO-CAPITALIZE.md) | **Start here.** How a practitioner or a team builds their own enabling system from this folder — bootstrap questions, which records to make real when, the sequence and why each stage exists, the harness, going beyond software, and the protocol for agents |
| [`CLAUDE.md`](./CLAUDE.md) | Instructions for an agent working in this folder; points to the guide |
| [`ARCHITECTURE.md`](./ARCHITECTURE.md) | The architecture: subsystems and method, building blocks, Skills, information model, dynamic views, V&V, controls, roles, runtime, 15288 mapping, maturity criteria, adoption |
| [`governance/operating-manual.md`](./governance/operating-manual.md) · [`conventions.md`](./governance/conventions.md) | The method's two documents |
| [`governance/skills/`](./governance/skills/) | The Skills: one procedure per record class and life-cycle phase |
| `governance/conventions.md` §2.1 | How a requirement is written: the INCOSE *Guide to Writing Requirements* statement form, attributes, characteristics C1–C15 and writing rules — used by the three requirements Skills |
| `governance/…` (every other file) | The data layer: **every record type the method creates or reads, as a template** |
| [`governance/MANIFEST.md`](./governance/MANIFEST.md) | Records × Skills: who creates, changes, reviews and reads each record — generated |
| `product/…` | Templates for the product-side assets the harness reads and runs: module test suites, structural rule tests, the synthetic-data simulator, QA scripts, environment bootstrap, demo script, deployment |
| `data/…`, `research/…` | Test and operating data (synthetic; real, private); deep-research reports and notes |
| `communications/…` | What the factory produces from the record: decks with sources, demo and walkthrough videos, independent analyses, workflow maps; brand assets |
| [`tools/check_traceability.py`](./tools/check_traceability.py) | Checks that every record names existing Skills, every Skill is named by a record, every cited path exists; regenerates the manifest |

## Templates

Every record sits at its real path and opens with a `factory-record` header: what the file is, its
subsystem and change pattern, what builds it (a Skill, or "no Skill" and how), which Skills create,
change, review and read it, which IDs it owns and references, and its size once made real. Until a
project makes it real, the record is a **template** with five fixed sections: **Purpose · What it
accomplishes · How to build it · What it looks like** (a generic example) **· How it is checked**.
So:

- the tree is ready to **onboard** — copy it to a new project, make each record real by running the
  Skill named in its `created-by`, and the links already hold;
- `python tools/check_traceability.py` must print `traceability complete` before and after; it fails
  on a misnamed Skill, a dangling path, an orphan Skill and a template missing a section.

Records with no Skill yet say so in `built-with` and explain the manual procedure — the review plan,
consolidated review findings, suite audits, research outputs, the agent runtime, structural rule
tests, independent analyses. They are the next candidates for a Skill.

## Licence

Documentation under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); scripts and page
templates under the MIT License. See [`LICENSE`](./LICENSE).
