---
name: build-ui-screen
description: Add or change a screen in the product's web app — view, URL, template, navigation entry — so that it is authorized, reads only through module services, works offline, and holds up at phone width and in dark mode. Use whenever touching the web app.
---

*Written for a server-rendered web application; its gate, services and test files are named here
by their roles.*

Specify first: the screen's case goes in the web app's eval set (which role sees it, which role
is refused, what it must display) **before** the view exists.

## Properties, and how each is checked

Rules 1–4 are enforced by one structural test file that runs with the suite. The rest need a
look or a test of their own.

1. **Every view passes through the single authorization gate** (a decorator such as
   `requires(attribute)` that routes to the access module's enforcing service). Hiding a
   navigation link is presentation, not control. Exceptions are listed, with reasons, in an
   allow-list inside the structural test; adding one is a decision to justify there, not a
   convenience.
   *Check:* the structural test fails for an ungated view. Plus a role-level case: a user
   without the attribute is refused (**403**) by direct URL.

2. **No data-layer access in views.** Reads go through the owning module's services, so
   installation scoping and derived numbering cannot be skipped. Need a read that does not
   exist? Add it to the module's service layer.
   *Check:* the structural test fails on an ORM import in the views module.

3. **Writes go through the enforcing service**, never the model. A view that creates or changes
   a record under an attribute a read-only role holds declares itself a write (e.g.
   `requires(..., write=True)`) and calls a service that enforces write permission — the
   read-only auditor role is refused at the service, not only in the view.
   *Check:* a test that the *service* refuses, not just the view. A reviewer's mutation that
   removes the view's own check survives by design because the service still refuses — that
   is defence in depth working, and the reason not to "fix" it.

4. **Offline.** No CDN, no external font, no client framework; CSS inlined, charts rendered
   server-side as SVG.
   *Check:* the structural test fails on an external URL in a template.

4b. **An action that changes the automatic record is logged**, attributed to the user (owner
   decision). *Check:* a case asserting exactly one new audit event per action.

5. **Demo-only pages answer 404, not 403, outside demo mode** — outside a demo the page does
   not exist. *Check:* a case with demo mode off.

6. **Navigation is derived from permissions.** A new page gets its menu entry behind the same
   permission check, and an entry in the smoke-test matrix — a page missing there is a page
   nobody smoke-tests. *Check:* the smoke script exits 0 with the page listed.

7. **Numbers and dates read in the client's locale.** Volumes and amounts through shared
   formatting filters (thousands and decimal separators, fixed decimals), dates in the local
   form, regulatory labels through a label filter — never a raw enum value.
   *Check:* look at the screenshot. A raw value such as `meter_stuck` on screen is a defect.

8. **A status shown must agree with the record of truth.** The typical failure: a record shown
   "Verified" while an alarm exists for it, because the template read a computed flag instead of
   asking the audit log. *Check:* for any status badge, name its source; if
   it is not the record of truth, it is a second source that will drift.

9. **Holds at desktop and phone widths, light and dark.**
   *Check:* the screenshot script at both widths and both themes (see `verify-running-app`);
   it reports horizontal overflow. Then **look** at every image: misaligned cards, clipped
   tables, unreadable chart text, and colour that only works in one theme were all found by
   looking, none by a test. This step is judgment and is labelled as such.
