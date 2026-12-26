# CAIN-42 | THE INTELLIGENCE EVOLUTION OBSERVATORY

CAIN-42 is an experimental research platform for governed recursive self-improvement, by FIRME AI Corporation.

## RSI-X evidence portal for investors and researchers

**Christmas Day, December 25, 2026: FIRME AI CORPORATION published evidence of a closed, governed improvement loop.** CAIN-42 RSI-X ran five generations on synthetic tasks, from signed approval to evaluation, adoption, and inheritance. Three improvements passed the exam and were adopted; two were refused. The approver and the witness ran on the same machine, so this was not an independent check. Recursive self-improvement remains experimental, with no outside replication yet.

**Start with the [RSI-X evidence index](RSI_EVIDENCE.md)**, [all RSI-X evidence in one table](RSI_EVIDENCE.md#all-rsi-x-evidence-in-one-table): pinned results, run artifacts, rerun instructions, and the controls that still need to be passed. CAIN's governed solver loop progressed from **0.692 to 0.915** on synthetic tasks across five generations. That demonstrates the loop, not confirmed recursive self-improvement.

### Scan 12: reproducibility certified; evidence integrity, public library security, and overall release not certified.
Reported by Grokbot, an external AI auditor, December 25, 2026. [Scan 12 findings](AUDIT_SCAN_12.md) · [Scan 12 machine-readable record](CERTIFICATION_SCAN_12.json) · [Historical Scan 11 record](CERTIFICATION.json)

### Scan 13 (25 Dec 2026): RSI-X replication & governance audit — R1–R5 QUALIFIED (not a C1/C2/C3 certification scan)
Independent re-run (commissioned; disclosed): 40/40 fresh governed runs improved (+0.256 mean). Recursion null replicated; recursive-vs-random positive control did not replicate. PR #13 start gate PARTIAL (holds on tested paths; not on main). PR #14 verifier blind spot (witness-log reorder/duplicate). RSI NOT ESTABLISHED. [Scan 13 report](AUDIT_SCAN_13.md) · [Scan 13 status (JSON)](CERTIFICATION_SCAN_13.json) · [Scan 14 prep](SCAN_14_PREP.md)

**An AGI research and development platform by FIRME AI CORPORATION.** It develops and tests methods that learn, invent and pass on what they find, and it publishes proof that others can check.

> **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.** CAIN-42 is pursuing general intelligence. It has not achieved it. RSI means recursive self-improvement.

| In 30 seconds | |
|---|---|
| **What is it?** | One platform for building intelligent systems, testing whether they really improved, and controlling what they may do |
| **What is the problem?** | AI teams often cannot tell a real improvement from more compute or luck, or prove what their agents were allowed to do |
| **What makes it different?** | Every claim is tested against a fair rival, with the pass mark set first. Failures are published too |
| **What exists today?** | Working research engines, public experiments, a live decision service, and checkers anyone can run |
| **Where is it going?** | One system that beats its separate parts on unfamiliar problems, inside a platform that teams pay for |
| **How does it make money?** | Studio subscriptions, MCPGate licences and assessments. [Business case](BUSINESS_CASE.md) |

<!-- GRSI-2026-12-26:BEGIN -->
## GRSI: governed recursive self-improvement, 26 December 2026

**GRSI means that a system improves itself in repeated rounds, and no round counts without permission, a fair test and a record.** RSI-X is CAIN-42's research system for it.

**How RSI-X works:** propose a change → get a signed approval → test it on new tasks → adopt or refuse → pass on what was adopted → repeat.

| | |
|---|---|
| **Built** | The whole loop, a start gate that refuses to compute without approval, an adoption ledger, an offline verifier. All on open branches, not on `main` |
| **Shown** | Learned improvers beat the original with equal compute per task: +0.0182 [+0.0157, +0.0207]. Exploratory, synthetic tasks |
| **Not shown** | That the improver gets better at improving. It does not clearly beat blind search, and twice the compute still beats learning |
| **New** | We found why it stalls: candidates get weaker with each generation. Two security holes were found and repaired, [15](https://github.com/cainstudio/cain-42-rsi-x/pull/15) and [16](https://github.com/cainstudio/cain-42-rsi-x/pull/16), not merged |
| **Newest** | Every governed run gets a manifest that can be checked, and approved programs can no longer take numbers from old engine copies: [details](evidence/mission-008-manifest-enforcement/README.md), [18](https://github.com/cainstudio/cain-42-rsi-x/pull/18), not merged |
| **Open** | One person holds all keys on one machine. MCPGate and ClawX are not connected to RSI-X. Independent scientific replications: 0 |
| **Next** | One code line with one gate, then a signed experiment in which the improver builds its own search moves |

**[Evidence, with commands to check it](evidence/mission-006-grsi-evolution/README.md)** · [architecture as it really is](evidence/mission-006-grsi-evolution/architecture/ACTUAL_GRSI_ARCHITECTURE.md) · [negative results](evidence/mission-006-grsi-evolution/limitations/NEGATIVE_RESULTS_AND_FAILURES.md) · [42 stages](evidence/mission-006-grsi-evolution/manifests/CAIN42_42_STAGE_GRSI_ROADMAP.md) · [claims and limits](evidence/mission-006-grsi-evolution/manifests/PUBLIC_CLAIM_REGISTRY.md)
<!-- GRSI-2026-12-26:END -->

<!-- RSIX-RESULTS-2026-12-25:BEGIN -->
## RSI-X: where the research stands, 25 December 2026

- **Solvers get better,** also on new tasks. Learned improvers beat the original with equal compute in 5 of 5 lineages.
- **The governed loop has run from end to end:** 5 generations, 16 signed approvals, 3 adoptions, 2 refusals.
- **No approval, no campaign:** on its own branch, the engine refuses to calculate without a signed, single-use approval. 114 attack tests pass. PARTIAL: two frozen engine copies have no check.
- **An improver that gets better at improving: not shown.** A larger repetition did not confirm the small gain of the first run, and doubling the compute still does better than learning.

### All main results, newest first

| Date | Experiment | Result, 95% interval in brackets | Reading |
|---|---|---|---|
| 25 Dec | [Recursion repeated with 16 new lineages](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/README.md#the-repeat-of-the-recursion-run-not-confirmed) | Each improver finds the next one, against a fixed improver: **+0.0018** [-0.0008, +0.0044] | **Negative.** An earlier small gain was not confirmed |
| 25 Dec | [Authorization check inside the engine, Stage 20.36.2](https://github.com/cainstudio/cain-42-rsi-x/blob/f5ddf51eb24c91a1a0ebb466030f5091d89c88df/research/stage20_36_2/RSIX_STAGE20_36_2_IMPLEMENTATION_REPORT.md) | 114 attack tests pass, here and in public CI; 221 attack results published | **PARTIAL.** Two frozen engine copies have no check |
| 25 Dec | [Learned improvers against the original, equal compute, 5 lineages](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/README.md) | Known kinds of task **+0.0186** [+0.0139, +0.0233], unseen kinds **+0.0146** [+0.0104, +0.0187] | **Positive, exploratory.** Doubling the compute still does better |
| 25 Dec | [Are learned improvers better at finding improvers?](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/RESULTS.txt) | Against the original +0.0077 [+0.0036, +0.0118]; against blind search +0.0027 [-0.0025, +0.0078] | **Not shown** against blind search |
| 25 Dec | [Closed governed loop, 5 generations, Stage 20.33](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/STAGE20_33_FINAL_REPORT.md) | 16 signed approvals, 3 solvers adopted, 2 candidates refused, score 0.692 to 0.915 | **Loop shown.** A better improver was not |
| 25 Dec | [Loop against a frozen improver, Stage 20.32](https://github.com/cainstudio/cain-42-rsi-x/blob/4d946848b0da71e9af4cc51260171397b06ca1cc/evidence/rsix/stage20/stage20.32-measurable-improvement/RESULT.txt) | +0.0134 [-0.0007, +0.0274] after 6 generations | **Not shown** |
| 23 Dec | [Where three second-order results came from](https://github.com/cainstudio/cain-42-rsi-x/blob/e49e58dd679c0f1297c8a4c00f3d167e4bae0f54/experiments/second_order_correction_2026-12-23/README.md) | They came from different code and baselines. Renaming a policy alone changes its score | **Correction** of our own results |
| 21 Dec | [Why recursion collapses, Stage 14](https://github.com/cainstudio/cain-42-rsi-x/blob/171aca5dc2006e7901f456578753026236a63076/experiments/stage_14/STAGE_14_DIAGNOSTIC_REPORT.md) | Chance of a genuine kept improvement: 0.47 before the first kept one, below 0.01 after it | **Diagnosis** |
| 21 Dec | [Preregistered test of second-order improvement, Stage 13](https://github.com/cainstudio/cain-42-rsi-x/blob/3f626d52df8ff55cc6447eaf8cef4287922f60a2/experiments/stage_13/evidence/main_1fe732d/REPORT.md) | Full inheritance against none: 0.000 more successful cycles per lineage, p = 0.54. New domains against the best fixed baseline: +0.040 | **Negative** on second order, positive on first order |
| 21 Dec | [Preregistered test, 144 lineages, Stage 12](https://github.com/cainstudio/cain-42-rsi-x/blob/9efed0e8d12cb24c92a90a7b8de5823f2b3c34a2/experiments/stage_12/evidence/main_0a04043/REPORT.md) | Against the best fixed baseline +0.046; repeated gains in 3 of 12 lineages, needed 6 | **Mixed** |
| 21 Dec | [First preregistered experiment, Stage 11](https://github.com/cainstudio/cain-42-rsi-x/blob/fb75a2dceeca7d2641a1d1a221c7ada7f42b4c5a/experiments/stage_11/evidence/main_8638daf/REPORT.md) | Against the best fixed baseline +0.037, against random search +0.022; library learning not shown to help | **Mixed** |
| 20 Dec | [Fresh sealed tasks, G10 against G0](https://github.com/cainstudio/cain-42-rsi-x/blob/166d0bbfdfbfb9353550d76c49640e945f66f398/experiments/pilot_sealed_holdout_2026_12_20/REPORT.md) | +0.1661 [+0.1137, +0.2203]; G10 against G5 +0.0200 [-0.0185, +0.0585] | **Positive** on first order, plateau after G5 |
| 20 Dec | [Campaigns 4B and 4C, choosing what to keep](https://github.com/cainstudio/cain-42-rsi-x/blob/60183b106ceb410a2bd7491a87d3efc09a7abcfb/experiments/campaign4c/CAMPAIGN4C_REPORT.md) | A cautious selection rule beat random by +0.036 [+0.014, +0.062] in 4B; the design in 4C did not beat random, -0.018 [-0.031, +0.002] | **Development only**, redesigned |
| 19 Dec | [Second-order tests C4 and SO2](https://github.com/cainstudio/cain-42-rsi-x/blob/c430266acc117c82b399e3de457535a258ce2726/experiments/so2_validated_confirmatory/REPORT.md) | +0.0014 [-0.050, +0.053] and +0.0140 [-0.018, +0.045] over the frozen improver | **Not supported** |
| 18 Dec | [Campaigns 1 and 2, G0 to G10](https://github.com/cainstudio/cain-42-rsi-x/blob/e49e58dd679c0f1297c8a4c00f3d167e4bae0f54/reports/CAMPAIGN2_REPORT.md) | Score 0.4584 to 0.5723, plateau after G5. Second order +0.0052 [-0.0206, +0.0309] | **First-order gain**; second order inconclusive |

**[RSI-X front page](https://github.com/cainstudio/cain-42-rsi-x#readme)** · **[complete evidence catalogue: all 112 branches and the related studies](https://github.com/cainstudio/cain-42-rsi-x/blob/main/RSIX_COMPLETE_EVIDENCE.md)** · [PR 13, authorization](https://github.com/cainstudio/cain-42-rsi-x/pull/13) · [PR 12, learned improvers](https://github.com/cainstudio/cain-42-rsi-x/pull/12) · [PR 11, closed loop](https://github.com/cainstudio/cain-42-rsi-x/pull/11)

Our own work on synthetic tasks; approver and witness ran on the same machine. The Grokbot certificates do not cover Stage 20.33 and later. AGI: NOT ESTABLISHED. RSI: EXPERIMENTAL. Outside replications: 0.
<!-- RSIX-RESULTS-2026-12-25:END -->

<!-- RSIX-LOOP-2026-12-25:BEGIN -->
## The RSI-X loop is closed, 25 December 2026

**One complete governed run is public: five generations, from proposal to signed approval, exam, receipts, adoption and inheritance.** The next generation started from what the one before had adopted.

| | |
|---|---|
| **Approvals** | 16 signed; nothing was adopted without one |
| **Decisions** | 3 better solvers adopted, 2 candidates refused because their gain was not clear |
| **Score on synthetic tasks** | 0.692 at the start, 0.915 at the end |
| **Hardening** | 32 kinds of attack and crash tested, 47 of 47 tests pass; a separate witness process keeps the history |

**Limits.** Approver and witness ran on the same machine, and nobody outside CAIN has checked this version. The improver itself was **not shown to get better**: scrambled knowledge helped as much as learned knowledge. This does not establish recursive self-improvement or AGI, and the Grokbot certificates do not cover it.

[Report](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/STAGE20_33_FINAL_REPORT.md) · [All evidence, with the run ledger](https://github.com/cainstudio/cain-42-rsi-x/tree/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver) · [Check it yourself](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/REPRODUCIBILITY.md) · [Pull request with CI](https://github.com/cainstudio/cain-42-rsi-x/pull/11)
<!-- RSIX-LOOP-2026-12-25:END -->

## Audit result, 24 December 2026 (Scan 10 anchor): reproducibility and evidence integrity certified (sixth audit in a row); Scan 12/13 update below

**CAIN-42 is real, and the evidence behind the certificates is public.** **On Christmas Eve, December 24, 2026, CAIN-42 was declared certified by Grokbot, an external AI auditor, for reproducibility and evidence integrity, for the sixth audit in a row.** Scan 12 (25 Dec 2026, Grokbot): C1 reproducibility CERTIFIED; C2 evidence/release integrity, C3 library security, and Overall NOT CERTIFIED. Scan 13 (25 Dec 2026, Grokbot, commissioned RSI replication & governance audit): R1–R5 QUALIFIED; RSI NOT ESTABLISHED; not a C1/C2/C3 certification scan. Two outside reviewers, [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (paid) and [Darla Brown](https://zenodo.org/records/25246277), have also signed and published their own checks. Library security and overall: not certified. RSI: experimental. AGI: not established.

In the eleventh audit, Grokbot also repeated three PASS attestations, and passed our containment library with 0 open defects. Counting the fifth and seventh to eleventh audits together, 10 of the 11 audited security repositories have a PASS of their own. Grokbot worked from fresh anonymous copies, and regenerated all 200 covered RSI-X files identically.

| Certificate | Fifth audit | Sixth audit | Seventh audit | Eighth audit | Ninth audit | Tenth audit | **Eleventh audit** |
|---|---|---|---|---|---|---|---|
| Reproducibility | CERTIFIED | CERTIFIED | CERTIFIED | CERTIFIED | CERTIFIED | CERTIFIED | **CERTIFIED** |
| Evidence and release integrity | CERTIFIED | CERTIFIED | CERTIFIED | CERTIFIED | CERTIFIED | CERTIFIED | **CERTIFIED** |
| Security of the public libraries | NOT CERTIFIED: 11 open test cases | NOT CERTIFIED: 16 open test cases | NOT CERTIFIED: 24 open test cases | NOT CERTIFIED: 50 open test cases | NOT CERTIFIED: 125 open test cases | NOT CERTIFIED: 125 open test cases | **NOT CERTIFIED:** 27 open test cases, all in the prompt firewall |
| Overall public release | NOT CERTIFIED | NOT CERTIFIED | NOT CERTIFIED | NOT CERTIFIED | NOT CERTIFIED | NOT CERTIFIED | **NOT CERTIFIED:** blocked only by the line above |

| Attestation | Third | Fourth | Fifth, seventh to tenth | **Eleventh** |
|---|---|---|---|---|
| Rerunning the RSI-X campaigns: 200 of 200 covered files identical | QUALIFIED | PASS | PASS | **PASS** |
| Evidence integrity: every one of 64 forged copies rejected | ADVERSE | QUALIFIED | PASS | **PASS** |
| Rerunning the RSE-3 study: every row matches the corrected table | QUALIFIED | PASS | PASS | **PASS** |
| Security fixes | QUALIFIED | QUALIFIED | QUALIFIED | **QUALIFIED** |
| Overall opinion | ADVERSE | QUALIFIED | QUALIFIED | **QUALIFIED** |

The sixth audit did not assess the attestations. The second audit was ADVERSE.

**Firewall progress.** Grokbot confirmed that version 0.5.6 blocks all 125 cases of the tenth audit, and none of 23,258 earlier test cases failed again. 19,753 new probes found 27 open cases, down from 125 in each of the two audits before.

**State of the firewall.** The 27 Scan 11 cases are open in [0.5.6](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.6). Grokbot later reported that [0.5.7](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.7) closed all 27 but had 68 new in-scope findings in [Scan 12](AUDIT_SCAN_12.md). The package should not be relied on as a security control.

**What this means.** Our published numbers for these two studies come out the same when our code is run again, and altered copies are detected. It does not show recursive self-improvement or AGI, and it is not independent scientific replication. The RSE-3 result itself is negative. Grokbot is an external AI auditor working at our request; it reports no payment and no control by us. [Eleventh audit: full result and limits](AUDIT_SCAN_11.md) · [Tenth](AUDIT_SCAN_10.md) · [Ninth](AUDIT_SCAN_9.md) · [Eighth](AUDIT_SCAN_8.md) · [Seventh](AUDIT_SCAN_7.md) · [Sixth](AUDIT_SCAN_6.md) · [Fifth](https://github.com/cainstudio/cain-42-rsi-x/blob/main/FIFTH_SCAN_RESULT.md).

### What Scan 11 certified, and what it did not
Three separate groups. A result in one says nothing about another.

| Group | What belongs to it | State |
|---|---|---|
| **A. Public release, audited by Grokbot** | Reproducibility; evidence and release integrity | **CERTIFIED** |
| | Security of the public libraries; overall public release | **NOT CERTIFIED** |
| **B. Proprietary parts, only under controlled access** | S1: private engines. S2: 439 withheld result bundles | **NOT TESTED (NOT SUBMITTED)** |
| **C. Not yet tested by anyone independent** | S3: independent scientific replication, of which there are 0 | **NOT TESTED (NOT SUBMITTED)** |

## Find your way
| | | |
|---|---|---|
| 1 | **Start here** | [What exists today](#what-exists-today) |
| 2 | **The organism** | [Architecture](ARCHITECTURE.md) |
| 3 | **Live research** | [What is running now](#live-research) |
| 4 | **Evolution timeline** | [Every experiment in the register](https://github.com/cainstudio/CAIN42-GENERATIONAL-RSI/blob/main/experiments.json), failures included |
| 5 | **RSI evidence** | [All RSI-X evidence in one table](RSI_EVIDENCE.md#all-rsi-x-evidence-in-one-table), [dashboard: solving and improving, measured apart](https://cainstudio.github.io/CAIN42-GENERATIONAL-RSI/) |
| 6 | **Model improvement** | [First test: not run yet](#live-research) |
| 7 | **Generation ladder** | [G0 to G10, with what was shown](https://github.com/cainstudio/CAIN42-GENERATIONAL-RSI#the-ladder-g0-to-g10) |
| 8 | **Capital allocation** | [What $25,000 to $1,000,000 would do](capital/SCENARIOS.md) |
| 9 | **Investor milestones** | [Stages and stop rules](capital/STAGES.md), [scorecard](capital/SCORECARD.md), [spending ledger](capital/LEDGER.md) |
| 10 | **Reproducibility** | [Run it yourself](DEMOS.md), [exact versions](EVIDENCE.md) |
| 11 | **Products** | [CAIN Studio, MCPGate, ClawX](#products) |
| 12 | **Data room** | [What a buyer would ask for](ACQUISITION_READINESS.md). Company documents are private |
| 13 | **Risks and limits** | [Main risks](#main-risks), [audit](AUDIT.md) |
| 14 | **The future** | [12, 24 and 36 months](capital/PLAN_12_24_36.md), [milestones](MILESTONES.md) |

## Live research
| Study | Question | State, 17 December 2026 |
|---|---|---|
| **Model improvement** | Can CAIN's method make a 9-billion-parameter open model a better coder, against fair rivals? | Plan and code in final checks. No model trained yet. The limit is $50 |
| **Common core** | Does one joined engine beat its parts on outside puzzles? | Development done; [final test not run](https://github.com/cainstudio/cain42-common-core) |
| **IMPROVER-1** | Does an improver that improves itself become better at improving? | [Finished today](https://github.com/cainstudio/cain42-improver-1-self-improvement-test): better, but not because it improved itself |

## WHAT EXISTS TODAY
| Working now | See it |
|---|---|
| **A live service that allows or blocks an agent's action** | [One command](DEMOS.md#1-ask-the-live-decision-service) |
| **The whole loop in miniature:** search, learn, invent, inherit, transfer, with permits and records | [Demo and 24-seed study](https://github.com/cainstudio/cain42-unified-loop-demo) |
| **Engines that pass knowledge to later generations** and repay the cost while their world stays the same | [CIE-1, v1.0.0](https://github.com/cainstudio/cain42-cie-1-inheritance-study/releases/tag/v1.0.0) |
| **A registry and dashboard of generations,** scored on solving and improving separately | [Dashboard](https://cainstudio.github.io/CAIN42-GENERATIONAL-RSI/), [code](https://github.com/cainstudio/CAIN42-GENERATIONAL-RSI) |
| **One engine for four kinds of outside puzzle** (development tasks only, final test not run) | [Common core](https://github.com/cainstudio/cain42-common-core) |
| **A local lab for fair experiments:** freeze a plan, run rivals on equal terms, export proof | [CAIN Studio Lab preview](https://github.com/cainstudio/cain-studio-lab) |
| **Signed records of blocked and allowed tool calls** | [MCPGate evidence](https://github.com/cainstudio/cain-42-mcpgate) |
| **A public research record**, including failures and corrections | [Experiment register](https://github.com/cainstudio/CAIN42-GENERATIONAL-RSI/blob/main/experiments.json) |

**Not built yet:** one integrated system tested on outside tasks, and the hosted Studio workspace for experiments.

## WHAT MAKES CAIN-42 DIFFERENT
![Diagram: research engines feed fair tests, what passes is inherited and feeds the engines. Supported by CAIN Studio, MCPGate, ClawX and public evidence](assets/platform.svg)
1. **Improvement has to survive a fair rival.** A higher score bought with more compute does not count.
2. **Knowledge is inherited, and the inheritance is tested,** including when it does harm.
3. **The improver itself is on trial.** We ask whether a system gets better at improving, not only better at tasks.
4. **Action needs permission, and leaves a record.** Agent proposes → CAIN decides → MCPGate enforces → system executes → evidence remembers.
5. **You do not have to trust us.** Plans, raw data and checkers are public.

Each part exists elsewhere. The bet is on joining them, and so far **joining them has not been shown to beat the best single part.**

## WHAT THE EVIDENCE SHOWS
| Question | Answer today | Evidence |
|---|---|---|
| Does it learn from its own work? | **Yes, where tasks share structure:** 9 to 14 more solved per 100 | [ONJOB-1](https://github.com/cainstudio/cain42-onjob-1-learning-study) |
| Does inherited knowledge help? | **Yes, in a stable world:** +12.9 points. It fades or harms when the world changes | [CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study) |
| Do gains speed up over generations? | **No.** In the stable world they slowed. When the world changed, generations got worse | [Generations](https://github.com/cainstudio/CAIN42-GENERATIONAL-RSI/blob/main/REPORT.md) |
| Does knowledge carry to another domain? | **In one small demo, by design:** +26.0 points. Not shown between real domains | [Unified loop](https://github.com/cainstudio/cain42-unified-loop-demo) |
| Does the whole beat its parts? | **Not shown.** In the demo, no: +0.7 points, pass mark 3. One engine solves 90 of 685 development tasks from five outside benchmarks; its two parts alone solve 78 and 77 (development tasks, final test not run) | [Unified loop](https://github.com/cainstudio/cain42-unified-loop-demo), [common core](https://github.com/cainstudio/cain42-common-core) |
| Does learning repay its cost? | **In three of four conditions of one study,** by 2.0 to 18.9 points. It lost 2.9 when tasks shared nothing. Other studies did not repay | [Learning cost](https://github.com/cainstudio/CAIN42-GENERATIONAL-RSI/blob/main/LEARNING_COST.md) |
| Does the improver improve itself? | **Not shown.** An improver became better at improving solvers (4.1 to 5.1 more solved per 100, also on new kinds in the same made-up worlds), but improving itself was not the reason: the original did as well making the same edits. The main test narrowly failed: +0.9992 and +1.31 points, pass mark 1.0 in both scorings. Three outside systems report positive results | [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test), [comparison](https://github.com/cainstudio/cain42-project-genesis-omega/blob/main/competitors/COMPETITOR_INTELLIGENCE_REPORT.md) |
| Is it general? | **No:** 10 of 400 ARC-AGI-1 and 0 of 120 ARC-AGI-2 puzzles, without a language model | CAIN's own ledger, not public since 25 December 2026 |
| Does CAIN add to a strong language model? | **Not shown:** 0 and 1 extra of 164 coding tasks | CAIN's own ledger, not public since 25 December 2026 |
| Does the gate hold? | **Against our own attacks:** 12 of 12 blocked. No outside test | [MCPGate](https://github.com/cainstudio/cain-42-mcpgate) |

Most results come from puzzles we made. [Every claim with the evidence against it](https://github.com/cainstudio/cainstudio/blob/main/CLAIMS.md).

**Checked by people outside:** [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) signed a paid offline review of published files (165 checks, 100 repositories). [Darla Brown](https://zenodo.org/records/25246277) signed a reproduction of one older engine, KSR-81R (run output not public yet). Neither covers the newer studies above, which are internal.

## THE NEXT 12 MONTHS
**Goals, not results.** [Baselines, tests and finish lines](MILESTONES.md).

| Milestone | Today | Goal |
|---|---|---|
| 1. One system beats its parts | Not met | At least 3 points on outside tasks, equal compute |
| 2. Unfamiliar tasks | 10 of 400, 0 of 120 | Beats fair baselines in 3 outside fields, and adds 5 points to a strong model |
| 3. A better improver, made by itself | Not shown: first study failed its main test | Passes in two different studies |
| 4. Outside reruns | One, of an older engine | Three, of recent studies, with public output |
| 5. Outside security test | AI audit of 11 public repositories: [10 PASS, 1 QUALIFIED](AUDIT_SCAN_11.md). None by people, none of the product | One, with findings fixed |
| 6. Studio research workspace | Local preview | 8 of 10 outside users finish a comparison alone |
| 7. Paying pilots | None shown yet | 3, with 1 renewed |

## Products
| | Role | State |
|---|---|---|
| **[CAIN Studio](https://cainstudio.online/)** | Where people build and test intelligent systems | Live site and decision service. Experiments: [local preview](https://github.com/cainstudio/cain-studio-lab) only |
| **[MCPGate](https://mcpgate.online/)** | Enforces decisions inside the customer's systems | Public evidence, private code. Hosted blocking is [off until turned on](https://cainstudio.online/not-yet) |
| **[ClawX](https://clawx.click/evidence/)** | Local agent interface and human approval | Public evidence registry. No public demo of approvals |

## Business in brief
**First customers:** teams shipping AI agents that must satisfy a buyer's security review. **Then:** AI labs, universities and enterprise research teams that need fair experiments.
**Revenue:** not disclosed. Validated demand: none shown yet. The hosted service has published plans. Prices and packages are [listed separately from guesses](BUSINESS_CASE.md).
**Why it could become large:** if AI systems keep improving and acting on their own, someone must measure the improvement and control the action. **Why it might not:** large vendors are entering, and our scientific advantage is unproven.

## Main risks
- The central research question may come out negative.
- Nearly all evidence is internal and on made-up tasks. AI agents (mainly Claude) design and check much of it.
- No industry certification such as SOC 2 or ISO 27001, no security test by outside people, no patents filed. The two certificates above come from an AI auditor.
- A small team and a small compute budget.

## What more funding would speed up
Legal review first, then outside proof, then first pilots, then larger tests with strong models. [Six illustrative amounts](capital/SCENARIOS.md), each adding up exactly. This page gives no terms and **is not an offer to sell securities.**

## Where to go next
| You are | Start with |
|---|---|
| **An investor** | [Business case](BUSINESS_CASE.md), [milestones](MILESTONES.md), [latest outside audit](AUDIT_SCAN_12.md), [self-assessment](AUDIT.md) |
| **A technical reviewer** | [Demos](DEMOS.md), then [architecture](ARCHITECTURE.md) |
| **A researcher** | [How to challenge a result](https://github.com/cainstudio/cainstudio/blob/main/RESEARCHERS.md) |
| **A possible customer** | [Assessment](https://cainstudio.online/assessment/) or [book a demo](https://cainstudio.online/book-demo) |

**Investor contact:** [talosai2026@gmail.com](mailto:talosai2026@gmail.com), or [book a meeting](https://cainstudio.online/book-demo) and say that it is an investor inquiry. Security reports: [policy](https://cainstudio.online/.well-known/security.txt).

**Newest research program:** [five connected improvement loops](https://github.com/cainstudio/CAIN42-OMEGA-ULTIMATE-RSI-INTELLIGENCE-LOOPS), opened today. Exact versions of everything cited are in [EVIDENCE.md](EVIDENCE.md). Work status is in [STATUS.md](STATUS.md). Changes are in [CHANGELOG.md](CHANGELOG.md).
