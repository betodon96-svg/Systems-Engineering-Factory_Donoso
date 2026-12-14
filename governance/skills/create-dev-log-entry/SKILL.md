---
name: create-dev-log-entry
description: Append an entry to the running dev log when a session produced a decision with its reasoning, or a lesson, that no other record holds — pointing at commits, roadmap and IDs for the rest. Invoked from operating-manual.md's build sequence (step 7); not every session needs one.
---

Read the conventions reference (`governance/conventions.md`) for the rationale-logging
convention before writing.

## Writing the entry

Append to the dev log (`governance/logs/dev-log.md`), newest first, never editing or
removing a prior entry. Write for a reader who has none of this session's conversational
context — assume they only have this entry and whatever it links to. Each entry records:

- Date.
- What was worked on, in plain terms (not a transcript of the session — a summary someone
  could skim in 30 seconds and understand what happened and why it mattered).
- Which artifacts/IDs were created, modified, or reviewed (`REQ-nnn`, `UC-nnn`,
  `EVAL-nnn`, Skills, conventions doc, etc.), and the product commit SHA(s) if code
  changed.
- Any decisions made in-session and their rationale, if not already captured by the more
  specific log/revision-history for that decision (don't duplicate a bug-log or
  requirements-revision entry here — just point at it by ID).
- Open items / what's queued next, so a future session (with no memory of this one) knows
  where to pick up.
