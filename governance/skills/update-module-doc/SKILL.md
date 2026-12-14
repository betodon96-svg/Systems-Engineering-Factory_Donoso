---
name: update-module-doc
description: Create or update a module's status page in governance/modules/ — where the module stands, what is missing, what blocks it — whenever a module is built, changed, reviewed, unblocked or found defective. Use at the end of any work that changes a module's state, alongside update-roadmap.
---

A module page is a **derived view**: it summarises one module for someone who opens only that
module, and points at the central documents for everything it states. It is never the only
place a fact lives.

## Properties, and how each is checked

1. **Every claim on the page has a source elsewhere.** Status → `roadmap.md` §"Status
   dashboard"; open items → `requirements.md` §13 or an `open-questions/` dossier; design →
   `architecture.md` §5; test results → the module's eval set.
   *Check:* for each bullet, name the central line it summarises. A bullet with no source is
   either a missing entry in a central document (add it there first, per `log-open-issue`) or
   an invention.

2. **The figures are current.** Test counts come from the suite, not memory.
   *Check:* `.venv/bin/python -m pytest --collect-only -q apps/<app>` and compare. The
   header's `as of` date is the day the figures were taken.

3. **It agrees with the roadmap.** The status line here and the module's row in the
   dashboard and in `governance/modules/README.md` say the same thing.
   *Check:* read all three. If they disagree, the roadmap is right — fix this page, or fix the
   roadmap first if this page holds newer truth.

4. **"Missing / next" says who moves each item** — us, the owner, the client, the regulator, an expert.
   *Check:* every bullet names one, or says "us" implicitly by being buildable now.

5. **The code folder points here.** `product/apps/<app>/README.md` links this page.
   *Check:* `ls product/apps/*/README.md` covers every app (ARQ-03 lists them).

## Not this Skill's job

Deciding status (that comes from the work and the reviews), and recording decisions (dev log,
revision histories). This page reports; it does not rule.
