---
name: review-deployment-config
description: Independently validate how the platform is deployed and run — settings that change between environments, start scripts, container and hosting configuration, and the guards that keep demo and production apart — by regenerating the expected configuration from the requirements and actually running it. Use as the independent gate for any change to deployment or runtime configuration, which review-code-change does not cover.
---

You are the **independent reviewer** of deployment and runtime configuration, not its author.
Run this in a fresh session with no shared context from whoever wrote it. It exists because
deployment files are code that no eval set covers: a configuration can pass its author's own
checks and still fail in the real service (a recovery mode, a rewritten request header, a lifecycle
command that never ends): the author tests what they expect the platform to do, not what it does.

## Scope

- The settings module — everything read from the environment; defaults.
- `.env.example`, the setup script.
- Dev-container configuration, the hosting blueprint and start script of the public demo, and
  the service units of an on-premises installation.
- The demo/production guards: the demo-mode flag, the public-demo flag, and the system check
  that refuses an inconsistent combination.

## Method: regenerate-and-diff, then run it

1. Read the operating manual's constraints (deterministic, offline-capable, no runtime AI), the
   architecture's deployment note, the security requirements, and the requirements doc's open
   items on deployment.
2. **Before reading the files**, write down for each environment — local development, cloud dev
   environment, public demo, production installation — what must be true: debug off or on,
   secret-key source, allowed hosts and CSRF origins, HTTPS handling behind a proxy, cookie
   security, database, demo flags, what runs at start and what must never run there.
3. Read the files and diff against that expectation. Check specifically:
   - **Demo never reaches production.** The demo flags cannot be on in a production
     configuration by default or by copy-paste; the system check still fires without the
     explicit public-demo flag.
   - **No debug pages on the internet.** Any internet-facing configuration has debug off.
   - **Secrets** come from the environment or are generated; none committed; none printed to
     logs except demo credentials explicitly marked synthetic.
   - **Behind a proxy:** host, Origin and scheme as the proxy actually sends them; the client IP
     for the security log — the proxy's address is not the user's.
   - **Lifecycle:** every start command ends (servers detached), is idempotent, and tolerates
     running twice or concurrently.
   - **Data loss on restart:** what an ephemeral filesystem or a free database's expiry destroys,
     and whether that is disclosed.
4. **Run it.** The framework's deployment check with each environment's variables; the start
   script against an empty database and again against a populated one; for containers, bring
   them up with the CLI version the service uses. Record anything you could not run and why — an
   unexercised path is a finding, not a pass.

## Output

Findings (file, what is wrong, the environment where it bites, evidence) and a status
recommendation, logged with `create-eval-log-entry`. Route what is not a defect here with
`log-open-issue`.
