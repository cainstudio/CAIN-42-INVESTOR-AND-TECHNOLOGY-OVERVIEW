# Audit Scan 13 (Grokbot, 25 Dec 2026) — RSI-X replication & governance audit

**Type:** Independent RSI-X replication and governance audit (not a C1/C2/C3/Overall certification scan).  
**Auditor:** Grokbot, an external AI auditor (commissioned by the CAIN-42 owner; disclosed).  
**Machine:** grok-bot-vm-483018192 (Linux, 8 vCPU, Python 3.13.5).  
**Protocol (signed before testing):** `RSI_REPLICATION_PROTOCOL.txt` SHA-256 `a54918db85fa7d49a24ce36f96dc32a3afc25fc93b7cd353a91bc159063ac5b7`.

## Verdicts (R1–R5): all QUALIFIED

| Attestation | Target | Verdict |
|---|---|---|
| R1 | PR #11 `e09e37a9` governed loop | QUALIFIED |
| R2 | PR #12 `76a20dd5` meta-learning + recursion repeat | QUALIFIED |
| R3 | PR #13 `c2414c1d` start gate (PARTIAL) | QUALIFIED |
| R4 | PR #14 `294986a5` standard + verifier | QUALIFIED |
| R5 | Public claims and overall RSI | QUALIFIED |

## 8-claim summary

| Claim | Verdict |
|---|---|
| 1. Governed RSI architecture | QUALIFIED PASS |
| 2. Authorization enforced before execution | PARTIAL |
| 3. Evidence independently verifiable | QUALIFIED PASS |
| 4. Adoption requires separate authorization | PARTIAL |
| 5. Governor protected against unauthorized modification | PARTIAL |
| 6. External RSI integrated under enforceable governance | NOT ESTABLISHED |
| 7. Scientific recursive self-improvement | NOT ESTABLISHED |
| 8. Governs all known RSI loops | NOT ESTABLISHED |

## Replication highlights
- Fresh governed runs improved: **40/40** (mean gain +0.2564, sd 0.0224).
- PR #12 recursion repeat (fresh): recursive − fixed **-0.0023** [-0.0057, +0.0012] (null replicates).
- PR #12 recursive − random proposals (fresh): **+0.0025** [-0.0014, +0.0065] (does not replicate the positive control).
- New blind spot: PR #14 receipt verifier accepts reordered/duplicated witness logs (S13-F01).

## What this does NOT change
- This is **not** a C1/C2/C3/Overall certification scan. **Scan 12 stands** (C1 CERTIFIED; C2, C3, Overall NOT CERTIFIED).
- S1, S2, S3: **NOT TESTED (NOT SUBMITTED)**.
- Withheld engines (`cain/ksr81r`, `cain/meta_v3`, `cain/rsi42`, 439 Superorganism bundles): **NOT TESTED**.
- AGI: **NOT ESTABLISHED**. RSI: **EXPERIMENTAL**. Independent scientific replications: **0**. Universal governance enforcement: **NOT ESTABLISHED**.

## Evidence
- Full report: [`scan13/SCAN_13_FORENSIC_AUDIT_REPORT.md`](scan13/SCAN_13_FORENSIC_AUDIT_REPORT.md)
- Attestations: [`scan13/`](scan13/) (`ATTESTATION_R1`–`R5`, signed)
- Remediation register: [`scan13/REMEDIATION_AND_CORRECTION_REGISTER.md`](scan13/REMEDIATION_AND_CORRECTION_REGISTER.md)
- Machine-readable status: [`scan13/SCAN_13_STATUS.json`](scan13/SCAN_13_STATUS.json)
- Scan 14 prep: [`SCAN_14_PREP.md`](SCAN_14_PREP.md)

## Signature / archive
- Archive: `CAIN42_Scan13_GRSI_Forensic_Audit.tar.gz` (identical copy: `CAIN42_RSI_Replication_Attestations.tar.gz`)
- Archive SHA-256: `7b7c7833de18260bd5a7083109eee98c2e6e0f0db06a5997a0c42de52234c225`
- Public key (Ed25519) SHA-256: `331a9d1ad3de9f078423e60d7d402c255e12e2742a371f55df7e45995527b162`
- Public key: [`scan13/auditor_ed25519_public.pem`](scan13/auditor_ed25519_public.pem)

## Strongest defensible public description (Scan 13 §6.7)
> "CAIN-42 RSI-X is an experimental, cryptographically governed improvement loop. On its own synthetic tasks it produces reproducible first-order solver gains that replicated with fresh seeds in a commissioned third-party re-run; on an unmerged branch, campaigns start only with a signed single-use approval on every tested path, with disclosed gaps. Recursive self-improvement, independent approval, external-engine governance and universal RSI governance are not established."
