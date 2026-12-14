# Structural rule tests — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Structural rule tests
path: product/apps/tests/README.md
what: Tests that enforce architecture and UI rules across the whole codebase: module boundaries (ARQ-nn), no network client in the product, every view behind the authorization gate, no data access in views, offline assets.
subsystem: product workspace (controls of the method)
pattern: code
confidential: yes — product structure
built-with: no Skill — written when a rule is promoted to control (conventions §9.8)
created-by: development, under build-ui-screen and modify-architecture-doc
changed-by: development
reviewed-by: review-code-change
read-by: build-ui-screen, modify-architecture-doc (inventory lists ARQ tests)
owns: ARQ-nn, UI rule test IDs
references: architecture §8 decisions
size: — (set when the record is made real)
```

## Purpose

Where guidance becomes control: a rule that was skipped twice and can be checked mechanically lives here, and the suite fails when anyone breaks it.

## What it accomplishes

Architecture decisions and screen rules are enforced on every run, not remembered; the architecture document cites the test that enforces each boundary.

## How to build it

For each promoted rule: a test that walks the source (AST or templates) and fails on a violation, with an explicit allow-list for justified exceptions, each with its reason. Cite its ID in the architecture.

## What it looks like

```python
def test_arq_04_no_network_client_in_product():
    """ARQ-04 · the product transmits nothing; submission is a person's act."""
    offenders = [f for f in product_sources() if imports_any(f, NETWORK_CLIENTS)]
    assert offenders == []
```

## How it is checked

Planting a violation (an ungated view, a cross-module import, a network import) makes the named test fail.
