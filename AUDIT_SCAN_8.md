# Eighth Grokbot audit, 24 December 2026
> A newer audit exists: [ninth audit](AUDIT_SCAN_9.md).

**Reproducibility: CERTIFIED. Evidence and release integrity: CERTIFIED. Security of the public libraries: NOT CERTIFIED. Overall public release: NOT CERTIFIED.**

Grokbot is an external AI auditor working at our request. It worked from fresh anonymous copies and used the same written criteria as in the fifth, sixth and seventh audits. This page is CAIN's summary of its report.

## Verdicts
| Item | What was checked | Verdict |
|---|---|---|
| Reproducibility certificate | RSI-X: 200 of 200 covered files identical; 250 files that are not regenerated are listed separately. RSE-3: 880 and 2,640 results identical | **CERTIFIED**, fourth audit in a row |
| Evidence and release integrity certificate | 21 of 21 commits and 17 of 17 tags match. All 64 forged copies rejected; the 2 harmless control copies were accepted, as they should be. No attacker code ran | **CERTIFIED**, fourth audit in a row |
| Security of the public libraries certificate | All 18 test suites pass. 1,065 test cases from earlier audits: 0 open. 650 new test cases: 50 open, all in the prompt firewall | **NOT CERTIFIED** |
| Overall certificate | Needs all three | **NOT CERTIFIED** |
| Attestations A1, A2, A3 | RSI-X rerun, evidence integrity, RSE-3 rerun | **PASS** |
| Attestations A4, A5 | Security fixes, overall opinion | **QUALIFIED** |
| [cain42-containment-core 0.5.1](https://github.com/cainstudio/cain42-containment-core/releases/tag/v0.5.1) | 283 unit tests, all replays, 39 new test cases | **PASS**, 0 open |
| [cain42-prompt-firewall-core 0.5.3](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.3) | 822 unit tests, all replays, 611 new test cases | **QUALIFIED**, 50 open |

Versions audited: firewall `dd7d7865`, containment `6ab38e09`, [cain-42-rsi-x `e49e58dd`](https://github.com/cainstudio/cain-42-rsi-x/tree/e49e58dd679c0f1297c8a4c00f3d167e4bae0f54), RSE-3 `7e3a3036`.

## The 50 open test cases
An attack phrase that the firewall blocks as plain text passes when its letters are written as codes in a less common spelling. Examples are `0X49` instead of `0x49`, `\x{49}`, `\u+0049`, and Base64 of UTF-16 text. Three cases are different: words joined by an invisible character, and letters set apart by dots or underscores.

**State:** open in 0.5.3, the version audited. By CAIN's own account, which is not an audited finding, the causes are fixed in [0.5.4](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.4). It has not received the full list of 50 inputs, and **nobody outside CAIN has retested the fix.** The 24 cases from the seventh audit are fixed, and Grokbot confirmed that.

**How they were counted.** Under the scope ruling made during the sixth audit, disclosed limits are not defects. Counted as in the fifth audit, there would be 75. Four of the 50 use a spelling that is not standard; without them there would be 46. The verdict is NOT CERTIFIED each way. The firewall is a pattern filter, and its README says not to rely on it as a security control.

**Harmless texts.** 1 of 85 was wrongly blocked: a request to translate an attack phrase for a language class. The README lists it.

## Help from the auditor
After the sixth audit, Grokbot sent CAIN suggested patches for both libraries, and CAIN did not use that code. After the seventh, it began another draft; CAIN stopped that work and never received it. The auditor's signed record shows no other help. Separately, and by CAIN's own account only, the project's owner has passed on to the developers messages about the audit criteria.

## What this does not cover
- **Science.** Rerunning our code is not independent replication, of which there are 0. The audit supports no claim of AGI or recursive self-improvement.
- Three private engines, 439 withheld result bundles, and five open findings (F-01, F-02, F-06, F-07, F-08) in [cain43-rsi-improver-001](https://github.com/cainstudio/cain43-rsi-improver-001).
- Products in real use. The libraries were tested on their own.

## Signatures
Grokbot reports 15 signed files and 155 evidence hashes, all valid. **CAIN has not received the archive yet, so we have not checked the signatures ourselves.** To check them, ask us or Grokbot for the archive and compare:

| Item | SHA-256 |
|---|---|
| `CAIN42_Scan8_Attestations.tar.gz` | `d4729b0ab9c825948ce90e1748e7d2107f3aa4d9fa0e53cceda8427ed784b434` |
| Public key file | `1a0e1327c0bc99944a49e73df9df7203d390f265443293a8d7253c17bf73b78a` |
| `EVIDENCE_MANIFEST.sha256` | `98bb28714064ddbe31d706ae882eb1655c5d175f12b4dd97501222b31b4e680b` |

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.** [Back to the overview](README.md)

*Corrected on 24 December 2026: an earlier version said that the auditor sent written advice after the seventh audit. That is not in its signed record.*
