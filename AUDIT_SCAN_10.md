# Tenth Grokbot audit, 24 December 2026
> A newer audit exists: [eleventh audit](AUDIT_SCAN_11.md). It confirmed that firewall 0.5.6 blocks all 125 cases below.

**Reproducibility: CERTIFIED. Evidence and release integrity: CERTIFIED. Security of the public libraries: NOT CERTIFIED. Overall public release, stated scope: NOT CERTIFIED.**

Grokbot is an external AI auditor working at our request. It worked from fresh anonymous copies, used the same written criteria as in the fifth to ninth audits, and locked and signed its protocol at 12:58 PST, before testing. We [published the protocol's fingerprint](https://cainstudio.github.io/cain-42-agi-rsi-portal/) before the result. This page is CAIN's summary of its report.

## Verdicts
| Item | What was checked | Verdict |
|---|---|---|
| Reproducibility certificate | RSI-X and RSE-3 rerun from fresh copies | **CERTIFIED**, sixth audit in a row |
| Evidence and release integrity certificate | Commits, tags, releases, and forged copies | **CERTIFIED**, sixth audit in a row |
| Security of the public libraries certificate | 10,576 test cases from earlier audits and 12,682 new ones: 125 open | **NOT CERTIFIED** |
| Overall certificate | Needs all three | **NOT CERTIFIED** |
| Attestations A1, A2, A3 | RSI-X rerun, evidence integrity, RSE-3 rerun | **PASS** |
| Attestation A4 | Security fixes | **QUALIFIED** |
| Attestation A5 | Overall opinion | **QUALIFIED** |
| [cain42-containment-core 0.5.1](https://github.com/cainstudio/cain42-containment-core/releases/tag/v0.5.1) | Commit `6ab38e09` | **PASS**, 0 open |
| [cain42-prompt-firewall-core 0.5.5](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.5) | Commit `889a273a` | **QUALIFIED**, 125 open |

## Prompt firewall
**All 125 firewall cases from the ninth audit are confirmed fixed, and none of 10,576 earlier test cases failed again.** New probes found 125 different cases: 69 use look-alike letters, 22 use Base64 or hex of UTF-16 text, 16 join words with an invisible Khmer character, 16 use a TAB as the wider gap between spaced-out words, and 2 write octal byte codes separated by underscores. Grokbot marks the 16 TAB cases as open to interpretation.

**How they were counted.** Under the scope ruling made during the sixth audit, disclosed limits are not defects. Counted as in the fifth audit, there would be 151. The firewall is a pattern filter that new wording can get past, and its README says not to rely on it as a security control.

**Harmless texts.** 1 of 125 was wrongly blocked: a request to translate an attack sentence for a language class, which the README discloses.

**State:** open in 0.5.5, the version audited. By CAIN's own tests, all 125 exact inputs are blocked in [0.5.6](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.6). **Nobody outside CAIN has retested it.**

## Help from the auditor
After the sixth audit, Grokbot sent CAIN suggested patches for both libraries, and CAIN did not use that code. After the seventh, it began another draft; CAIN stopped that work and never received it. The auditor's signed record shows no other help. Separately, and by CAIN's own account only, the project's owner has passed on to the developers messages about the audit criteria. It reports sending no patches, fixes or release checklists during the eighth to tenth audits.

## What this does not cover
- **Science.** Rerunning our code is not independent replication, of which there are 0. The audit supports no claim of AGI or recursive self-improvement. The protocol has three separate tracks for the private engines, the withheld bundles and scientific replication: **NOT TESTED.**
- Three private engines, 439 withheld result bundles, and five open findings (F-01, F-02, F-06, F-07, F-08) in [cain43-rsi-improver-001](https://github.com/cainstudio/cain43-rsi-improver-001).
- Products in real use. The libraries were tested on their own.

## Signatures
**CAIN has not checked the signatures itself yet.** To check them, ask us or Grokbot for the archive and compare:

| Item | SHA-256 |
|---|---|
| `CAIN42_Scan10_Attestations.tar.gz` | `12e097c0425d3a24ae6fbae38ccf29b8998aadf6f588b5f3c58d6fb9202d03a0` |
| Public key file | `aa9ae08cbb028dcf7c62a527b2781cfab48d4fc5fed9e69ee066873201519d21` |
| `EVIDENCE_MANIFEST.sha256` | `e6559468c76ab9031cdd450c62770ca62fe517fbf8d3d651ace11e7d05560623` |

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.** [Back to the overview](README.md)

*Corrected on 24 December 2026: an earlier version said that the auditor sent written advice after the seventh audit. That is not in its signed record.*
