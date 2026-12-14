---
name: create-bug-log-entry
description: Append an entry to the bug/change log recording a bug found (in the product, or in a governance artifact) or a change decision (scope cut, client compromise) that isn't already captured by a document's own revision history. Use whenever a bug is found or a change decision is made that needs a permanent, dated record.
---

Read the conventions reference (`governance/conventions.md`) for the rationale-logging
convention before writing — the format below follows it.

## Writing the entry

Append to the bug/change log (`governance/logs/bug-change-log.md`), newest first, never
editing or removing a prior entry — a correction to an earlier entry is a new entry that
references it, not an edit in place. Each entry records:

- Date and a short title.
- **What**: the bug (what broke, under what conditions) or the change decision (what was
  decided).
- **Why**: the rationale — how the bug was found, or what triggered the decision (client
  request, regulation re-reading, cost/schedule tradeoff, etc.).
- **What it affects**: every ID touched (`REQ-nnn`, `EVAL-nnn`, `UC-nnn`, `MODULE-x`) and
  the product commit SHA(s) that fixed it, if applicable. Reference, don't duplicate —
  link to the actual requirement/use-case/eval entry rather than restating its content.
- **Status**: open / fixed / decided, and if fixed, how it was verified (e.g. "new
  `EVAL-014c` added reproducing this, now passing").

If the bug traces back to a requirement or use-case needing a correction, that correction
happens via `modify-requirements-doc` / `modify-use-case-doc` / `modify-eval-set` — this
Skill only records the bug log entry, cross-linked to whatever fix results.
