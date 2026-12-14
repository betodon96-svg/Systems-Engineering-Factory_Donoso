---
name: log-open-issue
description: Record something unresolved — a question for the owner, a domain expert, the client or the regulator; a known limitation; a carried defect — so work continues past it and it surfaces at the next review instead of being remembered. Use whenever you make an assumption to keep building, find a defect you are not fixing now, or are told "write it down, we'll come back to it".
---

Read `governance/open-questions/README.md` first: it defines the register/dossier split this
Skill applies.

## Where each kind of item goes

| Item | Goes in | Not in |
|---|---|---|
| Anything unresolved | `requirements.md` §13 — **the register**. Not open unless it is there. | — |
| Analysis that does not fit a line, or a question for an expert | `governance/open-questions/<REQ-nnn>-<slug>.md` — **a dossier**, linked from §13 and listed in that folder's README | restating the requirement |
| Who can move it | `roadmap.md` §"Risks / open items", one line under *owner* / *client or the regulator* / *carried defects*, pointing at §13 | the detail itself |
| A decision already made | the dev log and, if it changes a requirement, that document's revision history | §13 |

## Properties

1. **It is in the register.**
   *Check:* `grep -n "<REQ-nnn or key phrase>" governance/requirements/requirements.md`
   finds it inside §13. A list of open issues anywhere else that §13 does not contain is the
   defect that made `architecture.md` §9 go stale once already.

2. **It says what it blocks — including "nothing".** "Blocks nothing; interim: X" is the most
   useful thing an entry can say, because it is what lets work continue.
   *Check:* every new §13 entry contains *Blocks* or *blocks* followed by a module or
   "nothing".

3. **The interim assumption is findable in the code.** If you built on an assumption, the code
   implementing it names the `REQ-nnn` in a comment.
   *Check:* `grep -rn "REQ-nnn" product/apps` finds the place. If it finds nothing, the next
   person to change that code cannot know it rests on an open question.

4. **A question for someone outside the project can be answered by them cold.** Write the
   dossier's question for a domain engineer or a filing specialist, not for a developer: the
   situation, the candidate answers, what each would change, and the cheapest artifact that
   would settle it (e.g. *"one accepted submission from a prospect already filing"*).
   *Check:* — judgment. Read the question section alone, without the rest of the dossier; if
   it uses a term only this codebase defines, rewrite it.

5. **It is routed to whoever can move it.**
   *Check:* the roadmap's Risks section has a line for it under the right heading, and the
   line points at §13 rather than restating it.

6. **It is recorded as a requirements revision.** Adding an open item is a change to the
   requirements baseline.
   *Check:* a new row in `requirements.md` §1 naming the item.

## Closing one

Per the open-questions README: record the resolution and reasoning at the bottom of the
dossier, mark it `status: resolved` with the date, strike through the §13 entry with a
one-line resolution, and move the roadmap line. Never delete — the reasoning behind a settled
question is what an auditor asks for.
