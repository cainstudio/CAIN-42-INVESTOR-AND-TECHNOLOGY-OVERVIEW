# CAIN-42 RSI-X evidence portal

**Christmas Day, December 25, 2026: FIRME AI CORPORATION published evidence of a closed, governed improvement loop.** CAIN-42 RSI-X ran five generations on synthetic tasks, from signed approval to evaluation, adoption, and inheritance. Synthetic-task score rose from **0.692 to 0.915**. The [public run ledger](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/adaptive-run-ledger.json.gz) and the rerun instructions below let readers check the evidence.

The governed loop closed; the scientific question remains open. This experiment does not establish that the improver itself improved. **RSI remains experimental; AGI is not established.** This index separates CAIN's experiments, external audit verdicts, and the evidence still needed for a stronger scientific claim.

| Start here | Evidence |
| --- | --- |
| Investors | [Business case](BUSINESS_CASE.md), [milestones](MILESTONES.md), [latest external audit](AUDIT_SCAN_12.md) |
| Researchers | [Governed run artifacts](https://github.com/cainstudio/cain-42-rsi-x/tree/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver), [rerun and replay instructions](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/REPRODUCIBILITY.md) |
| Scientists | [Exploratory methods, controls and limitations](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/README.md), [computed results](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/RESULTS.txt) |

## All RSI-X evidence in one table

The newest work. For all 15 main results see the [RSI-X front page](https://github.com/cainstudio/cain-42-rsi-x#readme); for every branch and study, the [complete evidence catalogue](https://github.com/cainstudio/cain-42-rsi-x/blob/main/RSIX_COMPLETE_EVIDENCE.md).

Newest first. Every link goes to a fixed commit. All of it is CAIN's own work; no outside replication yet.

| Evidence | What it shows | What it does not show | Open it |
| --- | --- | --- | --- |
| **Mission 006** (26 December) | Why the engine stalls: candidates weaken from 0.0081 to 0.0018 mean exam gain in six generations. Forged witness logs and self-approval of scripts closed in pull requests | Second-order improvement; anything new about solvers. Exploratory analysis of stored data | [Package](evidence/mission-006-grsi-evolution/README.md) |
| **Authorization check** (Stage 20.36.2) | The engine refuses to run a campaign without a signed, single-use approval; 114 attack tests, 221 recorded results | PARTIAL: two frozen engine copies have no check, no separate approver or witness is set up | [Report](https://github.com/cainstudio/cain-42-rsi-x/blob/f5ddf51eb24c91a1a0ebb466030f5091d89c88df/research/stage20_36_2/RSIX_STAGE20_36_2_IMPLEMENTATION_REPORT.md), [folder](https://github.com/cainstudio/cain-42-rsi-x/tree/f5ddf51eb24c91a1a0ebb466030f5091d89c88df/research/stage20_36_2), [raw attack results](https://github.com/cainstudio/cain-42-rsi-x/blob/f5ddf51eb24c91a1a0ebb466030f5091d89c88df/research/stage20_36_2/evidence/attacks.jsonl), [PR 13](https://github.com/cainstudio/cain-42-rsi-x/pull/13) |
| **Recursion, larger repetition** (16 lineages) | Better than random proposals: +0.0056 [+0.0025, +0.0087] | **Negative result:** no confirmed advantage over a fixed improver, +0.0018 [-0.0008, +0.0044] | [Result](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/README.md#the-repeat-of-the-recursion-run-not-confirmed), [raw rows](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/explore-arms.json), [recompute it](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/check_arms.py), [PR 12](https://github.com/cainstudio/cain-42-rsi-x/pull/12) |
| **Learned improvers** (5 lineages, exploratory) | Better solvers than the original with equal compute, also on unseen kinds of task: +0.0146 [+0.0104, +0.0187] | Doubling the original's compute does better; no clear gain over blind search at finding improvers | [Results](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/README.md), [every number](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/RESULTS.txt) |
| **Closed governed loop** (5 generations) | 16 signed approvals, 3 adopted, 2 refused, score 0.692 to 0.915 on synthetic tasks | A better improver; independent approval | [Report](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/STAGE20_33_FINAL_REPORT.md), [run ledger](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/adaptive-run-ledger.json.gz), [rerun it](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/REPRODUCIBILITY.md), [PR 11](https://github.com/cainstudio/cain-42-rsi-x/pull/11) |

## What ran

In the [governed solver run](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/STAGE20_33_FINAL_REPORT.md), CAIN reports five generations, 16 signed approvals, three solver adoptions, and two solver candidates refused. Synthetic-task score moved from **0.692 to 0.915**. The artifacts cover proposal, exam, decision, and inheritance. The approver and witness ran on the same machine; the approvals were not independent. Scrambled knowledge helped as much as learned knowledge; this run did not show an improvement in the improver itself.

In the separately pinned **exploratory meta-learning campaign**, CAIN reports an equal-compute gain on held-out synthetic task families of **+0.0146** (95% interval **+0.0104 to +0.0187**, five lineages). The original improver with twice the compute scored higher. Learned improvers were not shown to find better future improvers than blind proposals, and the six-generation recursive comparison against a fixed improver was small (**+0.0040**, interval **+0.0001 to +0.0080**). A larger repetition with 16 new lineages **did not confirm it** (**+0.0018**, interval **-0.0008 to +0.0044**). These runs were performed by CAIN, not independent replicators.

## How to check the evidence

1. Use the pinned commits above, not the mutable branch heads. The source PRs ([solver run](https://github.com/cainstudio/cain-42-rsi-x/pull/11), [meta-learning](https://github.com/cainstudio/cain-42-rsi-x/pull/12)) provide change history and CI, not audit coverage.
2. Compare the published files against the SHA-256 manifests in the evidence folders; then follow the rerun instructions. Replaying stored results and independently reproducing the scientific claim are different checks.
3. For a confirmatory replication, preregister a primary metric and decision threshold, use new task families, match compute, and compare recursive inheritance against fixed-improver, blind-proposal, and scrambled-knowledge controls. Publish raw rows, conflicts, and negative results.

## External audit boundary

[Scan 12](AUDIT_SCAN_12.md) certified **C1 reproducibility** for its pinned public commits. **C2 evidence and release integrity, C3 public library security, and Overall were not certified.** Four certificate signatures verified against the supplied auditor key; the full archive was not verified. The [machine-readable record](CERTIFICATION_SCAN_12.json) keeps that distinction explicit.

Neither Stage 20.33 campaign above inherits those verdicts. S1 (private engines), S2 (withheld bundles), and S3 (independent scientific replication) are **NOT TESTED (NOT SUBMITTED)**. Independent scientific replications: **0**.
