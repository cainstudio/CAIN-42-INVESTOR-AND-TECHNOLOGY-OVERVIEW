# Public Verification Guide (CAIN-42)

Purpose: let a skeptical technical reviewer verify public evidence without trusting marketing claims. Use exact labels: DOCUMENTED / LOCALLY_REPRODUCED / CI_VERIFIED / INDEPENDENTLY_REPRODUCED / EXTERNALLY_CERTIFIED.

## 1) Identify exact audited scope
- Scan 10 (EXTERNALLY_CERTIFIED, scoped): repo `cainstudio/cain-42-rsi-x`, commit `e49e58dd679c0f1297c8a4c00f3d167e4bae0f54` (C1/C2 CERTIFIED; C3/Overall NOT CERTIFIED).
- Scan 12 stands (C1 CERTIFIED; C2/C3/Overall NOT CERTIFIED). Scan 13 is an RSI replication/governance audit (R1–R5 QUALIFIED), not a C1/C2/C3 certification scan.

## 2) Download public evidence
```bash
git clone https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW.git
cd CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW
git rev-parse HEAD
```

## 3) Verify Scan 13 file hashes (local integrity)
```bash
cd scan13
sha256sum -c LOCAL_EVIDENCE_MANIFEST.sha256
# Expected: each listed file OK. This is local integrity of files in this folder, not the auditor's signed archive manifest.
```

## 4) Verify auditor signatures (when verifying the original signed archive/files)
The `.sig` files are auditor-provided detached Ed25519 signatures (base64). Verify against the exact original archive/file bytes named by the auditor.
```bash
# Example (requires openssl and the original signed file bytes):
# base64 -d SCAN_13_FORENSIC_AUDIT_REPORT.md.sig > /tmp/report.sig.bin
# openssl pkeyutl -verify -pubin -inkey auditor_ed25519_public.pem -rawin -in SCAN_13_FORENSIC_AUDIT_REPORT.md -sigfile /tmp/report.sig.bin
# Expected: Signature Verified Successfully
```
Public key SHA-256: `331a9d1ad3de9f078423e60d7d402c255e12e2742a371f55df7e45995527b162`. Archive SHA-256: `7b7c7833de18260bd5a7083109eee98c2e6e0f0db06a5997a0c42de52234c225`.

## 5) Reproduce RSI-X (scoped)
For RSI-X reproduction, use the exact audited/target commits and follow the repo's own REPRODUCIBILITY/README instructions. Do not treat a rerun on CAIN's synthetic tasks as independent scientific replication.
```bash
git clone https://github.com/cainstudio/cain-42-rsi-x.git
cd cain-42-rsi-x
git checkout e49e58dd679c0f1297c8a4c00f3d167e4bae0f54   # Scan 10 anchor (example)
# then run the project-documented tests/verification commands for that commit
```

## 6) Inspect failures/limits
- Scan 13 report: `scan13/SCAN_13_FORENSIC_AUDIT_REPORT.md`
- Remediation register: `scan13/REMEDIATION_AND_CORRECTION_REGISTER.md` (S13-F01..F16)
- Scan 14 acceptance thresholds: `SCAN_14_PREP.md`

## 7) What NOT to conclude
- A local rerun is not independent external replication.
- C1/C2 reproducibility/evidence-integrity certification is not C3 security certification.
- A passing docs/manifest check is not governance enforcement or scientific RSI proof.
- AGI/RSI/Level E/universal governance remain NOT ESTABLISHED unless new qualifying evidence is published.

## Mission 006
Commands to check the files and recompute the statistics are in the [package](evidence/mission-006-grsi-evolution/README.md#check-it-yourself).
