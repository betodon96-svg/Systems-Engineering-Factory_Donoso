---
name: build-status-deck
description: Produce a new edition of the stakeholder status deck — where development stands, the architecture, module completion, what changed since the last edition, what is missing, and the decisions needed — in each language the stakeholders read, with real screenshots of the running demo, every figure traced to the repository. Use whenever the deck is to be shared with stakeholders, prospects or the team.
---

The deck is shared regularly with people outside the project. Its value is that it is **true on
the day it is shown**: every number comes from the repository on that day, every screen from the
application as it runs. A stale or invented figure in front of a stakeholder costs more than a
missing slide. The first edition recorded its method slide by slide; this Skill makes it
repeatable.

## 1. Refresh the sources first

The deck never computes a figure the repository does not already state.

1. **The roadmap's status dashboard** is the source of every headline number (modules,
   requirements by status and by module, tests, reviews, open questions). If its *as of* date is
   older than the last commit that changed product code or the requirements, refresh it first
   with **`update-roadmap`** — never patch the numbers in the deck instead.
2. **Tests:** run the suite on the commit you are presenting; quote that count and record the
   commit. If coverage or an end-to-end run is quoted, cite the eval log that holds it.
3. **Module pages**, the requirements' open items, the **open-questions index**, the **review
   plan** (review status), the **architecture** (layers, data flow, deployment note), and the
   **dev log since the previous edition** (what changed).

## 2. The edition folder

`communications/presentations/<YYYY-MM-DD>-status/`, with:

- `<Product>-status-<YYYY-MM-DD>{,-<lang>}.{pptx,pdf}` — one file per language.
- `SOURCES.md` — the slide-by-slide source table: slide, content, the file and section it came
  from, the commit.
- `source/` — the generator copied from the previous edition and changed, the screenshot script,
  the screenshots used.

Previous editions are never edited: they record what was shown on their date.

## 3. Content

Keep the skeleton so stakeholders can compare editions; add, never silently drop.

| # | Slide | Source |
|---|---|---|
| 1 | Title — edition date, logo | — |
| 2 | **Since the last edition** — five to seven changes, plain language | dev log between the two editions' commits |
| 3 | What the platform does | requirements (unchanged unless scope changed) |
| 4 | Where we stand — modules, requirements, tests, demo | dashboard *At a glance* |
| 5–6 | Architecture; how one input becomes a report | architecture doc |
| 7 | Module by module — status dot per module | module pages; the key distinguishes *independently reviewed* from *built, review owed* |
| 8 | Requirements — by status and by module | dashboard tables, exactly |
| 9–14 | The application — six screens | screenshots (step 4) |
| 15 | What we need to finish | dashboard *What we are missing* |
| 16 | **Decisions we need** — owner decisions open, each with its options | open-questions index |
| 17 | Path to the next milestone | dashboard |
| 18 | What we need next — external asks | requirements' open items |

Rules: synthetic data is labelled as such; *built* is never presented as *reviewed*; a
requirement ID or module name may appear in speaker notes, not in slide text; every slide has
speaker notes.

## 4. Screenshots — always fresh

1. A fresh demo (reset), served in the public demo's configuration.
2. The capture script runs the scripted client story at 2× resolution, plus a phone shot. If the
   story or a screen changed, change the script, not the screenshot.
3. Look at every shot before using it: the right role, no error page, no stale banner.

## 5. Build and check

- Generator: a deck library script, **one script for all languages** — every text written as
  `T(lang1, lang2)` so the editions cannot drift (earlier editions kept two copies and drifted).
  Theme and branding from the company's brand folder.
- Checks: the deck validator on every file; PDF conversion; a visual pass over **every** slide
  of every language for overflow, overlap, wrapping titles and untranslated text. Fix in the
  generator, rebuild, re-check.
- **Numbers check before sharing:** every figure on slides 2, 4, 7, 8, 15 compared with
  `SOURCES.md`'s cited source. For an edition going outside the company, have it done
  independently through **`run-tier2-review`** (brief: the deck, `SOURCES.md`, the commit).

## 6. Publish

Commit the edition folder (not `node_modules/`), index it, send the files to the owner. A
dev-log entry only if building it taught something no other record holds. Sharing a public demo
link or a password is the owner's call — never put either on a slide.
