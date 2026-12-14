---
name: create-eval-set
description: Draft the deterministic test/eval cases (EVAL-nnn) for a regulated-software project, one or more per requirement, forming the permanent regression suite. Use when a requirement has no eval cases yet — usually before the implementation — and also to write down cases that already exist as tests (from an operation tried first, an observed failure or a reviewer's mutation) before the cycle closes in review.
---

You are drafting **tier-1 deterministic test/eval cases** — these run against the actual
product code, in ordinary CI, on every change, forever. This Skill is domain-agnostic;
what the product does comes from the requirements/use-case docs, not from this file.

## When this runs

**Within the cycle, wherever it is** (`conventions.md` §9.2). An
eval goes through *specify, run, analyse, improve, adapt*; every stage runs at least once and
the cycle closes in independent review, but the specification need not come first. Two
common entries:

- **Spec first** — the usual case for a new requirement: enumerate what *should* be checked
  while you only know the requirement. Cheapest way to a complete set.
- **Write-back** — a test already exists because an operation was tried first, a failure
  was observed, or a reviewer's mutation survived. Write its row now, from what was learned,
  and run the coverage obligations below over the whole requirement — a set grown only from
  what happened to be tried has the holes nobody tried.

What makes either legitimate is the **source of the expected value**, not the order. Each
row records it in a `Source` column — regulation text (cite the clause), recorded reading (cite
the decision), observed failure, or reviewer's mutation. **Never the output of the code under
test**: a value copied from what the producer printed confirms itself whenever it was
written. A row whose source is a reading not yet confirmed is marked *provisional*.

What fails is not the order but the closing: tests accumulate in the suite with no row, their
cycle never closed. Before a module is sent to `review-eval-set`, every test has a row and every row has
a test.

## Before you start

1. Read the conventions reference (`governance/conventions.md`) for the traceability
   scheme: an `EVAL-nnn` case shares its number with its parent `REQ-nnn`, with a
   lowercase letter suffix when a requirement needs more than one case
   (`REQ-014` → `EVAL-014a`, `EVAL-014b`).
2. Read the `REQ-nnn` requirement(s) you're writing cases for **directly from
   `requirements.md`**, plus the relevant use case if one exists — a requirement is often
   best tested through the flow described there.
3. Only draft eval cases for requirements that are at least `status: draft` and reasonably
   stable — if a requirement is still highly ambiguous/flagged, note that the eval case
   depends on it being resolved first rather than guessing at the resolution.

## Step 1 — Specify the cases

Write the specification table in the eval-set document. On the spec-first entry, do it with
no test code yet: it is cheap, and it forces you to enumerate what *should* be checked while
you still only know the requirement. On the write-back entry, derive each row from the
requirement and the recorded source, not by reading the test or the code back.

| Column | Content |
|---|---|
| `EVAL ID` | Per the conventions scheme. |
| `REQ-nnn` | Parent requirement(s). |
| Checks | One plain sentence — what this case establishes. |
| Input | Concrete, specific values or state. Not "a valid record" — the actual record. |
| Expected | The concrete expected output, state change, or raised error. Include side effects (log/alarm records written, fields set). |
| Source | Where the expected value comes from: regulation clause, recorded reading (decision), observed failure, or reviewer's mutation. Never the code's output. *Provisional* if the reading is unconfirmed. |
| `MODULE-x` | Which module exercises it, or "not yet assigned" if it doesn't exist yet. |

**Coverage obligations — check each explicitly, and state in the document that you did:**

1. **Clause enumeration.** Break the requirement into its distinct clauses/conditions.
   Every clause maps to at least one case. A requirement listing four independent triggers
   needs four cases, not one that happens to fire.
2. **The normal satisfying case.**
3. **Boundary conditions the requirement implies** — thresholds tested *at* the boundary,
   not comfortably either side of it. Where a requirement names a percentage, a duration,
   or a count, the boundary case is mandatory: this is where interpretation errors hide,
   and where two plausible readings of a regulation produce nearly identical results
   everywhere *except* at the boundary.
4. **At least one case that should fail the requirement** — proving the test isn't vacuous.
5. **Absence and null states**, where the requirement implies a distinction between "checked
   and fine," "checked and wrong," and "not checkable." Collapsing the third into the first
   is a defect class this project has already hit once.

Write cases so they're mechanically checkable — a test runner should execute the case and
get pass/fail without interpreting intent.

## Step 2 — Fixtures and synthetic data

State which fixture each case runs against. Prefer the project's shared synthetic dataset
where one exists over per-test inline fixtures: inline fixtures make each test readable but
give no cross-module integration coverage, and a shared realistic dataset is usually needed
for demo/report-generation work anyway. Where a case genuinely needs a hand-built edge-case
fixture (an impossible-in-practice state, a specific boundary value), build it inline and
say why.

If the shared dataset needs extending to support a case, extend it — don't quietly fall back
to an inline fixture that hides the gap.

## Step 3 — Implement

Now write the test code. The eval-set document is the traceability index and specification;
the tests are the executable artifact. Neither duplicates the other's content.

If, while implementing, you discover a case in the spec table that can't be written as
specified — state that in the document and say why. Do not silently drop it, and do not
silently reshape it into whatever was easy.

### Test implementation conventions

**Naming and linkage.** One test function per `EVAL-nnn`, named
`test_eval_<id>_<short_description>` so the document and the suite stay mechanically linked
and a failure names its requirement without a lookup. A reader must be able to go from a
failing test to the requirement it protects in one step.

**Assert the obligation, not the implementation.** A test that would need rewriting after a
refactor with no behavior change is testing structure, not the requirement. Exercise the
module through its public entry point — the service function, the management command — not
its internal helpers.

**Never import the constant you are testing.** If a requirement names a threshold, a
duration, or a count, write that literal value into the test, taken from the regulation, not
imported from the code under test. Importing the code's own constant means a wrong constant
passes its own test — the assertion becomes a tautology and the single most consequential
class of defect (a misread numeric obligation) goes undetected. The test is the second,
independent statement of the number; that is its whole value.

**Assert side effects, not just return values.** Where a requirement obliges a record to be
written, a field to be set, an alarm to be raised, or an error to be raised, assert on that
too. A function returning the right value while failing to write its mandated audit record
satisfies no requirement. Assert the *count* of records created as well as their content —
this catches both silent no-ops and accidental duplicates.

**Don't test the framework.** Asserting that the ORM persists a field tests the ORM. Assert
the behavior the requirement demands, at the layer where this project's own logic decides
it.

**Don't mock the system under test.** Mock only genuinely external boundaries the project
doesn't own (hardware interfaces, third-party services). Everything inside the module —
including its database — runs for real, against the mandated stack. A test suite that
passes against a substituted datastore is not evidence when the datastore itself is a
regulatory requirement.

**Parametrize enumerable obligations.** Where a requirement enumerates categories,
triggers, or profiles, parametrize over all of them rather than testing one representative.
A requirement naming six categories with one test covering one category is 17% covered while
appearing green.

**Each test independent.** No ordering dependency, no shared mutable state, no reliance on
data another test created. Every test builds what it needs and can run alone.

**Beware the test harness hiding the defect.** A test asserting *both* that an exception was
raised *and* that a side effect persisted is unreliable under a transactional test harness.
`pytest-django`'s `django_db` wraps each test in a transaction, and `pytest.raises` catches
the exception **inside** that transaction — so a rollback the exception would cause in
production never reaches the assertion. The test passes *because of* the harness, not
because the behaviour is correct.

This is not hypothetical: five `MODULE-event-log` cases asserted that a blocked tamper attempt
still writes its audit record, and all five passed while the record was in fact being rolled
back in every real caller. Verified by probe outside the harness — 1 record written with no
enclosing transaction, 0 with one.

Where a requirement demands *both* refusal and a durable record, prove durability outside the
harness: `pytest.mark.django_db(transaction=True)`, or a probe that commits and re-reads on a
separate connection. Reason about what the harness is doing differently from production
before trusting any test whose subject is persistence-under-failure.

**Boundary cases must sit exactly at the boundary.** A threshold test using a value
comfortably past the limit passes under both a correct and an incorrect reading of the rule
and therefore distinguishes nothing. Write the case *at* the boundary and, where the
requirement's wording makes inclusivity ambiguous, one on each side of it.

## Step 4 — Disclose what this pass does not cover

List what a reader might reasonably expect to be covered and isn't: requirements whose
triggers depend on unbuilt modules, hardware signals, or auth that doesn't exist yet;
permission rules with no enforcement point yet; anything deferred.

## Step 5 — Push findings upstream (mandatory, not optional)

**An eval-set document is not a valid final home for an open item.** It is too granular to
be read by the builders of other modules, so an item that lives only here is invisible
exactly to the people who need it. Every out-of-scope disclosure and every genuine finding
must be transmitted upward before this Skill is complete:

1. **If it is an unresolved question, a missing input, or a decision someone must make** —
   write it to `requirements.md` as a new `REQ-nnn` open item via `modify-requirements-doc`,
   stating what is unknown, what it blocks, and who must resolve it. This is the single
   source of truth for open items; do not restate its text elsewhere.
2. **If it blocks or affects another module** — add a "Blocked by / Affected by" reference
   to that module's entry in `roadmap.md` via `update-roadmap`, pointing to the `REQ-nnn`
   ID. Point, never restate: a second copy of the text is what causes drift.
3. **If it is a defect in already-reviewed work** — route it through the bug/change log
   (`create-bug-log-entry`).

State in the eval-set document where each disclosed item was transmitted to, so a reader can
verify the transmission actually happened rather than trusting that it did.

## After drafting

Drafted eval cases are themselves an AI-authored development artifact, so they go through
independent review (`review-eval-set`, dispatched by `run-tier2-review`) before status can
move to `reviewed` — that review is where the cycle closes. Mark `status: draft` and apply preliminary marking until then; cases derived
from a still-preliminary requirement should say so explicitly, since they'll need
re-checking if that requirement changes.

Once reviewed and implemented, they become part of the permanent regression suite that runs
on every product change. Provisional rows wait for operational validation — a regulator-accepted
filing, a verifier, real site data — which the owner arranges (`conventions.md` §9.9).
