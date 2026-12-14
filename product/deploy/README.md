# Deployment configuration — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Deployment configuration
path: product/deploy/README.md
what: How the product runs per environment: settings, the hosting blueprint and start script of the public demo, on-premises service units, and the demo/production guards.
subsystem: product workspace (reviewed by the harness)
pattern: code
confidential: yes — infrastructure
built-with: no Skill — development
created-by: development
changed-by: development
reviewed-by: review-deployment-config (dispatched by run-tier2-review)
read-by: review-deployment-config
owns: —
references: REQ-nnn (security)
size: — (set when the record is made real)
```

## Purpose

Deployment files are code no eval set covers; this record says what they are and which gate reviews them.

## What it accomplishes

A public demo that rebuilds itself on push without exposing debug pages or letting demo mode reach production.

## How to build it

Per environment, write down what must be true (debug, secrets, hosts, proxy headers, cookies, database, demo flags, what runs at start); implement; then have it reviewed by running it, not reading it.

## What it looks like

| Environment | Debug | Demo | Start | Notes |
|---|---|---|---|---|
| local | on | on | runserver | — |
| public demo | off | on (explicit public flag) | start script: server first, rebuild in background | auto-deploys on push |
| production | off | off | service units | decision pending |

## How it is checked

review-deployment-config: deployment check per environment; start script against empty and populated databases.
