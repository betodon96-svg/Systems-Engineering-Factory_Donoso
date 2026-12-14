# SE Factory — agent instructions for this folder

This folder is a **generic enabling system** for end-to-end systems engineering with AI agents: a
data layer, an agentic harness and a method, ready to onboard into a new project. It contains no
product.

**Start with [`HOW-TO-CAPITALIZE.md`](./HOW-TO-CAPITALIZE.md).** It is the starting point for a
practitioner or a team building their own enabling system from this folder, and §9 is the protocol
an agent follows when asked to set up a new project from it.

Then, as needed:

- [`README.md`](./README.md) — what is in the folder.
- [`ARCHITECTURE.md`](./ARCHITECTURE.md) — the architecture of the factory.
- [`governance/conventions.md`](./governance/conventions.md) — the schema: IDs, how a requirement
  is written (§2.1, INCOSE form), status, change control, the checking regime.
- [`governance/operating-manual.md`](./governance/operating-manual.md) — the sequence the Skills
  run in.
- [`governance/MANIFEST.md`](./governance/MANIFEST.md) — which Skill creates, changes, reviews and
  reads each record.

Rules for working in this folder:

1. **Templates are not data.** A record whose first line ends in "— placeholder" describes how to
   build the real record; its examples are illustrations, never facts of a project.
2. **Keep it generic.** Nothing project-specific goes into this folder; a project copies the folder
   and makes its records real in its own repository.
3. **Keep it traceable.** After any change to a record or a Skill, run
   `python tools/check_traceability.py` (it must print `traceability complete`); regenerate the
   manifest with `--manifest` when a header changes.
