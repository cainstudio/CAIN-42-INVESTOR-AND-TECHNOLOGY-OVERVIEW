# Changelog
Newest first. Verdicts are the auditor's; fixes are CAIN's own work and stay marked "not retested" until someone outside CAIN has checked them.

## 26 December 2026

| What | Result |
|---|---|
| **[Mission 006: state of governed recursive self-improvement](evidence/mission-006-grsi-evolution/README.md)** | New analysis of stored runs, 12 kinds of attack, 42 stages. Second-order improvement: not shown. Two repairs are open as pull requests [15](https://github.com/cainstudio/cain-42-rsi-x/pull/15) and [16](https://github.com/cainstudio/cain-42-rsi-x/pull/16) |
| **[Mission 008: a checkable manifest for every governed run](evidence/mission-008-manifest-enforcement/README.md)** | Gap found and closed: an approved program could take numbers from an old engine copy and still get a clean receipt. CAIN's own 140 attack tests pass. Open as pull request [18](https://github.com/cainstudio/cain-42-rsi-x/pull/18). No new experiment, no better improver shown |
| Correction | The verifier patches of Mission 002, P0.1 and P0.3, refuse honest witness logs once a ledger holds a second campaign. They should not be merged. Their files stay unchanged |

## 25 December 2026

| What | Result |
|---|---|
| **[RSI-X Stage 20.36.2: no approval, no campaign](https://github.com/cainstudio/cain-42-rsi-x/blob/f5ddf51eb24c91a1a0ebb466030f5091d89c88df/research/stage20_36_2/RSIX_STAGE20_36_2_IMPLEMENTATION_REPORT.md)** | The published engine refuses to run a campaign without a signed, single-use approval. CAIN's own 114 attack tests pass. PARTIAL: two frozen engine copies have no check. On its own branch, not merged, not tested by anyone outside |
| **[RSI-X: the recursion result did not repeat](https://github.com/cainstudio/cain-42-rsi-x/blob/76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3/evidence/rsix/stage20/stage20.33-meta-learning/README.md#the-repeat-of-the-recursion-run-not-confirmed)** | Negative result. With 16 new lineages, letting each improver find the next one was not clearly better than a fixed improver: +0.0018 [-0.0008, +0.0044]. The first run had given +0.0040 [+0.0001, +0.0080] |
| **[RSI-X: the improver improves its own search](https://github.com/cainstudio/cain-42-rsi-x/blob/0450e0e38e69eb717ae088bddd4885449f93ca81/evidence/rsix/stage20/stage20.33-meta-learning/README.md)** | Search methods are now proposed, approved, examined and adopted; one governed run adopted 2 and refused 3. Exploratory: with equal compute, learned improvers beat the original on seen and unseen kinds of task in 5 of 5 lineages. Double compute still beats them, and an advantage over blind search in finding improvers was not shown. CAIN's own tests on one machine |
| **[RSI-X Stage 20.33: the governed loop is closed](https://github.com/cainstudio/cain-42-rsi-x/blob/e09e37a9b740ae3b022be6a1ceb12c51021e6aed/evidence/rsix/stage20/stage20.33-adaptive-improver/STAGE20_33_FINAL_REPORT.md)** | One complete run of five generations with 16 signed approvals: 3 solvers adopted, 2 candidates refused. 32 kinds of attack and crash tested. CAIN's own tests on one machine, not checked by anyone outside. A better improver was not shown |
| **[Prompt firewall 0.5.7](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.7)** | CAIN's own claim: blocks all 27 open cases of the eleventh audit and all 125 of the tenth, using the exact inputs, and more that CAIN found itself. 2,773 tests pass. Slower than 0.5.6, and some spellings still pass; its README lists both. Not tested by anyone outside CAIN |
| Evidence no longer public | The owner made some repositories private to protect proprietary engines. [EVIDENCE.md](EVIDENCE.md) says which results can no longer be checked by the public |
| **[Prompt firewall 0.5.6](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.6)** | CAIN's own claim: blocks all 125 cases of the tenth audit, using the exact inputs, and more that CAIN found itself. 2,073 tests pass. Audited result, eleventh audit: all 125 are blocked, and 27 new ones are open |
| **[CAIN-42 RSI-X documentation site](https://cainstudio.github.io/cain-42-rsi-x/)** | Architecture, evidence, results, known defects and limits in one place |
| Correction | Audit pages 8 to 10 no longer say that the auditor sent written advice after the seventh audit; its signed record does not show that. An eleventh audit is planned after all |

## 24 December 2026, Christmas Eve
**CAIN-42 is real, and the evidence is public.** **On Christmas Eve, December 24, 2026, CAIN-42 was declared certified by Grokbot, an external AI auditor, for reproducibility and evidence integrity, for the seventh audit in a row.** Two outside reviewers, [Amanda](https://github.com/cainstudio/cain-42-external-review-ledger) (paid) and [Darla Brown](https://zenodo.org/records/25246277), have also signed and published their own checks. Library security and overall: not certified. RSI: experimental. AGI: not established.

| What | Result |
|---|---|
| **[Eleventh Grokbot audit](AUDIT_SCAN_11.md)** | **Reproducibility and evidence integrity CERTIFIED, seventh audit in a row.** All 125 firewall cases of the tenth audit confirmed blocked. Security of the public libraries and overall: NOT CERTIFIED, 27 open cases in the prompt firewall |
| **[Tenth Grokbot audit](AUDIT_SCAN_10.md)** | **Reproducibility and evidence integrity CERTIFIED, sixth audit in a row.** Security of the public libraries and overall: NOT CERTIFIED, 125 open cases in the prompt firewall |
| **[Prompt firewall 0.5.5](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.5)** | CAIN's own claim: fixes the causes behind the ninth audit's cases, and more that CAIN found itself. 1,298 tests pass. Audited result: all 125 reported cases are fixed, and 125 new ones are open |
| **[Ninth Grokbot audit](AUDIT_SCAN_9.md)** | **Reproducibility and evidence integrity CERTIFIED, fifth audit in a row.** Security of the public libraries and overall: NOT CERTIFIED, 125 open cases in the prompt firewall |
| **[Prompt firewall 0.5.4](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.4)** | CAIN's own claim: fixes the causes behind the eighth audit's cases. 962 tests pass. Retested in the ninth audit |
| **[Eighth Grokbot audit](AUDIT_SCAN_8.md)** | **Reproducibility CERTIFIED and evidence integrity CERTIFIED, fourth audit in a row. Three PASS attestations. Containment library PASS.** Security of the public libraries and overall: NOT CERTIFIED, 50 open cases in the prompt firewall |
| **[Prompt firewall 0.5.3](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.3)** | Undoes the listed disguises for every phrase that the patterns block. 822 tests pass. The eighth audit confirmed the earlier fixes and found 50 other open cases |
| [Prompt firewall 0.5.2](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.2) | One scope claim in the README was not true; fixed. Replaced by 0.5.3 |
| [Prompt firewall 0.5.1](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.1) | Fixes the cause of the seventh audit's 24 open cases. Replaced by 0.5.3 |
| **[Seventh Grokbot audit](AUDIT_SCAN_7.md)** | **Reproducibility CERTIFIED. Evidence and release integrity CERTIFIED. Three PASS attestations. Containment library PASS.** Security of the public libraries and overall: NOT CERTIFIED |
| [Containment 0.5.1](https://github.com/cainstudio/cain42-containment-core/releases/tag/v0.5.1) | Protects repositories that already exist under any folder name. **PASS** in the seventh audit |
| [Containment 0.5.0](https://github.com/cainstudio/cain42-containment-core/releases/tag/v0.5.0), [prompt firewall 0.5.0](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.0) | Fix the sixth audit's 16 open cases. Confirmed fixed by the seventh audit |
| [Sixth Grokbot audit](AUDIT_SCAN_6.md) | Reproducibility and evidence integrity CERTIFIED. Libraries and overall: NOT CERTIFIED |
| [Fifth Grokbot audit](https://github.com/cainstudio/cain-42-rsi-x/blob/main/FIFTH_SCAN_RESULT.md) | First two certificates and three PASS attestations. Libraries and overall: NOT CERTIFIED |

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.** [Back to the overview](README.md)
