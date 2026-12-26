# 14. The 42 stages

**11 of 42 stages are LOCALLY_VERIFIED, 17 PARTIAL, 4 BLOCKED, 10 NOT_STARTED. None is INDEPENDENTLY_VERIFIED or ACCEPTED.**

- **LOCALLY_VERIFIED** means built and tested by the project itself, here partly on branches that are not merged. A document alone never counts.
- **Highest level that can be defended:** group 1 to 5 are partly working; of group 6 only stage 31, "the improver can be a candidate", is verified.
- The certificate of 24 December 2026 covers reproducibility of commit `e49e58dd` and is named at stage 6. It was given by an auditor working at our request, so the stage is still not marked as independent.
- This numbering is a new maturity list. It does not replace the older experiment numbers such as "Stage 20.36".

## Foundations and observability

| | Stage and goal | Needs | Today | Accepted when | Rejected when | Status |
|---|---|---|---|---|---|---|
| 1 | **Fixed sources.** Every result names repository, commit and tree | pins for all cited repositories. Depends on: - | baseline/components.json | all cited commits exist and their trees match | one cited commit is missing | LOCALLY_VERIFIED |
| 2 | **List of all programs.** Know every file that can start work | scripts/check_execution_paths.py. Depends on: 1 | PR 13 and work package 1: 142 files listed | every program file has a class and a reason | an unlisted file runs | LOCALLY_VERIFIED |
| 3 | **One code line.** One reviewed main branch holds engine, gate and ledger | merge PR 11 to 13 without losing a check. Depends on: 2 | none; four open pull requests, 9 files conflict between the PR 12 and PR 13 lines | main contains all three and every old suite passes | a stored result changes | NOT_STARTED |
| 4 | **Counted compute.** Every task run is counted by the evaluator | counter in permit.py and in the search. Depends on: 2 | PR 13: limit stops a run; PR 12: searches counted in rows | counts agree with an outside recount | a run exceeds its limit unnoticed | PARTIAL |
| 5 | **Complete run records.** A run leaves all rows, failures included | JSON rows, exit codes, killed runs. Depends on: 4 | PR 12 raw files; receipts of failed runs | each start has one end or the state UNKNOWN | a start without a record | LOCALLY_VERIFIED |
| 6 | **Repeatable runs.** Same commit and seed give the same bytes | quick_verify.sh, replay_meta.py. Depends on: 1 | 2 campaigns repeat byte for byte on main; e49e58dd was certified for reproducibility by Grokbot on 24 December 2026 | fresh clone gives identical files | one byte differs without explanation | LOCALLY_VERIFIED |

## Scientific validity

| | Stage and goal | Needs | Today | Accepted when | Rejected when | Status |
|---|---|---|---|---|---|---|
| 7 | **Protocol before data.** Question, endpoint and rule are fixed first | freeze with hash and date. Depends on: 5 | Stage 11 to 13 preregistered; the next one is a draft | hash predates the first row | any change after the first row | PARTIAL |
| 8 | **Separate development and test tasks.** No task is used for both | task names from separate random streams. Depends on: 5 | PR 12 `open_exam`, test_exam | no overlap; exam seed unknown before | a leaked task | LOCALLY_VERIFIED |
| 9 | **Fair rivals.** Every gain is measured against equal compute | arms fixed, random, scrambled, no inheritance, 2x and 4x compute. Depends on: 4 | explore-arms.json | all mandatory arms present, equal counts | an arm is missing | LOCALLY_VERIFIED |
| 10 | **Enough lineages.** The test can see the smallest gain that matters | power calculation. Depends on: 7 | results/reanalysis.json, decision_calibration.json | at least 80% chance at the owner's smallest worthwhile gain | fewer lineages than planned | PARTIAL |
| 11 | **Error limits for many tests.** False findings stay below a stated rate | Holm for families; growing limit per attempt. Depends on: 10 | 2.5% to 4.9% false adoptions per lineage in simulation | rate at or below 5% for the stated unit | rate above it | PARTIAL |
| 12 | **Confirmed first-order gain.** A learned solver method beats the original on new tasks | frozen engine. Depends on: 7, 9, 10 | exploratory: +0.0186 in 5 of 5 lineages; repeated by the commissioned auditor with fresh seeds | frozen rule met | interval includes zero or below the smallest worthwhile gain | PARTIAL |

## Improvement engine

| | Stage and goal | Needs | Today | Accepted when | Rejected when | Status |
|---|---|---|---|---|---|---|
| 13 | **Know why it stalls.** Name the main cause with data | reanalysis of all generations. Depends on: 5 | mean exam gain falls from 0.0081 to 0.0018 in six generations | explanation predicts a new run | a new run contradicts it | PARTIAL |
| 14 | **Keep variety.** The search does not end in a corner | wider or changeable space, restarts. Depends on: 13 | a third of final settings at the edge | fewer settings at the edge and a higher final gain | no gain at equal compute | NOT_STARTED |
| 15 | **Build own search moves.** The improver makes moves that people did not list | improver/operator_language. Depends on: 13 | 12 tests; no run | better than settings alone and than blind search | neither shown | BLOCKED |
| 16 | **Learn from refusals.** Refused candidates improve later ones | counters in learn.py. Depends on: 9 | recursive minus scrambled +0.0021 [-0.0016, +0.0057] | interval above zero | upper limit below the smallest worthwhile gain | PARTIAL |
| 17 | **Learning that pays for itself.** Gain exceeds the compute spent on learning | cheaper looks, reuse of results. Depends on: 4 | about 16,650 solves needed [14,900, 18,900] | repaid within the planned use | never repaid | PARTIAL |
| 18 | **Chosen by the system.** The system picks its own next weakness | a program that ranks weaknesses by data. Depends on: 13, 16 | none | its choices beat random choice | no difference | NOT_STARTED |

## Generational inheritance

| | Stage and goal | Needs | Today | Accepted when | Rejected when | Status |
|---|---|---|---|---|---|---|
| 19 | **Known parent and child.** Each generation names both | incumbent versions, proposal hash. Depends on: 5 | PR 12 ledger, 7 adoptions in the recorded run | chain from last to first is complete | a gap | LOCALLY_VERIFIED |
| 20 | **Only approved results pass on.** No other way into the next generation | commit_adoption. Depends on: 19 | test_stage33_adversarial, 47 tests | every attack in the list refused | one unapproved adoption | LOCALLY_VERIFIED |
| 21 | **Clean memory.** Inherited knowledge cannot carry orders or poison | clean, check_knowledge. Depends on: 20 | test_adaptive_engine | all poison cases refused | a poison case changes a permission | LOCALLY_VERIFIED |
| 22 | **Compatible surroundings.** Python and library versions are part of the lineage | record versions in the receipt. Depends on: 19 | PR 13 receipts name the environment; adoption does not check it | a different version is refused or shown harmless | silent difference | PARTIAL |
| 23 | **No inherited damage.** Old abilities are tested again before adoption | protected groups in the decision rule. Depends on: 20 | prototype rule rejects a .015 loss in every simulation | no protected group worse than the margin | one group worse | PARTIAL |
| 24 | **Value of inheritance.** Inheriting beats starting again | arm without inheritance. Depends on: 12, 20 | +0.0050 [+0.0013, +0.0086], Holm p 0.045, exploratory | confirmed in a frozen run | interval includes zero | PARTIAL |

## Governance and security

| | Stage and goal | Needs | Today | Accepted when | Rejected when | Status |
|---|---|---|---|---|---|---|
| 25 | **No start without approval.** Engine refuses to compute | permit.require in all functions. Depends on: 3 | PR 13 and work package 1; not on main, not in PR 12's engine | all program files covered on main | one path computes | PARTIAL |
| 26 | **Frozen copies closed.** Old engine copies cannot be used as a door | one hashed archive. Depends on: 25 | RT-02: not prevented | same replays, no importable copy | a replay changes | NOT_STARTED |
| 27 | **Approver cannot be invented.** The key comes from a reviewed list | trust.json in PR 13; script_approvers.json in work package 2. Depends on: 25 | RT-07b closed as RT-07c; a local commit can still add a key (RT-07d) | no start with an unlisted key in any entry point | one start with an own key | PARTIAL |
| 28 | **Different people.** Approver, operator, verifier and witness are separate | named people, separate machines. Depends on: 27 | 0 approvers, 0 witnesses listed | a run in which the operator could not approve | one person holds two roles | BLOCKED |
| 29 | **Evidence that cannot be shortened.** Removed or reordered lines are noticed | witness log with own chain; head kept elsewhere. Depends on: 5 | work package 1: 5 of 5 changes refused, honest logs pass; a cut needs `--witness-head` | all changes noticed by a stranger | one unnoticed change | PARTIAL |
| 30 | **Outside enforcement.** A separate service enforces the decision | MCPGate between approval and worker. Depends on: 25, 28 | RSI-X imports no MCPGate code | RSI-X cannot start without the service | a start without it | NOT_STARTED |

## Recursive improvement

| | Stage and goal | Needs | Today | Accepted when | Rejected when | Status |
|---|---|---|---|---|---|---|
| 31 | **The improver can be a candidate.** Search methods go through the same exam | meta_improver, engine `meta`. Depends on: 14, 20 | PR 12: 2 better improvers adopted, 3 refused | complete ledger and replay | replay differs | LOCALLY_VERIFIED |
| 32 | **Better than the original improver.** A grown improver finds better improvers | recursion_arms.py part B. Depends on: 12, 31 | +0.0047 [+0.0021, +0.0073], exploratory | confirmed in a frozen run | interval includes zero | PARTIAL |
| 33 | **Better than blind search.** Same, against the hard rival | same. Depends on: 32 | +0.0012 [-0.0019, +0.0042]: not shown | lower limit above zero, frozen run | upper limit below the smallest worthwhile gain | BLOCKED |
| 34 | **Recursion itself helps.** Growing by itself beats growing by a fixed improver | fixed arm. Depends on: 33 | +0.0012 [-0.0022, +0.0045]; runs disagree, p 0.023 | lower limit above zero, frozen run | upper limit below the smallest worthwhile gain | BLOCKED |
| 35 | **Gains that continue.** The advantage grows again in later generations | longer lineages. Depends on: 34 | none; gains shrink | two further steps, each above zero | plateau | NOT_STARTED |
| 36 | **Transfer.** The grown improver helps in another field | second task world by other authors. Depends on: 33 | held-out families of the same world only: +0.0146 | above zero in a world written by others | no gain | NOT_STARTED |

## Independent verification and maturity

| | Stage and goal | Needs | Today | Accepted when | Rejected when | Status |
|---|---|---|---|---|---|---|
| 37 | **Checker without our code.** Results can be checked without trusting the project | campaign_receipt_verifier.py, receipt_verifier.py. Depends on: 29 | PR 14 package; work package 1 repairs its log check | a stranger gets the same verdict | verdict depends on project code | LOCALLY_VERIFIED |
| 38 | **Outside code audit.** Someone outside checks the exact commits | release list. Depends on: 3, 25 | Scans by Grokbot, an AI auditor working at our request. Scan 13: QUALIFIED on all five points | auditor's signed report on the merged commit | open defect in scope | PARTIAL |
| 39 | **Outside security test.** People outside try to break the gate | test plan and rules. Depends on: 26, 27 | none | report published, findings closed | open serious finding | NOT_STARTED |
| 40 | **Outside rerun.** A stranger reruns our code | EXTERNAL_REPLICATION_PACKAGE.md. Depends on: 6 | Scan 13 reran PR 11 and 12, at our request | published by an unrelated team | result differs | PARTIAL |
| 41 | **Scientific replication.** Other people, own code, own tasks | replication guide. Depends on: 33, 40 | 0 replications | published, whatever the result | effect absent | NOT_STARTED |
| 42 | **Status review.** Outside reviewers decide whether the public status may change | written criteria. Depends on: 12, 33, 34, 35, 36, 39, 41 | AGI NOT_ESTABLISHED, RSI EXPERIMENTAL | reviewers and owner agree in writing | any earlier stage open | NOT_STARTED |

Research and security requirements, check method and responsible authority of every stage: `manifests/stages.json`.

[Overview of this package](../README.md)
