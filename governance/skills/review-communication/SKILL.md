---
name: review-communication
description: Independently review a communication the factory produces for an outside audience — a deck, a one-pager, a paper, a video script — against the evidence it claims: the factory's own record and any external research. Writes the brief that run-tier2-review dispatches. Use before a communication is presented or published, and again whenever new evidence (a research report, a correction) bears on its claims.
---

A communication is a knowledge artifact with no oracle (`conventions.md` §9.1): nothing objects
automatically when a slide overclaims. It is checked by independent review in the forms of §9.3 —
here a **claim-level audit** against the evidence and the record, plus the reviewer's own
**derivation of what may be claimed** before it reads the communication. The review is dispatched
through **`run-tier2-review`**; this Skill specifies the **brief**, because the brief is where a
review's errors start. Rules state a property and its check (`conventions.md` §5.2).

## 1. The brief

**P1 — The brief describes the method and the product from the record, never from memory.** Every
statement the reviewer will judge against — how review works, how independence is chosen, what was
built, what the figures are — is quoted from the file that defines it, with its path and section
(`conventions.md` §9.1–§9.4, the operating manual, the Skill), not paraphrased by the requester.
*Check:* every description in the brief carries a path; a description with no path is removed.
*Why:* a brief written from memory can misdescribe how the method works, and every verdict built
on that description inherits the error.

**P2 — All current evidence is in the brief, with its corrections.** List every research report,
its notes folder and its correction notes, and the communication's current version (file and
commit). A review that started before a pending report finished is re-run when the report lands.
*Check:* the brief names each report in the research folder dated after the communication's last
review, or says why one is excluded. *Why:* a review run before the evidence
that changes its comparisons is judged against a superseded picture.

**P3 — The owner's positions are given verbatim, as positions to test.** Under a heading "Owner's
positions", quote what the owner has stated about the subject — claims, framings, the comparable
set they consider right — with the reasoning they gave. The reviewer neither adopts nor ignores
them: for each, it says what the evidence supports, bounds or contradicts, and proposes the
strongest wording the evidence defends. *Check:* the review has one entry per stated position.
*Why:* positions recorded only in a note on a review never reach the findings that argue
against them.

**P4 — Decisions already taken are listed, and are not re-litigated.** Under "Decided", list the
wording the owner kept deliberately after an earlier review, with the date. The reviewer may name a
residual risk in one line in a separate section; it does not put a decided item in its
recommendations. *Check:* no recommendation targets an item under "Decided".

**P5 — Judged by outcome as well as against established markers.** Where the communication claims
something no established marker measures (there is no playbook yet for much of this field), the
reviewer assesses the claim by what it produced in the record — the outcome, its evidence, and what
external evidence would confirm it — instead of only scoring it against the old markers.
*Check:* the review has a section on contributions beyond the established markers.

**P6 — The brief is a file, committed next to the review.** The framing is where correlation hides
even in a fresh context (`conventions.md` §9.4, level 3), so it must be auditable: the brief is
saved as `<review-name> — brief.md` beside the review, and the requester's own part in producing
the communication is declared in it (e.g. "the requester built slides 56–61"). *Check:* the brief
file exists and has the declaration.

## 2. What the reviewer does

**P7 — Derive first, then diff.** The reviewer reads the evidence and the record first and writes
down what a presenter could defensibly claim (and could not); only then does it read the
communication and diff. *Check:* the review's first section is that derivation.

**P8 — Every finding quotes the claim, gives a verdict and its evidence, and separates evidence
from judgement.** Verdicts: supported · partly supported · unsupported · contradicted · not
addressed by the evidence. Where a verdict rests on a search snippet or an unverified item, it says
so. *Check:* each finding has slide (or section), quote, verdict and evidence.

**P9 — One file out, and the reviewer states its own limit of independence** — at least: model
provider, what it shares with the producer, and what a person or a different-provider reviewer
should re-check. *Check:* the review has that section; nothing else was modified.

## 3. After the review

**P10 — Every recommendation gets the owner's disposition** — accepted, rejected with reason,
deferred — recorded in a "Disposition" section appended to the review (Pattern A: appended, never
edited). Accepted items are applied to the communication; a correction to the evidence is a
correction note on the report, not a silent edit. *Check:* no review is closed with an
undisposed recommendation.

## Brief template

```markdown
# <Review name> — brief
Requester's part in the communication: <what the requester produced, or "none">
## Communication
<file, commit, number of slides/pages>; text extract with notes: <path>; render: <path>
## Evidence (P2)
- <report> (+ correction note) · notes: <folder>
## The method, from the record (P1)
<quoted passages with path and section>
## Owner's positions (P3)
> "<verbatim>" — <date>; reasoning: "<verbatim>"
## Decided (P4)
- <item kept, date>
## Questions
1. Claims check (P8) · 2. Positioning against each comparable set · 3. Each owner's position (P3)
4. Contributions beyond the established markers, by outcome (P5) · 5. Gaps the communication
should acknowledge · 6. Internal consistency · 7. Ranked recommendations (none on Decided items)
## Output
One file: <path>. Derivation first (P7). Independence limit (P9).
```
