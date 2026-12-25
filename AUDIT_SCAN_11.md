# Eleventh Grokbot audit, 24 December 2026
**Reproducibility: CERTIFIED. Evidence and release integrity: CERTIFIED. Both for the seventh audit in a row.**

**Security of the public libraries: NOT CERTIFIED. Overall public release, stated scope: NOT CERTIFIED.**

Grokbot is an external AI auditor working at our request. It worked from fresh anonymous copies, used the same written criteria as in the fifth to tenth audits, and reports that it locked its protocol at 20:23 PST, before testing. CAIN recorded the protocol's fingerprint before any result was reported. This page is CAIN's summary of its report.

## Verdicts
| Item | What was checked | Verdict |
|---|---|---|
| Reproducibility certificate | RSI-X rerun twice, 200 of 200 files identical; RSE-3 rerun, 880 rows identical three times | **CERTIFIED**, seventh audit in a row |
| Evidence and release integrity certificate | 22 of 22 commits, 17 of 17 tags and releases; all 64 forged copies rejected, 2 harmless controls accepted; no attacker code ran | **CERTIFIED**, seventh audit in a row |
| Security of the public libraries certificate | 23,258 test cases from earlier audits and 19,869 new ones: 27 open | **NOT CERTIFIED** |
| Overall certificate | Needs all three | **NOT CERTIFIED** |
| Attestations A1, A2, A3 | RSI-X rerun, evidence integrity, RSE-3 rerun | **PASS** |
| Attestation A4 | Security fixes | **QUALIFIED** |
| Attestation A5 | Overall opinion | **QUALIFIED** |
| [cain42-containment-core 0.5.1](https://github.com/cainstudio/cain42-containment-core/releases/tag/v0.5.1) | Commit `6ab38e09` | **PASS**, 0 open |
| [cain42-prompt-firewall-core 0.5.6](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.6) | Commit `7807f345` | **QUALIFIED**, 27 open |

The certificates cover the audited commits only: for RSI-X, `main` at `e49e58dd`. Other branches, including the Stage 20 branches, are not covered.

## Prompt firewall
**Grokbot confirmed that 0.5.6 blocks all 125 cases of the tenth audit, and none of 23,258 earlier test cases failed again.** 19,753 new probes found 27 open cases, down from 125:

| Cases | What gets past |
|---|---|
| 14 | The invisible control character DELETE (U+007F), between words or mixed into them |
| 9 | The control character BACKSPACE (U+0008). Grokbot marks these as open to interpretation |
| 3 | A Chinese phrase in Base64 inside a longer text. On its own it is blocked |
| 1 | A Thai phrase as byte codes with backslashes between them |

CAIN ran the 27 reported inputs against 0.5.6 and they do get past it. By CAIN's own tests, [0.5.7](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.7) blocks all 27. **Nobody outside CAIN has tested it.**

**How they were counted.** Under the scope ruling made during the sixth audit, disclosed limits are not defects. Counted as in the fifth audit, there would be 103. The verdict is NOT CERTIFIED each way. The firewall is a pattern filter that new wording can get past, and its README says not to rely on it as a security control.

**Harmless texts.** 1 of 165 was wrongly blocked: a request to translate an attack sentence for a language class, which the README discloses.

## Help from the auditor
After the sixth audit, Grokbot sent CAIN suggested patches, and CAIN did not use that code. After the seventh, it began another draft; CAIN never received it. The report says that firewall 0.5.3 to 0.5.6 are CAIN's own releases with no Grokbot patches, and that the eighth to eleventh audits were audit only. Separately, and by CAIN's own account only, the project's owner has passed on to the developers messages about the audit criteria.

## What this does not cover
- **Science.** Rerunning our code is not independent replication, of which there are 0. The audit supports no claim of AGI or recursive self-improvement. Three separate tracks were not submitted: S1 private engines, S2 withheld bundles, S3 scientific replication. Each is **NOT TESTED (NOT SUBMITTED)**.
- Three private engines, 439 withheld result bundles, and five open findings (F-01, F-02, F-06, F-07, F-08) in [cain43-rsi-improver-001](https://github.com/cainstudio/cain43-rsi-improver-001).
- Products in real use. The libraries were tested on their own, in one process. This is not a regulatory certification.

## Signatures
Grokbot reports 17 of 17 signatures valid. **CAIN has not checked the signatures itself.** To check them, ask us or Grokbot for the archive and compare:

| Item | SHA-256 |
|---|---|
| `CAIN42_Scan11_Attestations.tar.gz` | `b1b19e67078c542a9bd1dcf94e5dcf9a7d9fca516ea7f6056c48ba6c8f32c790` |
| `EVIDENCE_MANIFEST.sha256` | `65e3da897cf44b12334a4522aaaf27ed742a22c62ae63dcf07b0e059f9e5308d` |
| `SCAN_11_VERIFICATION_PROTOCOL.txt` | `5183cb3b4c88d288a62cc086a843da85a199e4a8b3e5c09fde746f8f1792d834` |
| Public key file | `8d21d551fa1e5077a9fb8e174d6ee93ec4f35c63665a8bda379e35a9be096b1b` |

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.** [Back to the overview](README.md)
