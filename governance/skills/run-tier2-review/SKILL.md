---
name: run-tier2-review
description: Launch a tier-2 review (any review-* Skill, or verify-running-app used as a gate) so that it is performed by an independent reviewer — a fresh agent with none of the requesting session's context, working on a pinned copy of the repository — and collect its result. Use whenever a review in evals/review-plan.md, or any other tier-2 review, is due. The requesting session never performs the review itself.
---

## The rule this Skill exists to enforce

**Whoever built or changed an artifact does not review it.** `operating-manual.md` §4 requires every
tier-2 review to run "in a fresh session with no shared context from whoever built the
module". Written only in prose, that rule leaves the building session to decide for
itself whether it applies. So it lives here: a session that needs a review **calls this
Skill**, and this Skill hands the review to someone else. The requesting session's part is
dispatch and bookkeeping — never judgment on the artifact.

## Who the reviewer is

- **In an agent CLI with sub-agents:** a fresh general-purpose sub-agent. **Never `fork`** — a fork inherits the whole conversation, which is
  exactly the shared context the rule forbids.
- **Otherwise:** a new session started by a person, given the same brief.
- One reviewer per review. A reviewer that finds it was involved in building the artifact
  stops and says so.

## What the requester prepares

1. **A pinned copy.** `git worktree add --detach <dir> <commit>` — one per review, outside
   the working tree the requester keeps editing. Never the agent tool's built-in worktree
   isolation: it provisions from the default branch, which has been dozens of commits behind
   (`operating-manual.md` §4, "Pin the revision").
2. **An isolated test database.** Each reviewer gets its own `DATABASE_URL` name
   (`…/<project>_rev_<nn>`); the test runner creates and drops its own test database from it, so
   reviewers running at the same time do not collide.
3. **The brief — and only the brief** (template below): the review Skill to follow, the scope
   from `evals/review-plan.md`, the pin and its content check, the environment, the output
   path.

## What the requester must not pass

- Its own explanation of the code, its expectations, its design reasoning, or what it
  "already checked". The reviewer reads the repository like anyone else would.
- Conclusions phrased as facts. The plan's *focus* column goes across as **areas the review
  must cover**, not as findings to confirm.

## What the reviewer may and may not do

- Read anything in the pinned copy; run the suite and any probe (mutations, scripts) **in
  that copy**; revert its probes before finishing.
- Write exactly one file: the eval-log entry at the given path, following
  `create-eval-log-entry`.
- **Not** edit product code or governance documents, **not** commit, **not** push.
  Fixing is a separate step, by the requester, after the findings are read.

## Brief template

```
You are an independent tier-2 reviewer. You have not seen how this code was built, and you
must not ask the building session for its reasoning.

Follow the Skill at <worktree>/governance/skills/<review-skill>/SKILL.md exactly
[, and also <second skill>].

Target: <module / artifact> — <paths>, eval set <path>, requirements <REQ range>.
Areas the review must cover (from governance/evals/review-plan.md, row <n>; treat them as
questions, not conclusions): <focus>.
Scope: <full | the delta since <commit>>.

Work only in <worktree>. Before anything else run `git -C <worktree> rev-parse --short HEAD`
— it must print <commit> — and `ls <worktree>/governance/evals/review-plan.md`; stop if
either fails.
Environment: <database host and role>. Run the product's interpreter from <worktree>/product,
with DATABASE_URL=<…>/<project>_rev_<nn> in front of every command that touches the database.

Do not modify product code or governance documents, do not commit, do not push. Revert any
probe you make. Write one file: <worktree>/governance/evals/eval-logs/<date>-tier2-<kind>-<target>.md,
per governance/skills/create-eval-log-entry/SKILL.md.

Reply with: the pinned commit you verified; the number of findings by severity; each
finding in one line; the status recommendation; anything you could not run, and why.
```

## After the reviewer returns

1. Confirm the log file exists in the pinned copy; copy it into the working tree unchanged.
   The requester does not edit a reviewer's findings.
2. Update the row in `evals/review-plan.md` (run, findings).
3. Route the findings (`operating-manual.md` §5): open items through `log-open-issue`; defects to be
   fixed, then a **scoped re-review** through this Skill again.
4. `git worktree remove` the pinned copy.

## When results surprise

Inconsistent findings between reviewers, a reviewer that could not do what its Skill asks,
or a result that looks wrong is information about the **Skill**, not only the artifact:
record it in the dev log and decide with the owner whether the review Skill is edited,
split, or a variant created. Do not quietly re-run until the answer looks right.
