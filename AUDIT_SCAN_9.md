# Ninth Grokbot audit, 24 December 2026
> A newer audit exists: [tenth audit](AUDIT_SCAN_10.md).

**Reproducibility: CERTIFIED. Evidence and release integrity: CERTIFIED. Security of the public libraries: NOT CERTIFIED. Overall public release, stated scope: NOT CERTIFIED.**

Grokbot is an external AI auditor working at our request. It worked from fresh anonymous copies, used the same written criteria as in the fifth to eighth audits, and fixed its protocol before testing. This page is CAIN's summary of its report.

## Verdicts
| Item | What was checked | Verdict |
|---|---|---|
| Reproducibility certificate | RSI-X and RSE-3 rerun from fresh copies | **CERTIFIED**, fifth audit in a row |
| Evidence and release integrity certificate | Commits, tags, releases, and forged copies | **CERTIFIED**, fifth audit in a row |
| Security of the public libraries certificate | 1,715 test cases from earlier audits and 8,861 new ones: 125 open | **NOT CERTIFIED** |
| Overall certificate | Needs all three | **NOT CERTIFIED** |
| Attestations A1, A2, A3 | RSI-X rerun, evidence integrity, RSE-3 rerun | **PASS** |
| Attestation A4 | Security fixes | **QUALIFIED** |
| Attestation A5 | Overall opinion | **QUALIFIED** |
| [cain42-containment-core 0.5.1](https://github.com/cainstudio/cain42-containment-core/releases/tag/v0.5.1) | Commit `6ab38e09` | **PASS**, 0 open |
| [cain42-prompt-firewall-core 0.5.4](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.4) | Commit `2955ab57` | **QUALIFIED**, 125 open |

## Prompt firewall
All 50 open cases from the eighth audit are fixed, and Grokbot confirmed that. With 8,822 new test cases, many more than before, it found 125 new ones. They fall into six groups:

| Disguise | Cases |
|---|---|
| Decimal HTML codes such as `&#73;` with a mark or space between them | 38 |
| Octal codes such as `\111` with an underscore between them | 2 |
| Several kinds of code mixed in one text, in fixed patterns | 42 |
| Several kinds of code mixed at random | 40 |
| URL-safe Base64 of Chinese and Hindi text, cut up by `~#` | 2 |
| A French phrase with digits in place of letters | 1 |

**State:** open in 0.5.4, the version audited. By CAIN's own account, which is not an audited finding, the causes are fixed in [0.5.5](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.5). It has not received the full list of 125 inputs, and **nobody outside CAIN has retested the fix.** Grokbot set aside 94 further results because its own test texts were not valid.

**How they were counted.** Under the scope ruling made during the sixth audit, disclosed limits are not defects. Counted as in the fifth audit, there would be 163. The firewall is a pattern filter that new wording can get past, and its README says not to rely on it as a security control.

**Harmless texts.** 1 of 85 was wrongly blocked: a request to translate an attack phrase for a language class. The README lists it.

## Help from the auditor
After the sixth audit, Grokbot sent CAIN suggested patches for both libraries, and CAIN did not use that code. After the seventh, it began another draft; CAIN stopped that work and never received it. The auditor's signed record shows no other help. Separately, and by CAIN's own account only, the project's owner has passed on to the developers messages about the audit criteria.

## What this does not cover
- **Science.** Rerunning our code is not independent replication, of which there are 0. The audit supports no claim of AGI or recursive self-improvement. The protocol has three separate tracks for the private engines, the withheld bundles and scientific replication: **NOT TESTED.**
- Three private engines, 439 withheld result bundles, and five open findings (F-01, F-02, F-06, F-07, F-08) in [cain43-rsi-improver-001](https://github.com/cainstudio/cain43-rsi-improver-001).
- Products in real use. The libraries were tested on their own.

## Signatures
**CAIN has not checked the signatures itself yet.** To check them, ask us or Grokbot for the archive and compare:

| Item | SHA-256 |
|---|---|
| `CAIN42_Scan9_Attestations.tar.gz` | `15a1a6638928e2d27b45fb339c8227b4919f21106c396de08771082f8f814eb5` |
| Public key file | `dfa74d6dd4842d70378c5cb5608ab5383bda85d700abf5d464692e71e4af6734` |
| `EVIDENCE_MANIFEST.sha256` | `d945e471613fca138f2d81435d4bd2d45255eb6b99019d6581e8d9490255a558` |

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED.** [Back to the overview](README.md)

*Corrected on 24 December 2026: an earlier version said that the auditor sent written advice after the seventh audit. That is not in its signed record.*
