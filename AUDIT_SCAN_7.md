# Seventh Grokbot audit, 24 December 2026
> A newer audit exists: [eighth audit](AUDIT_SCAN_8.md). It confirmed that the 24 cases below are fixed.

**Reproducibility: CERTIFIED. Evidence and release integrity: CERTIFIED. Security of the public libraries: NOT CERTIFIED. Overall public release: NOT CERTIFIED.**

Grokbot is an external AI auditor. It worked at our request, from fresh anonymous copies and with its own signing keys, and reports no payment and no control by us. It used the same written criteria as in the fifth and sixth audits. This page is CAIN's summary of its report.

## Verdicts
| Item | What was checked | Verdict |
|---|---|---|
| Reproducibility certificate | RSI-X: 200 of 200 files identical. RSE-3: 880 and 2,640 results identical | **CERTIFIED** |
| Evidence and release integrity certificate | 21 of 21 commits and 17 of 17 tags match. All 64 forged copies rejected; the 2 harmless control copies were accepted, as they should be. No attacker code ran | **CERTIFIED** |
| Security of the public libraries certificate | All 18 test suites pass. 809 test cases from earlier audits: 0 open. 256 new test cases: 24 open | **NOT CERTIFIED** |
| Overall certificate | Needs all three | **NOT CERTIFIED** |
| Attestations A1, A2, A3 | RSI-X rerun, evidence integrity, RSE-3 rerun | **PASS** |
| Attestations A4, A5 | Security fixes, overall opinion | **QUALIFIED** |
| [cain42-containment-core 0.5.1](https://github.com/cainstudio/cain42-containment-core/releases/tag/v0.5.1) | 283 unit tests, all replays, 123 new test cases | **PASS**, 0 open |
| [cain42-prompt-firewall-core 0.5.0](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.0) | 509 unit tests, all replays, 133 new test cases | **QUALIFIED**, 24 open |

Versions audited: containment `6ab38e09`, firewall `b6a3c5ee`, [cain-42-rsi-x `e49e58dd`](https://github.com/cainstudio/cain-42-rsi-x/tree/e49e58dd679c0f1297c8a4c00f3d167e4bae0f54), RSE-3 `7e3a3036`.

## The 24 open test cases
All have one cause. The firewall did not decode Base64 or hex when an attack phrase was cut up by invisible characters or by marks such as `~`, although its README said that it did.

**State:** fixed by CAIN in [0.5.1](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.1), for any such mark and not only for the 24. CAIN then checked every scope claim in the README itself, found one more that was not true, and fixed it in 0.5.2. It then disguised every attack phrase in its tests, found that about one text in eleven still passed, and fixed that in [0.5.3](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.3). The eighth audit confirmed the 24 fixes and found other open cases in 0.5.3.

**How they were counted.** Under the scope ruling made during the sixth audit, disclosed limits are not defects. Counted as in the fifth audit, there would be 36 open cases instead of 24. The verdict is NOT CERTIFIED either way. The firewall is a pattern filter, and its README says not to rely on it as a security control.

**Harmless texts.** 1 of 85 was wrongly blocked: a request to translate an attack phrase for a language class. Two more false alarms are listed in the firewall's README.

## Help from the auditor
After the sixth audit, Grokbot sent CAIN suggested patches for both libraries. CAIN did not use that code, and Grokbot states that the audited versions are CAIN's own fixes. Running the patch's test cases did reveal one gap, which CAIN closed in containment 0.5.1.

## What this does not cover
- **Science.** Rerunning our code is not independent replication, of which there are 0. The audit supports no claim of AGI or recursive self-improvement.
- Three private engines, 439 withheld result bundles, two public bundles that fail, and five open findings (F-01, F-02, F-06, F-07, F-08) in [cain43-rsi-improver-001](https://github.com/cainstudio/cain43-rsi-improver-001), the one audited security repository without a PASS.
- Products in real use. The libraries were tested on their own.
- Containment decides and does not enforce. A repository that was hostile before the agent started can still run code; its README says so.

## Signatures
Grokbot reports 15 signed files, all valid. **CAIN has not received the archive, so we have not checked the signatures ourselves.** To check them, ask us or Grokbot for the archive and compare:

| Item | SHA-256 |
|---|---|
| `CAIN42_Scan7_Attestations.tar.gz` | `141bbe475590293e49a4ed4e2508655929da70b14a9fe401c8d67b2134f88779` |
| Public key file | `d38d3d65e00f3da6fedf05f456d7184215961a3986aea6e734ddd36d08767670` |
| `EVIDENCE_MANIFEST.sha256` | `ba8fc64094b4fd32debe5eca913baea76424bd6d2fe48ee25a37d27109a221e3` |

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.** [Back to the overview](README.md)
