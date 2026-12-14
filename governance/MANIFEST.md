# Manifest — the factory's records and their Skills

```
provenance:
  derived from: the factory-record block at the top of every record in governance/, product/, communications/, data/, research/
  regenerate:   python tools/check_traceability.py --manifest
  do not edit by hand
```

## Records

| Record | Path | Subsystem | Built with | Created by | Changed by | Reviewed by |
|---|---|---|---|---|---|---|
| Independent analysis | `communications/analyses/YYYY-MM-DD-analysis.md` | communications (derived output) | review-communication when it reviews a communication against evidence; otherwise no Skill — dispatched like a review (run-tier2-review) with its own brief | an independent agent | none | none |
| Brand assets | `communications/brand/README.md` | communications (input) | no Skill — owner-provided | owner | owner | none |
| Status deck edition — sources | `communications/presentations/YYYY-MM-DD-status/SOURCES.md` | communications (derived output) | build-status-deck | build-status-deck | none | review-communication (dispatched by run-tier2-review), for editions going outside |
| Teaser video edition | `communications/videos/YYYY-MM-DD-teaser/README.md` | communications (derived output) | build-demo-video | build-demo-video | none | none — check.py and a sampled contact sheet |
| Walkthrough video edition | `communications/videos/YYYY-MM-DD-walkthrough/README.md` | communications (derived output) | build-walkthrough-video | build-walkthrough-video | none | none — check.py compares the coverage table with the chapters |
| Workflow map | `communications/workflow-maps/YYYY-MM-DD-map/README.md` | communications (derived output) | build-workflow-map | build-workflow-map | none | none — every figure reproduced by the commands in the Skill |
| Test and operating data | `data/README.md` | data layer · source corpus (operating data) | generate-synthetic-data (synthetic part); no Skill for real data — the owner obtains it with consent | owner (real), generate-synthetic-data (synthetic) | none | none |
| Architecture document | `governance/architecture/architecture.md` | data layer · knowledge records | create-architecture-doc | create-architecture-doc | modify-architecture-doc (fired by the inventory after every build) | review-architecture-doc (dispatched by run-tier2-review) |
| Conventions reference | `governance/conventions.md` | method (cuts through the data layer and the agentic harness) | no Skill — written with the owner at bootstrap | owner with the producer (bootstrap) | owner rulings, recorded by the producer | none yet |
| Eval-suite audit — decisions | `governance/evals/audit-YYYY-MM/DECISIONS.md` | data layer · verification records | no Skill — a candidate | owner, recorded by the producer | none | none |
| Eval-suite audit — facts | `governance/evals/audit-YYYY-MM/FACTS.md` | data layer · verification records | no Skill — a candidate | producer, using traceability.py | none | REPORT.md audits FACTS.md |
| Eval-suite audit — report | `governance/evals/audit-YYYY-MM/REPORT.md` | data layer · verification records | no Skill — a candidate | an independent auditor dispatched through run-tier2-review | none | none |
| Eval-log entry | `governance/evals/eval-logs/YYYY-MM-DD-tier2-review-example.md` | data layer · verification records | create-eval-log-entry | create-eval-log-entry (written by the reviewer under run-tier2-review) | none — corrections are new entries | none — it is the review |
| Eval-set index | `governance/evals/eval-sets/README.md` | data layer · verification records | create-eval-set | create-eval-set | create-eval-set, modify-eval-set | none |
| Eval set | `governance/evals/eval-sets/example-module.md` | data layer · verification records | create-eval-set | create-eval-set | modify-eval-set | review-eval-set (dispatched by run-tier2-review) |
| Reviewer mutation set | `governance/evals/mutation-sets/example-module.md` | data layer · verification records | review-eval-set (step 6) and review-code-change (step 7) — recorded today inside eval logs | review-eval-set, review-code-change | review-eval-set, review-code-change | none — it is review evidence |
| Consolidated review findings | `governance/evals/review-findings-YYYY-MM-DD.md` | data layer · verification records | no Skill — a candidate | producer after a review batch | producer, recording the owner's rulings | none |
| Review plan | `governance/evals/review-plan.md` | data layer · orchestration | no Skill — written by the producer at the owner's request; maintained through run-tier2-review | producer, at the owner's request | run-tier2-review | none |
| Agent runtime configuration | `governance/harness-runtime.md` | agentic harness · runtime (described in the data layer) | no Skill — set up by the owner with the producer | owner with the producer | owner (approves every environment change) | review-deployment-config (for the product side only) |
| Bug / change log | `governance/logs/bug-change-log.md` | data layer · decision records | create-bug-log-entry | create-bug-log-entry | create-bug-log-entry | none |
| Dev log | `governance/logs/dev-log.md` | data layer · decision records | create-dev-log-entry | create-dev-log-entry | create-dev-log-entry | none |
| Module page | `governance/modules/MODULE-example.md` | data layer · status records (derived) | update-module-doc | update-module-doc | update-module-doc | none — agrees with the roadmap or is wrong |
| Module index | `governance/modules/README.md` | data layer · status records (derived) | update-module-doc | update-module-doc | update-module-doc | none — checked against the roadmap |
| Open-questions index and rules | `governance/open-questions/README.md` | data layer · knowledge records | log-open-issue | log-open-issue | log-open-issue | none |
| Open-question dossier | `governance/open-questions/REQ-nnn-example.md` | data layer · knowledge records | log-open-issue | log-open-issue | log-open-issue (closing) | none — the register is authoritative |
| Operating manual | `governance/operating-manual.md` | method (cuts through the data layer and the agentic harness) | no Skill — written with the owner at bootstrap | owner with the producer (bootstrap) | owner rulings, recorded by the producer | none |
| Project handover | `governance/project-handover.md` | data layer · source corpus | no Skill — the bootstrap questions of the method handover | owner (bootstrap) | none — superseded by the records it seeds | none |
| Source corpus — the obligation text | `governance/regulation/README.md` | data layer · source corpus | no Skill — the owner obtains and selects sources | owner | owner (adds a source or a new version) | none — it is what others are reviewed against |
| Requirements document | `governance/requirements/requirements.md` | data layer · knowledge records | create-requirements-doc | create-requirements-doc | modify-requirements-doc, log-open-issue | review-requirements-doc (dispatched by run-tier2-review) |
| Roadmap | `governance/roadmap/roadmap.md` | data layer · status records | create-roadmap | create-roadmap | update-roadmap (always, at the end of any work), log-open-issue (risk lines) | none (internal consistency with requirements and architecture) |
| Meeting transcripts | `governance/transcripts/README.md` | data layer · source corpus | no Skill — recorded and added by the owner | owner | none | none |
| Use-case document | `governance/use-cases/use-cases.md` | data layer · knowledge records | create-use-case-doc | create-use-case-doc | modify-use-case-doc | review-use-case-doc (dispatched by run-tier2-review) |
| Scripted client story | `product/DEMO.md` | product workspace (read by the harness) | no Skill — development | development | development | verify-running-app (the story runs end to end) |
| Environment bootstrap | `product/ENVIRONMENT.md` | product workspace (tools of the harness) | no Skill — development | development | development | review-deployment-config |
| Product README — build, test, demo | `product/README.md` | product workspace (read by the harness) | no Skill — development | development | development | review-deployment-config |
| Module code README | `product/apps/example/README.md` | product workspace (link to data layer) | update-module-doc | update-module-doc | update-module-doc | none |
| Module test suite | `product/apps/example/tests/README.md` | product workspace (executes the data layer's eval sets) | create-eval-set (step 3, implement) | create-eval-set | modify-eval-set | review-eval-set, review-code-change |
| Synthetic data simulator | `product/apps/simulator/README.md` | product workspace (test and demo data) | generate-synthetic-data | generate-synthetic-data | generate-synthetic-data | review-code-change, review-eval-set |
| Structural rule tests | `product/apps/tests/README.md` | product workspace (controls of the method) | no Skill — written when a rule is promoted to control (conventions §9.8) | development, under build-ui-screen and modify-architecture-doc | development | review-code-change |
| Deployment configuration | `product/deploy/README.md` | product workspace (reviewed by the harness) | no Skill — development | development | development | review-deployment-config (dispatched by run-tier2-review) |
| QA scripts | `product/tools/qa/README.md` | product workspace (tools of the harness) | verify-running-app | development, under verify-running-app | development (build-ui-screen rule 6) | review-code-change |
| Research outputs | `research/README.md` | data layer · knowledge records (research) | no Skill in the repository — the runtime's deep-research procedure | research agents, synthesised by the producer | none — a new question is a new report | none — claims cite their sources |

## Skills → records

| Skill | Creates | Changes | Reviews | Reads |
|---|---|---|---|---|
| `build-demo-video` | `communications/videos/YYYY-MM-DD-teaser/README.md` | — | — | `communications/brand/README.md`<br>`communications/videos/YYYY-MM-DD-teaser/README.md`<br>`product/README.md`<br>`product/apps/simulator/README.md` |
| `build-status-deck` | `communications/presentations/YYYY-MM-DD-status/SOURCES.md` | — | — | `communications/analyses/YYYY-MM-DD-analysis.md`<br>`communications/brand/README.md`<br>`governance/architecture/architecture.md`<br>`governance/evals/eval-logs/YYYY-MM-DD-tier2-review-example.md`<br>`governance/evals/review-findings-YYYY-MM-DD.md`<br>`governance/evals/review-plan.md`<br>`governance/logs/dev-log.md`<br>`governance/modules/MODULE-example.md`<br>`governance/modules/README.md`<br>`governance/open-questions/REQ-nnn-example.md`<br>`governance/requirements/requirements.md`<br>`governance/roadmap/roadmap.md`<br>`product/DEMO.md`<br>`research/README.md` |
| `build-ui-screen` | `product/apps/tests/README.md` | `product/tools/qa/README.md` | — | `governance/evals/eval-sets/example-module.md`<br>`product/apps/tests/README.md`<br>`product/tools/qa/README.md` |
| `build-walkthrough-video` | `communications/videos/YYYY-MM-DD-walkthrough/README.md` | — | — | `communications/brand/README.md`<br>`communications/videos/YYYY-MM-DD-walkthrough/README.md`<br>`product/DEMO.md`<br>`product/README.md`<br>`product/apps/simulator/README.md` |
| `build-workflow-map` | `communications/workflow-maps/YYYY-MM-DD-map/README.md` | — | — | — |
| `create-architecture-doc` | `governance/architecture/architecture.md` | — | — | `governance/requirements/requirements.md`<br>`governance/use-cases/use-cases.md` |
| `create-bug-log-entry` | `governance/logs/bug-change-log.md` | `governance/logs/bug-change-log.md` | — | — |
| `create-dev-log-entry` | `governance/logs/dev-log.md` | `governance/logs/dev-log.md` | — | `governance/operating-manual.md` |
| `create-eval-log-entry` | `governance/evals/eval-logs/YYYY-MM-DD-tier2-review-example.md` | — | — | — |
| `create-eval-set` | `governance/evals/eval-sets/README.md`<br>`governance/evals/eval-sets/example-module.md`<br>`product/apps/example/tests/README.md` | `governance/evals/eval-sets/README.md` | — | `data/README.md`<br>`governance/evals/mutation-sets/example-module.md`<br>`governance/requirements/requirements.md`<br>`governance/use-cases/use-cases.md` |
| `create-requirements-doc` | `governance/requirements/requirements.md` | — | — | `governance/regulation/README.md`<br>`governance/transcripts/README.md` |
| `create-roadmap` | `governance/roadmap/roadmap.md` | — | — | `governance/architecture/architecture.md`<br>`governance/requirements/requirements.md` |
| `create-use-case-doc` | `governance/use-cases/use-cases.md` | — | — | `governance/requirements/requirements.md`<br>`governance/transcripts/README.md` |
| `generate-synthetic-data` | `data/README.md`<br>`product/apps/simulator/README.md` | `product/apps/simulator/README.md` | — | `data/README.md`<br>`governance/evals/eval-sets/example-module.md`<br>`governance/roadmap/roadmap.md` |
| `log-open-issue` | `governance/open-questions/README.md`<br>`governance/open-questions/REQ-nnn-example.md` | `governance/open-questions/README.md`<br>`governance/open-questions/REQ-nnn-example.md`<br>`governance/requirements/requirements.md`<br>`governance/roadmap/roadmap.md` | — | `governance/open-questions/README.md` |
| `modify-architecture-doc` | `product/apps/tests/README.md` | `governance/architecture/architecture.md` | — | `governance/operating-manual.md`<br>`product/apps/tests/README.md` |
| `modify-eval-set` | — | `governance/evals/eval-sets/README.md`<br>`governance/evals/eval-sets/example-module.md`<br>`product/apps/example/tests/README.md` | — | `governance/evals/mutation-sets/example-module.md`<br>`governance/logs/bug-change-log.md`<br>`governance/requirements/requirements.md` |
| `modify-requirements-doc` | — | `governance/requirements/requirements.md` | — | `governance/logs/bug-change-log.md` |
| `modify-use-case-doc` | — | `governance/use-cases/use-cases.md` | — | — |
| `review-architecture-doc` | — | — | `governance/architecture/architecture.md` | `governance/architecture/architecture.md`<br>`governance/open-questions/README.md`<br>`governance/open-questions/REQ-nnn-example.md`<br>`governance/requirements/requirements.md`<br>`governance/use-cases/use-cases.md` |
| `review-code-change` | `governance/evals/mutation-sets/example-module.md` | `governance/evals/mutation-sets/example-module.md` | `product/apps/example/tests/README.md`<br>`product/apps/simulator/README.md`<br>`product/apps/tests/README.md`<br>`product/tools/qa/README.md` | `governance/architecture/architecture.md`<br>`governance/evals/eval-sets/README.md`<br>`governance/evals/eval-sets/example-module.md`<br>`governance/regulation/README.md`<br>`governance/requirements/requirements.md`<br>`product/apps/example/tests/README.md` |
| `review-communication` | — | — | `communications/presentations/YYYY-MM-DD-status/SOURCES.md` | — |
| `review-deployment-config` | — | — | `governance/harness-runtime.md`<br>`product/ENVIRONMENT.md`<br>`product/README.md`<br>`product/deploy/README.md` | `governance/architecture/architecture.md`<br>`product/ENVIRONMENT.md`<br>`product/deploy/README.md` |
| `review-eval-set` | `governance/evals/mutation-sets/example-module.md` | `governance/evals/mutation-sets/example-module.md` | `governance/evals/eval-sets/example-module.md`<br>`product/apps/example/tests/README.md`<br>`product/apps/simulator/README.md` | `governance/evals/eval-sets/README.md`<br>`governance/evals/eval-sets/example-module.md`<br>`governance/regulation/README.md`<br>`governance/requirements/requirements.md`<br>`product/apps/example/tests/README.md` |
| `review-requirements-doc` | — | — | `governance/requirements/requirements.md` | `governance/regulation/README.md` |
| `review-use-case-doc` | — | — | `governance/use-cases/use-cases.md` | `governance/regulation/README.md`<br>`governance/requirements/requirements.md` |
| `run-tier2-review` | `governance/evals/audit-YYYY-MM/REPORT.md`<br>`governance/evals/eval-logs/YYYY-MM-DD-tier2-review-example.md` | `governance/evals/review-plan.md` | `communications/presentations/YYYY-MM-DD-status/SOURCES.md`<br>`governance/architecture/architecture.md`<br>`governance/evals/eval-sets/example-module.md`<br>`governance/requirements/requirements.md`<br>`governance/use-cases/use-cases.md`<br>`product/deploy/README.md` | `governance/evals/eval-logs/YYYY-MM-DD-tier2-review-example.md`<br>`governance/evals/review-plan.md`<br>`governance/harness-runtime.md`<br>`governance/logs/dev-log.md`<br>`governance/operating-manual.md` |
| `stand-up-demo` | — | — | — | `data/README.md`<br>`governance/harness-runtime.md`<br>`product/ENVIRONMENT.md`<br>`product/README.md`<br>`product/apps/simulator/README.md`<br>`product/tools/qa/README.md` |
| `update-module-doc` | `governance/modules/MODULE-example.md`<br>`governance/modules/README.md`<br>`product/apps/example/README.md` | `governance/modules/MODULE-example.md`<br>`governance/modules/README.md`<br>`product/apps/example/README.md` | — | `governance/evals/eval-logs/YYYY-MM-DD-tier2-review-example.md`<br>`governance/modules/README.md`<br>`governance/requirements/requirements.md`<br>`governance/roadmap/roadmap.md`<br>`product/apps/example/tests/README.md` |
| `update-roadmap` | — | `governance/roadmap/roadmap.md` | — | `governance/evals/eval-logs/YYYY-MM-DD-tier2-review-example.md`<br>`governance/evals/review-findings-YYYY-MM-DD.md` |
| `verify-running-app` | `product/tools/qa/README.md` | — | `product/DEMO.md` | `product/DEMO.md`<br>`product/apps/simulator/README.md`<br>`product/tools/qa/README.md` |
