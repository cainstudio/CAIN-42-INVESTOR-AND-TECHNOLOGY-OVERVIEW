# 16. Public claims

Each claim with its limits. Commands and evidence files: `PUBLIC_CLAIM_REGISTRY.json`. No claim is INDEPENDENTLY_VERIFIED or INDEPENDENTLY_SCIENTIFICALLY_REPLICATED.

| | Claim | Category | Commit | Result | Limits | Publication |
|---|---|---|---|---|---|---|
| M6-01 | The first two RSI-X campaigns repeat byte for byte from a fresh clone. | LOCALLY_REPRODUCED | `e81a2d2f` | 4 of 4 PASS on work package 1, which leaves the campaign files unchanged | Same code and seeds. Commit e49e58dd was certified for reproducibility by Grokbot, an external AI auditor, on 24 December 2026 | PUBLISHED |
| M6-02 | A complete governed run of five generations is recorded, with signed approvals, three adoptions and two refusals. | LOCALLY_REPRODUCED | `e09e37a9` | ok: true, 53 events | One operator held all keys on one machine; synthetic tasks | PUBLISHED, NOT MERGED |
| M6-03 | A run in which search methods themselves were proposed, examined and adopted repeats exactly. | LOCALLY_REPRODUCED | `76a20dd5` | 720 exam searches repeated | Shows the mechanism, not a better improver | PUBLISHED, NOT MERGED |
| M6-04 | Improvers that learned over six generations beat the original improver with equal compute per task, exploratory. | LOCALLY_REPRODUCED | `76a20dd5` | +0.0182 [+0.0157, +0.0207], 16 lineages | Exploratory, synthetic. The compute for learning is not included in 'equal' | PUBLISHED, NOT MERGED |
| M6-05 | The original improver with twice the compute still beats the learned improvers. | LOCALLY_REPRODUCED | `76a20dd5` | -0.0029 [-0.0047, -0.0011] | Exploratory | PUBLISHED, NOT MERGED |
| M6-06 | An improver that improves itself is better than a fixed improver. | NOT_ESTABLISHED | `76a20dd5` | three runs together +0.0012 [-0.0022, +0.0045] | The three runs disagree (p 0.023) | NEGATIVE RESULT PUBLISHED |
| M6-07 | A learned improver is better than blind search at finding improvers. | NOT_ESTABLISHED | `76a20dd5` | +0.0012 [-0.0019, +0.0042] | 16 lineages are too few for gains near 0.0025 | NEGATIVE RESULT PUBLISHED |
| M6-08 | On its branch, the first RSI-X engine refuses to compute without a signed, single-use approval. | LOCALLY_TESTED | `96e356f2` | 120 passed | Not on main. Two frozen engine copies, code inside the process and the machine's user are not stopped | PULL REQUEST |
| M6-09 | The receipt verifier accepts honest witness logs and refuses reversed, repeated, gapped, altered and wrongly signed ones. | LOCALLY_TESTED | `96e356f2` | 2 passed; 5 of 5 removed checks noticed | A log cut at its end is noticed only with --witness-head | PULL REQUEST |
| M6-10 | An experiment script on the PR 12 line can be approved only with a key listed in the running commit. | LOCALLY_TESTED | `faca0ecb` | 38 passed | Whoever controls the machine can add a key in a local commit; receipts then name that unreviewed commit. run_rsix.py --approver production is not covered | PULL REQUEST |
| M6-11 | CAIN, MCPGate and ClawX control RSI-X from outside. | NOT_ESTABLISHED | `76a20dd5` | no such import | This is the intended design | DESIGN ONLY |
| M6-12 | CAIN-42 was certified by Grokbot, an external AI auditor, for reproducibility and evidence integrity on 24 December 2026, for the sixth audit in a row. | DOCUMENTED | `5df5756d` | CERTIFIED for the audited commits, e49e58dd in RSI-X | Library security and the overall release were not certified. In Scan 12 (25 December) reproducibility was certified and evidence integrity was not. No certificate covers Mission 006 | PUBLISHED |
| M6-13 | AGI | NOT_ESTABLISHED | `e369bc0a` | - | No evidence supports it | STATUS |
| M6-14 | Full RSI, second-order RSI, sustained compounding RSI and Level E | NOT_ESTABLISHED | `76a20dd5` | - | RSI: EXPERIMENTAL | STATUS |
| M6-15 | Independent scientific replications: 0 | DOCUMENTED | `e81a2d2f` | 0 | Scan 13 reran CAIN's code at CAIN's request; that is not a replication | STATUS |
| M6-16 | Approval, execution, checking and adoption are in the hands of different people. | NOT_ESTABLISHED | `96e356f2` | 0 approvers, 0 witnesses listed | Needs named people and separate machines | OPEN |

[Overview of this package](../README.md)
