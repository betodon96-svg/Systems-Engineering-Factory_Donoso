---
name: generate-synthetic-data
description: Extend or change the synthetic data feed (the simulator) — new anomaly types, new site parameters, new demo scenarios or datasets — without letting synthetic data contaminate real installations or letting the simulator do the engine's job for it. Use whenever touching the simulator or the demo-building commands.
---

*For any product whose demo and tests need realistic input data — for example a simulated physical
process measured by sensors.*

Read the simulator's eval set first: it is the specification, and per the operating manual's
build sequence a new behaviour gets its eval case there **before** code.

## The model, in one paragraph

The simulator owns **physical truth** — the real state of the process — and derives what the
**sensors** would report from it. It writes only those sensor records. Everything downstream —
daily cut-offs, balances, alarms, the regulatory report — is computed by the **real** engine
from the sensor records, exactly as it would be from hardware. A demo alarm is therefore a real
detection of a simulated fault, never a staged one. That is the whole value of the demo; every
property below protects it.

## Properties

1. **The simulator never writes a derived figure.** It writes raw sensor records and its own
   bookkeeping; cut-offs and alarms come only from the engine's service.
   *Check:* grep the simulator's services for writes to derived tables or the audit log — only
   reads, the teardown, and scripted *routine* user events (written through the access module,
   as a real site would have them) are allowed. Any alarm written by the simulator is a defect.

2. **Every anomaly has a predicted alarm signature, and a test asserts the exact set.** Assert
   the alarm set *equals* the prediction — not that "some alarm" fired (a defect once carried
   against the engine's own eval set).
   *Check:* disable the anomaly (return the inputs unchanged); its case must fail. If it still
   passes, the test is vacuous.

3. **Deterministic.** Same seed and date → same day, so a demo can be rebuilt identically and an
   eval case can name its data.
   *Check:* the determinism case; two demo rebuilds on the same date report the same counts. A
   new random draw goes **at the end** of the fixed draw order, or every existing day changes.

4. **Physically possible.** Quantities never negative, never above capacity; a constraint is
   applied against the running state **at the moment** it applies, not the opening figure.
   *Check:* a case run with parameters where each constraint actually binds. A reviewer's
   mutation removing a capacity cap survived until such a case existed.

5. **Contained.** Nothing synthetic is created, advanced, or deleted unless demo mode is on
   **and** the installation is registered as synthetic.
   *Check:* every public simulator function calls the demo-mode guard first; refusal cases cover
   the rule. Reset deletes only registered synthetic installations.

6. **Labelled.** Synthetic names carry a visible "SYNTHETIC DATA" marker; identifiers are
   visibly fake; every page shows the demo banner. *Check:* the demo-building constants; any
   screenshot.

7. **Teardown is visibly outside the rules.** The audit log is append-only, so the teardown of a
   synthetic installation deletes it with raw SQL — the one place in the codebase allowed to,
   and only for a registered synthetic installation.
   *Check:* `grep -rn "DELETE FROM" product/` finds it there only.

## Parameters

Site parameters are the roadmap's **proposed, unconfirmed** figures (its "Test data" section).
Changing one is a roadmap edit, not just a code edit — the table there is what a client
conversation will correct.

## Limitations to keep disclosed

Log any you add per `log-open-issue`: what is a parameter rather than modelled equipment, which
behaviours depend on an open expert question, and which demo events are dated at build time
while the history is in the past.
