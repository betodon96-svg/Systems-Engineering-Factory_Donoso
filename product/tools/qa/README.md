# QA scripts — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: QA scripts
path: product/tools/qa/README.md
what: Browser-automation scripts that check the running application: a smoke matrix, screenshots at two widths and two themes, and the scripted client story.
subsystem: product workspace (tools of the harness)
pattern: code
confidential: yes — product pages and roles
built-with: verify-running-app
created-by: development, under verify-running-app
changed-by: development (build-ui-screen rule 6)
reviewed-by: review-code-change
read-by: verify-running-app, stand-up-demo, build-ui-screen
owns: —
references: —
size: — (set when the record is made real)
```

## Purpose

Prove the assembled thing a client will see, not only the parts the suite tests.

## What it accomplishes

Catches what a suite misses: logic defects visible on screen, sessions that do not stick, layout that breaks at phone width or in one theme.

## How to build it

Smoke: every role × every page with its expected status. Screens: every page at desktop and phone width, light and dark, reporting overflow. Story: the scripted client story with an assertion per step. Password as an argument, never committed.

## What it looks like

| Script | Pass condition |
|---|---|
| smoke | exit 0; a 200 that redirected to login counts as failure |
| screens | no overflow; then every image looked at |
| story | exit 0; the downloaded file opened |

## How it is checked

verify-running-app's pass conditions.
