# Agent runtime configuration — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Agent runtime configuration
path: governance/harness-runtime.md
what: How the agentic harness runs: the agent runtime and models, isolated containers, the environment setup script, network allow-list, credential handling, and the hooks that enforce session discipline.
subsystem: agentic harness · runtime (described in the data layer)
pattern: edited when the environment changes
confidential: yes — accounts, hosts and environment names
built-with: no Skill — set up by the owner with the producer
created-by: owner with the producer
changed-by: owner (approves every environment change)
reviewed-by: review-deployment-config (for the product side only)
read-by: stand-up-demo, run-tier2-review
owns: —
references: —
size: — (set when the record is made real)
```

## Purpose

The harness is the half of the factory that is not in the repository: the runtime the agents live
in. This record describes it, so the harness can be rebuilt and its controls are known — the
repository alone cannot show that a hook exists or which hosts an agent can reach.

## What it accomplishes

- Makes the harness **reproducible**: a new environment can be configured to the same rules.
- States the controls that live outside git — the session-end hook that refuses to finish with
  uncommitted work; the rule that secrets never pass through chat.
- Explains the failure modes of an ephemeral container (lost virtual environment, database, `.env`)
  and where their recovery is written.

## How to build it

No Skill. Write down, with the owner: the runtime and how sessions start (and that reviewers are
fresh agents, never forks); the container lifetime and what is lost on recycle; the setup script
the environment runs; the network policy (allowed hosts, package registries); how credentials are
entered (the runtime's secure form, never chat) and that a declined request is not repeated; the
hooks and what each enforces; the models in use and how a model change is recorded.

## What it looks like

| Element | Setting | Why |
|---|---|---|
| Sessions | cloud agent sessions, one per task; reviewers launched fresh | independence (conventions §9.4) |
| Containers | ephemeral; reclaimed after inactivity | the repository is the only durable state |
| Session-end hook | refuses to end with uncommitted or unpushed changes | nothing lost on recycle |
| Network | allow-list + package registries | research agents report what they could not reach |
| Credentials | runtime form only; injected by the proxy | never in chat, never in git |
| Setup script | recreates database, environment and demo | recovery in minutes |

## How it is checked

On a fresh container, the setup script restores a working demo (stand-up-demo properties); a session cannot end with uncommitted work (try it).
