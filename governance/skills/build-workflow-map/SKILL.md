---
name: build-workflow-map
description: Draw a map of an AI-assisted workflow that has already run — research runs, reviews, builds — as one page of process and function diagrams: who put what in, what the agents did, what was committed, and where errors entered and were caught. Built from the record (git history, file counts, briefs, correction notes), never from memory. Use to explain to the owner or to colleagues how an AI-assisted workflow actually went, after a burst of work worth looking back on.
---

A workflow run with agents leaves its trace across commits, notes, briefs and corrections, and the
conversation that drove it is not part of the record. The map puts that trace on one page so a reader
sees the work as a system: the owner's inputs as controls, the runs as functions, the record as
their outputs, and the feedback that corrected them. It is built from this
Skill's `template.html` into the record `communications/workflow-maps/YYYY-MM-DD-map/`. Rules state a property and its check (`conventions.md` §5.2).

## 1. Gather from the record

**P1 — Every fact on the map comes from the record, and every figure from a command.** The runs, in
order, from the commit history of the period; word counts, file counts and dates from commands,
never estimated:

```
git log --since=<start> --format='%ad %s' --date=format:'%m-%d %H:%M' -- <folders of the work>
wc -w <reports>/*.md
for d in <notes>/*/; do echo "$d $(ls "$d" | wc -l)"; done
```

What the owner said comes from what the record holds of it — briefs that quote the owner,
correction notes, working notes — or is quoted from the conversation with its date. *Check:* each
figure on the page can be reproduced by one of these commands; a figure with no command is removed.

**P2 — Runs are grouped into kinds, and each kind is one function.** Typical kinds: research a
question, review a communication, build a module. A kind is a function with **inputs** (what is
transformed), **controls** (what constrains it: the owner's framing, the Skill, the rules on
evidence and privacy), **mechanisms** (what does the work: which agents, which tools, and their
limits — e.g. blocked page fetches) and **outputs** (what is committed). This is the IDEF0 view a
systems engineer reads at once. *Check:* every run on the board belongs to a drawn kind.

## 2. The page

Four sections, in this order, filled into `template.html` (its three data arrays and its headline
are all that change):

1. **The board** — three lanes: the owner's inputs (accent colour, at the run where they entered,
   including additions made mid-run), the runs (in commit order, with date, kind and how many
   agents), and the record each produced (with counts). A run with no new owner input says so
   ("Brief only"). Feedback that the owner gave after reading a run's output is marked on that
   run's record ("Read by you → …").
2. **The functions** — one IDEF0 box per kind (P2).
3. **Run by run** — a table of inputs, actions and outputs per run, the owner's corrections and
   any notes kept as their own rows.
4. **Where errors entered, and what caught them** — every error found during the period: what it
   was, where it entered (a brief, a snippet, a slide), what caught it, the fix, and whether the fix
   is done or awaiting the owner.

**P3 — The errors section includes the producer's own errors.** The value of the map is that it
shows how the workflow corrects itself; leaving out the producer's mistakes hides exactly that.
*Check:* every correction note written in the period appears as a row.

**P4 — Plain words, no machinery.** No agent ids, session links or internal tool names; the owner is
"you" when the map is for the owner. Headline states the finding (what the period produced and how
it was corrected), not a label. *Check:* read the headline and the four section titles alone — they
tell the story.

**P5 — It reads on a phone.** At ≤ 720 px the board stacks each run as owner → run → record; tables
stack into labelled cells below 600 px. *Check:* open it at 400 px — no sideways scroll, no clipped
label.

## 3. Publish

**P6 — The map is kept twice: published, and committed.** Publish the page as a private artifact for
reading and sharing; commit a standalone copy (the template wrapped with doctype, charset and
viewport) beside the work it maps, so it opens from disk and stays with the record. *Check:* the
committed copy opens in a browser with no script errors and shows every section.

The map describes a finished period; it is not edited afterwards. A later period gets a new map.
