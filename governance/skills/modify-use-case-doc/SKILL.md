---
name: modify-use-case-doc
description: Apply a change to one or more existing use cases in a regulated-software project's use-case document — following a requirement change, a corrected workflow understanding, or a client-driven adjustment. Use when the use-case document already exists and a specific use case needs to change, never for drafting the first version.
---

You are changing an **existing** use-case document, not creating one. If none exists yet,
use `create-use-case-doc` instead.

## Before you start

1. Read the project's shared conventions reference (`governance/conventions.md`) for the
   baseline/change-control rule and rationale-logging convention: a use case is never
   silently edited away or overwritten — every change is a new, dated revision with
   rationale, appended to history.
2. Identify exactly which use-case ID(s) are affected, and which `REQ-nnn` ID(s) they
   link to. If the trigger for this change is a requirements-doc change, confirm which
   `REQ-nnn` revision drove it so the rationale can cite it precisely.

## Making the change

1. Append a new revision entry: date, author, what changed, and why — citing the
   triggering requirement/transcript/decision by ID (and commit SHA if this traces to a
   product-code change), per the conventions doc's logging format.
2. If the change alters the flow's meaning (not just wording), reset `status` to `draft`
   and reapply preliminary marking — it needs to clear review again.
3. Don't bundle unrelated fixes into this change; log those separately.

## After the change

Flag that the modified use case needs to go back through `review-use-case-doc` before its
status can advance past `draft` again (unless it was a pure clarification). Suggest a
corresponding bug/change log entry if applicable.
