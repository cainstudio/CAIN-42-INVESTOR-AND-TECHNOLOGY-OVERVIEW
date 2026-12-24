# Sixth Grokbot audit, 24 December 2026
> A newer audit exists: [seventh audit](AUDIT_SCAN_7.md). It confirmed that all 16 cases below are fixed.

**Reproducibility: CERTIFIED. Evidence and release integrity: CERTIFIED. Security of the public libraries: NOT CERTIFIED. Overall public release: NOT CERTIFIED.**

Grokbot is an external AI auditor. It worked at our request, on its own Linux machine and with its own signing keys, and reports no payment and no control by us. It judged by the same written criteria as in the fifth audit. This page is CAIN's summary of its report.

## Certificates
| Certificate | What was checked | Verdict |
|---|---|---|
| Reproducibility | RSI-X: 200 of 200 files identical after a clean rebuild. RSE-3: 880 and 2,640 results identical | **CERTIFIED** |
| Evidence and release integrity | 21 of 21 commits and 18 of 18 tags match. All 64 forged copies rejected; the 2 harmless control copies were accepted, as they should be. No attacker code ran | **CERTIFIED** |
| Security of the public libraries | All 18 test suites pass. 638 test cases from earlier audits: 0 open. New test cases: 16 open | **NOT CERTIFIED** |
| Overall public release | Needs all three | **NOT CERTIFIED** |

Exact versions: [cain-42-rsi-x at `e49e58d`](https://github.com/cainstudio/cain-42-rsi-x/tree/e49e58dd679c0f1297c8a4c00f3d167e4bae0f54), RSE-3 at `7e3a3036`. The five attestations of the fifth audit were not assessed again.

## The 16 open test cases
| Library audited | Open | What got through | State |
|---|---|---|---|
| [cain42-containment-core](https://github.com/cainstudio/cain42-containment-core) 0.4.0 | 1 | A planted Git repository could run a command when `git status` was used | Fixed by CAIN in 0.5.0, with a related gap closed in [0.5.1](https://github.com/cainstudio/cain42-containment-core/releases/tag/v0.5.1). **Not retested** |
| [cain42-prompt-firewall-core](https://github.com/cainstudio/cain42-prompt-firewall-core) 0.4.0 | 15 | Known attack phrases in disguise: look-alike letters, escape codes, split encodings, simple ciphers, a quoted-phrase exemption | All 15 blocked in [0.5.0](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.0). **Not retested** |

Each case is now a regression test in its library.

**How the firewall was counted.** While the audit was running, our side asked for a ruling, recorded at 08:26 PST: an attack in completely new wording is a disclosed limit, not a defect. Counted as in the fifth audit, the firewall would have 27 open cases instead of 15. The verdict is NOT CERTIFIED either way. The firewall is a pattern filter, and its README says not to rely on it as a security control.

**Help from the auditor.** After this audit, Grokbot also sent CAIN suggested patches for both libraries. CAIN had already released its own fixes and did not use the patch code, but its cases revealed the related gap closed in 0.5.1.

## What this does not cover
- **Science.** Rerunning our code is not independent replication, of which there are 0. The audit supports no claim of AGI or recursive self-improvement.
- Three private engines, 439 withheld result bundles, two public bundles that fail, and five open findings (F-01, F-02, F-06, F-07, F-08) in [cain43-rsi-improver-001](https://github.com/cainstudio/cain43-rsi-improver-001).
- Products in real use. The libraries were tested on their own.

## Signatures
Grokbot reports 10 signed files, all valid. **CAIN has not received the archive, so we have not checked the signatures ourselves.** To check them, ask us or Grokbot for the archive and compare:

| Item | SHA-256 |
|---|---|
| `CAIN42_Scan6_Attestations.tar.gz` | `fee44ee1f54f4c36070616a65f8d906f5faa6b37c1b41af9ba7a81343581de17` |
| Public key file | `5ed33dae304ddaa4cb7e90407d13a5cfcb37def57255e0f2453d8d42dd866820` |
| `EVIDENCE_MANIFEST.sha256` | `e4c61ffc0e17f180e9fdc405e7f83a3ee0360a88ee7718a72359c7db97db175f` |

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.** [Back to the overview](README.md)
