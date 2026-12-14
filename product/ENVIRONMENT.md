# Environment bootstrap — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Environment bootstrap
path: product/ENVIRONMENT.md
what: The setup script, the example environment file, the settings read from the environment, and the dev-container configuration — what makes the workbench reproducible.
subsystem: product workspace (tools of the harness)
pattern: code
confidential: yes — infrastructure details
built-with: no Skill — development
created-by: development
changed-by: development
reviewed-by: review-deployment-config
read-by: stand-up-demo, review-deployment-config
owns: —
references: REQ-nnn (security, database mandate)
size: — (set when the record is made real)
```

## Purpose

Ephemeral containers lose everything outside git; this is how the product's half of the workbench comes back in minutes.

## What it accomplishes

- Recovery from a recycled container is a command, not an afternoon.
- Safe defaults: the example environment file has demo mode **off**, so a production file copied from it cannot accept synthetic data.
- A system check refuses inconsistent combinations (demo on, debug off) unless explicitly allowed.

## How to build it

Write `setup.sh` idempotent (virtual environment, database role and database, migrations, optional demo); `.env.example` with safe defaults and a comment per variable; settings that read only from the environment; a dev-container definition tested with the service's own CLI.

## What it looks like

| File | Does | Safe default |
|---|---|---|
| `setup.sh` | env, venv, database, migrate, `--demo` | — |
| `.env.example` | every variable, commented | `DEMO_MODE=False`, `DEBUG=False` |
| settings | reads env only; system check for flag combinations | refuses demo + no debug |
| dev container | lifecycle commands that end | — |

## How it is checked

`setup.sh` run twice gives the same result; `.env.example` says demo off; the framework's deployment check passes per environment (review-deployment-config).
