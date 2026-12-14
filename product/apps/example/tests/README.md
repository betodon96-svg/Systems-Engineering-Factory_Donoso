# Module test suite — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Module test suite
path: product/apps/example/tests/README.md
what: The executable half of an eval set: one test function per specified case, named after its ID, run on every change against the mandated stack.
subsystem: product workspace (executes the data layer's eval sets)
pattern: code; grows with the eval set
confidential: yes — product code
built-with: create-eval-set (step 3, implement)
created-by: create-eval-set
changed-by: modify-eval-set
reviewed-by: review-eval-set, review-code-change
read-by: review-code-change, review-eval-set, update-module-doc
owns: test functions test_eval_<id>_…
references: EVAL-nnn, REQ-nnn
size: — (set when the record is made real)
```

## Purpose

Turns each specified case into something that objects automatically when the product is wrong — the oracle that executable artifacts get and knowledge artifacts do not.

## What it accomplishes

- Regression protection on every change.
- A failing test names its requirement (by its ID in the name) without lookup.
- Evidence a reviewer can re-run, mutate and see fail.

## How to build it

Implement from the eval set's rows, never the other way round (`create-eval-set` conventions):
through the module's public entry point; literal values from the source, never the constant under
test; assert side effects and record counts; mock only external boundaries; parametrise enumerable
obligations; prove persistence-under-failure outside the transactional harness.

## What it looks like

```python
def test_eval_021c_no_alarm_at_exact_tolerance(day_at_tolerance):
    """EVAL-021c · REQ-021 · boundary: 0.50 % is inside (REG-3.2.4; provisional reading R-021)."""
    result = close_day(day_at_tolerance.date)
    assert result.difference_pct == Decimal("0.50")
    assert AuditEvent.objects.filter(kind="alarm", day=day_at_tolerance.date).count() == 0
```

## How it is checked

traceability.py: every test has a row; reviewer mutations make named tests fail.
