# Eval set — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Eval set
path: governance/evals/eval-sets/example-module.md
what: The specification of one module's tests: concrete cases, each with the source of its expected value, the coverage obligations met, what is not covered, and where open items went.
subsystem: data layer · verification records
pattern: A — item register
confidential: yes — the product's expected behaviour
built-with: create-eval-set
created-by: create-eval-set
changed-by: modify-eval-set
reviewed-by: review-eval-set (dispatched by run-tier2-review)
read-by: review-code-change, review-eval-set, generate-synthetic-data, build-ui-screen
owns: EVAL-nnn(a/b/…) and module case IDs
references: REQ-nnn, MODULE-x
size: — (set when the record is made real)
```

## Purpose

An eval set is the **specification of what the producer may be relied on to produce** for one
module — not a test report. It sits between the requirement and the test code: the requirement
says what must hold, the eval set says which concrete situations prove it and what the right answer
is in each, and the tests execute exactly those situations. It is the third link of the chain
`REG → REQ → EVAL → MODULE`, and the record an independent reviewer audits for **missing** cases,
which no reading of the tests themselves can find.

## What it accomplishes

- **Traceability you can execute.** One test per row, named after its ID
  (`test_eval_021c_no_alarm_at_exact_tolerance`): a failing test names its requirement without lookup.
- **Expected values that do not confirm themselves.** Every row records where its expected value
  comes from — a clause, a recorded reading, an observed failure, a reviewer's mutation — **never
  the output of the code under test**. That is what separates an eval from a tautology.
- **Coverage you can argue.** Clause enumeration, boundaries tested *at* the boundary, a case that
  must fail, absence and null states — each checked explicitly and stated.
- **Open items leave the module.** What the set cannot cover is transmitted to the requirements
  register and the roadmap, and the set says where — so it is visible to the builders it affects.
- **A regression suite that grows from its failures.** A bug adds a case reproducing it; a
  surviving reviewer mutation becomes a specified case.

## How to build it

With the Skill **`create-eval-set`** (changes through `modify-eval-set`):

1. **Enter the cycle where you are.** *Spec first* for a new requirement (cheapest way to a complete
   set), or *write-back* when a test already exists from an operation tried first, an observed
   failure or a reviewer's mutation. Either is legitimate; what is not is a row whose expected value
   was copied from the code's output.
2. **Read the requirement from the requirements document**, not from a summary; read the cited
   clause where the wording is ambiguous.
3. **Enumerate the clauses** of each requirement; every clause gets at least one case.
4. **Write the table** with concrete inputs and expected outputs, including side effects and record
   counts, and the `Source` column.
5. **Run the coverage obligations** and state the result in the document.
6. **Name the fixtures**: the shared synthetic dataset by default; hand-built edge cases only where
   needed, with the reason.
7. **Implement** one test per row through the module's public entry point, against the mandated
   stack, never importing the constant under test, asserting side effects and counts.
8. **Disclose and transmit**: what is not covered, and every open item → requirements register +
   roadmap, recorded in the set.
9. **Close the cycle in independent review** (`review-eval-set` via `run-tier2-review`): the reviewer
   derives its own case list before reading yours, re-runs the suite, and chooses mutations.

## What it looks like

```markdown
# Eval set — MODULE-balance-engine
status: reviewed · reviewer: eval log YYYY-MM-DD · requirements: REQ-021–027
tests: product/apps/balance/tests/test_balance.py

## What this covers
The daily balance and its alarm: calculated vs measured at the cut-off hour.

## Readings taken (interim — requirements register)
- "Difference" read as relative to the measured balance (REQ-021 dossier). Provisional.

## Specification
| ID | REQ | Checks | Input | Expected | Source |
|---|---|---|---|---|---|
| EVAL-021a | REQ-021 | Normal day, no alarm | opening 10 000; receipts 5 000; deliveries 3 000; measured 12 000 | calculated 12 000; difference 0.00 %; 0 alarms | REG-3.2.1 arithmetic |
| EVAL-021b | REQ-021 | Above tolerance raises one alarm | as a, measured 11 900 | difference 0.84 %; exactly 1 alarm, category "inconsistency" | REG-3.2.4 |
| EVAL-021c | REQ-021 | **At** the boundary | measured making the difference exactly 0.50 % | no alarm (≤ is inside) — provisional | REG-3.2.4 + reading R-021 |
| EVAL-021d | REQ-021 | Not checkable ≠ fine | no measurement in the window | day marked *not checkable*; no "within tolerance" badge | observed failure, YYYY-MM-DD |
| EVAL-021e | REQ-021 | Tamper attempt still logged | edit a closed day | refused **and** 1 audit record survives the rollback | reviewer mutation M7 |

## Coverage obligations checked
Clauses: 3 (compute, compare, alarm) → a, b · normal → a · boundary at 0.50 % → c · must fail → b ·
absence → d.

## Not covered yet (owed)
- Alarm types that need hardware signals — transmitted: REQ-033 (register), roadmap "Later".

## Transmitted upstream
- Re-base after a documented loss → REQ-021 dossier; roadmap risk line (client).
```

## How it is checked

- At the close of the cycle **every test has a row and every row a test** —
  `governance/evals/audit-YYYY-MM/traceability.py` lists both kinds of gap.
- No `Source` cell says "output", "current behaviour" or names the code (judgment, sampled in audits).
- Reviewer mutations: change a value the source states, remove a catalogue member, open a guard,
  suppress a side effect — a named case must fail each time. Survivors become new rows.
