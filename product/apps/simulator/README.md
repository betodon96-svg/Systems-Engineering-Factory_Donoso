# Synthetic data simulator — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Synthetic data simulator
path: product/apps/simulator/README.md
what: The demo-only module that owns physical truth and writes only what sensors would report, so every demo alarm is a real detection by the real engine; plus the demo-building and reset commands.
subsystem: product workspace (test and demo data)
pattern: code, contained by demo mode
confidential: yes — the domain's physics
built-with: generate-synthetic-data
created-by: generate-synthetic-data
changed-by: generate-synthetic-data
reviewed-by: review-code-change, review-eval-set
read-by: stand-up-demo, verify-running-app, build-demo-video, build-walkthrough-video
owns: SIM-nn cases
references: roadmap test data, REQ-nnn
size: — (set when the record is made real)
```

## Purpose

Realistic data for demos and tests without a real installation — without ever letting the simulator do the engine's job.

## What it accomplishes

- A demo that proves detection: a simulated fault is found by the production engine from sensor-shaped records only.
- Deterministic rebuilds (same seed and date → same history), so cases can name their data.
- Containment: nothing synthetic exists unless demo mode is on and the installation is registered as synthetic.

## How to build it

With **`generate-synthetic-data`**: model physical truth; derive sensor records; predict each anomaly's exact alarm set and test it; keep draws in a fixed order; guard every function by demo mode; label everything synthetic.

## What it looks like

| Anomaly | Predicted alarms | Test |
|---|---|---|
| gauge drift 0.3 %/day | inconsistency after N days only | SIM-04 |
| loss 1.5 % | inconsistency, persisting next day | SIM-07 |
| stuck gauge | measured unchanged + inconsistency | SIM-05 |

## How it is checked

Disabling an anomaly makes its case fail; two rebuilds on one date give equal counts; grep finds no derived-table write in the simulator.
