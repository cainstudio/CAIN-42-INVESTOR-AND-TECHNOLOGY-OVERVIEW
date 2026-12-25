# CAIN-42 RSI-X evidence portal

**Christmas Day, December 25, 2026: FIRME AI CORPORATION published evidence of a closed, governed improvement loop.** CAIN-42 RSI-X ran five generations on synthetic tasks, from signed approval to evaluation, adoption, and inheritance. Synthetic-task score rose from **0.692 to 0.915**. The [public run ledger](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/adaptive-run-ledger.json.gz) and the rerun instructions below let readers check the evidence.

The governed loop closed; the scientific question remains open. This experiment does not establish that the improver itself improved. **RSI remains experimental; AGI is not established.** This index separates CAIN's experiments, external audit verdicts, and the evidence still needed for a stronger scientific claim.

| Start here | Evidence |
| --- | --- |
| Investors | [Business case](BUSINESS_CASE.md), [milestones](MILESTONES.md), [latest external audit](AUDIT_SCAN_12.md) |
| Researchers | [Governed run artifacts](https://github.com/cainstudio/cain-42-rsi-x/tree/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver), [rerun and replay instructions](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/REPRODUCIBILITY.md) |
| Scientists | [Exploratory methods, controls and limitations](https://github.com/cainstudio/cain-42-rsi-x/blob/b682aa643a3ceca71f7c821ca2590ffa21eaabc6/evidence/rsix/stage20/stage20.33-meta-learning/README.md), [computed results](https://github.com/cainstudio/cain-42-rsi-x/blob/b682aa643a3ceca71f7c821ca2590ffa21eaabc6/evidence/rsix/stage20/stage20.33-meta-learning/RESULTS.txt) |

## What ran

In the [governed solver run](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/STAGE20_33_FINAL_REPORT.md), CAIN reports five generations, 16 signed approvals, three solver adoptions, and two solver candidates refused. Synthetic-task score moved from **0.692 to 0.915**. The artifacts cover proposal, exam, decision, and inheritance. The approver and witness ran on the same machine; the approvals were not independent. Scrambled knowledge helped as much as learned knowledge; this run did not show an improvement in the improver itself.

In the separately pinned **exploratory meta-learning campaign**, CAIN reports an equal-compute gain on held-out synthetic task families of **+0.0146** (95% interval **+0.0104 to +0.0187**, five lineages). The original improver with twice the compute scored higher. Learned improvers were not shown to find better future improvers than blind proposals, and the six-generation recursive comparison against a fixed improver was small (**+0.0040**, interval **+0.0001 to +0.0080**). These runs were performed by CAIN, not independent replicators.

## How to check the evidence

1. Use the pinned commits above, not the mutable branch heads. The source PRs ([solver run](https://github.com/cainstudio/cain-42-rsi-x/pull/11), [meta-learning](https://github.com/cainstudio/cain-42-rsi-x/pull/12)) provide change history and CI, not audit coverage.
2. Compare the published files against the SHA-256 manifests in the evidence folders; then follow the rerun instructions. Replaying stored results and independently reproducing the scientific claim are different checks.
3. For a confirmatory replication, preregister a primary metric and decision threshold, use new task families, match compute, and compare recursive inheritance against fixed-improver, blind-proposal, and scrambled-knowledge controls. Publish raw rows, conflicts, and negative results.

## External audit boundary

[Scan 12](AUDIT_SCAN_12.md) certified **C1 reproducibility** for its pinned public commits. **C2 evidence and release integrity, C3 public library security, and Overall were not certified.** Four certificate signatures verified against the supplied auditor key; the full archive was not verified. The [machine-readable record](CERTIFICATION_SCAN_12.json) keeps that distinction explicit.

Neither Stage 20.33 campaign above inherits those verdicts. S1 (private engines), S2 (withheld bundles), and S3 (independent scientific replication) are **NOT TESTED (NOT SUBMITTED)**. Independent scientific replications: **0**.
