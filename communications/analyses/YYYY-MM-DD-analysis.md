# Independent analysis — placeholder

> **Template.** Stands for this record until the Skill (or the procedure) named in its header makes
> it real. Until then it explains the record's purpose, what it accomplishes, how to build it, what
> it looks like and how it is checked.

```factory-record
record: Independent analysis
path: communications/analyses/YYYY-MM-DD-analysis.md
what: An independent analysis of the product from an outside point of view (e.g. its business value judged as a customer would), written by an agent that did not build it.
subsystem: communications (derived output)
pattern: one file per analysis; immutable
confidential: yes — product, market and pricing
built-with: review-communication when it reviews a communication against evidence; otherwise no Skill — dispatched like a review (run-tier2-review) with its own brief
created-by: an independent agent
changed-by: none
reviewed-by: none
read-by: owner, build-status-deck
owns: —
references: the demo, the requirements
size: — (set when the record is made real)
```

## Purpose

A view of the product the producer cannot give: from someone who did not build it, asked a business question.

## What it accomplishes

Surfaces what a customer would value, doubt or refuse to pay for — before a customer does.

## How to build it

Brief an independent agent with the question, the audience and the materials (running demo, requirements), not the producer's opinions; ask for claims with their evidence and an explicit list of what it could not judge.

## What it looks like

```markdown
# Business value — independent analysis
The problem the customer has · The demo, judged as that customer · What is missing for them to buy · Pricing options and reasoning · What I could not judge
```

## How it is checked

Claims cite the demo screen or requirement they rest on (spot-check); the brief is recorded with the analysis.
