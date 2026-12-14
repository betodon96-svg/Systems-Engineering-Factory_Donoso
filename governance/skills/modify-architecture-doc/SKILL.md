---
name: modify-architecture-doc
description: Bring the existing architecture document in line with a change — a new module, table, command, cross-module call, external input or output, scope boundary, or design decision — following Pattern B (whole-document coherence). Use at the end of every build that adds any of those, not only when someone asks for an architecture change; never for drafting the first version.
---

You are changing an **existing** architecture document (`governance/architecture/`
`architecture.md`). If none exists yet, use `create-architecture-doc` instead.

Every rule below states a **property the document must have and how to check it**
(`conventions.md` §5.2). Where a check is judgment, the rule says so.

## Why the rules are checked against the code

A rule that tells the author to "identify every affected diagram" depends on the author
recognising, at that moment, that the document is affected. When they do not, builds are recorded
as **revision rows only** ("still owes a redraw") while the header, the context relations, the data
model and the "not built" notes keep describing an older system. The properties below
are checked against the code instead, and a revision row that defers work is now itself a
defect (P8).

## When the document is due

**P0 — The document is current with the code.** Invoked from `operating-manual.md`'s build sequence
(step 7), which runs the inventory after every build; a rule kept only here would fire only
for someone already running this Skill. Due whenever a build adds or removes a
module (`product/apps/<x>/`), a model, a management command, a cross-module import, an
external input or output (a file read in, a file produced, a network peer), or a decision
about where the product's responsibility ends.
*Check:* `git log --oneline <SHA of the document's last revision>..HEAD -- product/apps`
— any commit touching `models.py`, `management/commands/`, a new app directory, or a
`from apps.<other>` import makes it due. Run the inventory (below) to see what.

## Before you start

1. Read `governance/conventions.md` §5.1 (Pattern B), §5.2, §7 (diagramming standard and
   Mermaid pitfalls).
2. Name what drives the change: `REQ-nnn`, `UC-nnn`, an owner decision, a design flaw found
   in the build, or drift found by the inventory.
3. **Run the inventory** — it reads the code, not your memory of what you built:

   ```
   python3 governance/skills/modify-architecture-doc/inventory.py
   ```

   It lists every module, table, command, cross-module import (module code and commands
   separately) and `ARQ-nn` test, and marks `!!` each one the document never names. A `!!`
   is a candidate gap, not proof; each is either added or explained in §10.

## Properties the changed document must have

**P1 — Every module is placed.** Each `product/apps/<x>/` appears in the §5 component
diagram (or is named in the prose below it as deliberately not drawn) and in the §5.1 layer
table with its directory, so `MODULE-x` and the code directory can be matched.
*Check:* inventory shows no `!!` on a `module` line.

**P2 — Every table is owned and drawn.** Each model appears in §6's module→tables table,
and in an ER diagram — or the omission is named in the text below the diagram ("not drawn:
…"). When the ER diagram grows past legibility, split it by module cluster rather than drop
tables into prose.
*Check:* inventory shows no `!!` on a `table` line; then compare the ER entity list with the
table by eye (judgment — the inventory checks naming, not drawing).

**P3 — Every cross-module call is drawn or named.** Each edge in the inventory's `calls`
lines is a `Rel` in §5.2 or appears in the "not drawn" note under it; `cmds call` edges are
entry points (§4 commands, §7 sequences), not module dependencies.
*Check:* judgment, against the inventory's list — read each edge, find it in the document.

**P4 — Every command is an entry point the document shows.** Each management command is
named in §4 (the commands container) or as tooling, and any command that runs unattended
has a §7 sequence.
*Check:* inventory shows no `!!` on a `command` line.

**P5 — Every boundary is stated, both directions.** §3 shows every external input (sensors,
documents loaded from files, laboratory data) and output (each report file), and where the product's
responsibility ends — e.g. *the product produces the file ready for submission to the regulator; logging
in to the regulator's portal and applying the electronic signature are a person's, outside the software.* Each such
limit is also a §8 decision, and cites the test that enforces it where one exists (ARQ-04:
no network client in the product).
*Check:* every `ARQ-nn` in the architecture test file is cited in the
document (inventory `test` lines); every file the product writes for someone else is named
in §3 (judgment).

**P6 — No stale claim survives.** Phrases that assert absence or a past state — "not
built", "not yet", "designed, not built", "owe", "pending", "rev N" in a diagram title,
"monthly only" — are each still true.
*Check:*
`grep -nE "not built|not yet|designed|owe|pending|rev [0-9]+" governance/architecture/architecture.md`
and verify every hit against the code. This catches a "not built" note left about a module
already built.

**P7 — Header, titles and history agree.** The preface paragraph names the current
revision and what it is; each diagram you redrew carries the new revision in its title; the
revision-history table is newest first and its top row is this change.
*Check:* read the first 20 lines and every `title` line (`grep -n title`).

**P8 — A revision row records a change made, never one deferred.** A row that says a
section "owes a redraw" or "will be updated" means the document disagrees with itself. If
the full update genuinely cannot be made now, the preface must say which sections are stale
and the roadmap must carry the debt — but the default is to make it.
*Check:* `grep -niE "owe|to be (re)?drawn|will be updated" ` on the history table; any hit
is a defect.

**P9 — Every diagram you touched parses.** Render it; do not eyeball it. In this
environment:

```
cat > /tmp/p.json <<'X'
{"executablePath":"/opt/pw-browsers/chromium","args":["--no-sandbox","--headless"]}
X
npx -y -p @mermaid-js/mermaid-cli@11.4.2 mmdc -p /tmp/p.json -i diagram.mmd -o diagram.svg
```

Extract each ```` ```mermaid ```` block to its own `.mmd` file first (scratchpad, not the
repository). Then check the §7 pitfalls (no `;` in sequence messages, no inner quotes in C4
labels; commas inside C4 descriptions are safe only inside the quoted argument).
*Check:* every touched block renders to an SVG with no error.

**P10 — Pattern B's "Changed since" section is written** (`conventions.md` §5.1):
- **What changed** and why, with IDs and commit SHAs.
- **What you checked and found still valid** — name sections, not "the rest". Written by
  the author, so label it a claim to be verified.
- **What you could not verify**, named.
*Check:* §10 opens with this revision's subsection containing all three headings.

**P11 — Point, never restate.** Open items belong to `requirements.md` §13, module status
to `roadmap.md`'s dashboard, client questions to `open-questions/`. The document links to
them by ID. *Check:* judgment — any list in this document that also exists elsewhere is a
restatement.

**P12 — Status is `draft`** after anything beyond a wording fix, with preliminary marking,
until an independent review clears it. *Check:* the status block.

## After the change

1. Run the inventory again: the `!!` count is zero, or each remaining one is explained in
   §10.
2. Commit, then dispatch the independent review with `run-tier2-review`
   (`review-architecture-doc`), pinned to the commit. Never review your own revision.
3. Log the result with `create-eval-log-entry`; apply what it finds; note the revision in
   the dev log only if there is a lesson or a decision not recorded here.
4. If the run showed this Skill missing something, revise the Skill (`conventions.md` §9.10).
