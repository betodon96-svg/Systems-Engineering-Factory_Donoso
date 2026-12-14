---
name: stand-up-demo
description: Bring the platform up from a cold or recycled container into a clean, client-ready demonstration — database, a synthetic installation with months of history, one login per role, and the web app serving. Use before any client demo, after a container recycle, or whenever someone asks to "run the app".
---

*Command names are those of a typical web stack; use the product's own.*

Read the product README's "Demo" section for the commands themselves. This Skill states what
must be **true** when you hand the demo to someone, and how to confirm each property — per
`conventions.md` §5.2, a list of commands is not a Skill.

## Bringing it up

```bash
cd product
./setup.sh --demo          # env, venv, database, role, migrate, build the demo
<run the server>           # in the background, bound where the viewer is
<optional live feed>       # synthetic events every few seconds
```

`setup.sh` is idempotent. A recycled container loses the virtual environment, the database role,
the database and `.env` — all outside git — and `setup.sh` recreates all four.

## Properties that must hold before handing over

1. **Demo mode is on here and only here.** `DEMO_MODE=True` in `.env`; it defaults to `False`
   everywhere else and the simulator refuses to run without it.
   *Check:* `.env` says `True`; `.env.example` says `False` — if the example ever says `True`,
   that is a defect: a production `.env` copied from it would accept synthetic data. Backstop: a
   framework system check refuses to start with demo mode on and debug off unless the explicit
   public-demo flag is set.

2. **The schema is current.** *Check:* the migration check exits 0.

3. **The demo was built from scratch for this session, not inherited.** Anything a previous QA
   run did (an injected fault, an open follow-up, a generated report) is visible to the client
   otherwise. *Check:* the last thing run was the demo reset, and its output ended with its
   success line; the simulation page shows only the scripted anomalies and no
   "ahead of the real date" badge.

4. **Every role can log in and sees exactly its permitted pages.**
   *Check:* the smoke script exits 0 (see `verify-running-app`). It leaves access events in the
   audit log — harmless, and a demonstrable feature.

5. **The credentials exist, are private, and are not in git.**
   *Check:* the credentials file is mode `600` and `git check-ignore` lists it. Give the password
   to the presenter out of band; never paste it into a commit, PR, roadmap or log.

6. **The server answers where the viewer is.**
   *Check:* the login page returns `200`; bound to `0.0.0.0` when anyone other than this machine
   is viewing; in a cloud session, report the port with the preview tool.

7. **The synthetic banner is on every page.** It keeps a screenshot from being mistaken for a
   real installation's records. *Check:* look at every screenshot — the banner is
   template-driven, so one missing page means a template that does not extend the base layout.

## Things that are deliberately not automatic

- **No framework superuser.** A scripted default would be a real credential nobody chose; the
  demo's administrator is an application *profile*.
- **The demo's history ends yesterday.** Rebuild it on the morning of a demo if it was built days
  earlier, or the dashboard shows an installation that stopped reporting.
