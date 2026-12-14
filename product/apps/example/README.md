# Module code README — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Module code README
path: product/apps/example/README.md
what: One line in each module's code folder pointing to its module page.
subsystem: product workspace (link to data layer)
pattern: pointer only
confidential: no content of its own
built-with: update-module-doc
created-by: update-module-doc
changed-by: update-module-doc
reviewed-by: none
read-by: developers
owns: —
references: MODULE-x
size: — (set when the record is made real)
```

## Purpose

A developer in the code reaches the governance record in one step.

## What it accomplishes

Closes the loop code → record that the record → code links (paths in module pages and the architecture) open.

## How to build it

Created with the module page by `update-module-doc`.

## What it looks like

```markdown
Status, requirements and open items: governance/modules/MODULE-example.md
```

## How it is checked

Every module folder has one (`ls product/apps/*/README.md`).
