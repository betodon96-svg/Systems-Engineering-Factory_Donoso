# Module index — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Module index
path: governance/modules/README.md
what: The list of module pages with each module's status.
subsystem: data layer · status records (derived)
pattern: derived view; carries provenance
confidential: yes — names the product's modules
built-with: update-module-doc
created-by: update-module-doc
changed-by: update-module-doc
reviewed-by: none — checked against the roadmap
read-by: update-module-doc, build-status-deck
owns: —
references: MODULE-x
size: — (set when the record is made real)
```

## Purpose

Entry point for anyone who cares about one module only.

## What it accomplishes

One line per module, consistent with the roadmap, linking to the page and the code.

## How to build it

Maintained by **`update-module-doc`** whenever a module's state changes.

## What it looks like

| Module | Status (from roadmap) | Page | Code |
|---|---|---|---|
| MODULE-balance-engine | built · reviewed · re-review owed | [page](./MODULE-example.md) | `product/apps/balance/` |

## How it is checked

Every module in the requirements' module index has a row; statuses equal the roadmap's.
