---
name: verify-running-app
description: Verify the platform works as a running application — not only that the suite passes — with a role/page smoke matrix, screenshots at desktop and phone width in both themes, and the scripted client story end to end in a real browser. Use before a demo, after any change to the web app or the simulator, and before claiming a screen "works".
---

*Script names stand for the product's own QA scripts (browser automation).*

The suite proves the parts. This Skill proves the assembled thing a client will see. Each step
below has a pass condition; "it ran" is not one. Per `conventions.md` §5.3, check the artifact —
open the screenshot, read the downloaded file — not the script's account of it.

Prerequisite: the demo is up (`stand-up-demo`). QA scripts live with the product and use the
preinstalled browser automation. The password is passed as an argument, never committed.

## 1. Suite

**Pass:** zero failures, including the web app's structural rules.

## 2. Smoke matrix — `smoke.js <password>`

Every role against every page, compared with the expected status; anonymous access must land on
the login page. **Pass:** exit 0. A page answering 200 that redirected to the login counts as a
failure (the session did not stick).

## 3. Screens — `screens.js <password> <dir> <user> <theme> <width>`

Run at least three combinations covering both themes, desktop and phone width, and three roles.
**Pass:** every page status 200 for that role (except its expected refusals), no horizontal
overflow, and — **judgment, not mechanical** — each image looked at for: text overflowing its
box, misaligned cards, unreadable chart labels, a status badge contradicting the table beside
it, raw enum values, text in the wrong language or format, and the synthetic banner present.
Write down what you looked at; "screenshots reviewed" with no findings list is the
self-certification independent review exists to distrust.

## 4. The client story — `story.js <password> <dir>`

The scripted end-to-end story a client is shown, with every step asserting its outcome: a wrong
password refused → the administrator injects a fault and advances a day → that day shows the
alarm → an operator finds it in the audit log and opens a follow-up → the operator is refused
the reports page → the auditor has no entry form and is refused the simulation page → the
supervisor generates the period's report and downloads it under the mandated file name.
**Pass:** exit 0. Then open the downloaded file: it must contain what the regulation requires
and, while the report is structurally incomplete, the file saying so.

**This step writes to the demo.** Finish with the demo reset — otherwise the client sees the QA
run's fault and follow-up.

## 5. When something fails

Fix it, re-run that step, and record the defect in the dev log if it reveals a missing rule —
the visual defects of one round (a sidebar background, card alignment, a status contradicting
the audit log) are why `build-ui-screen` has rules 8 and 9. A defect found by looking that could
have been found by a test should become a test.
