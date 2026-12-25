# Public Evidence Release Manifest (prepared 2026-12-25)

## Publication destination (authoritative)
- Primary: `cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW` (public). Scan 13/14 evidence published there at commit `842569dbf7044846163bac33bec5d7d93703fc8e`.
- Secondary already-updated: `cainstudio/cain-42-agi-rsi-portal` commit `945c653`.
- No duplicate evidence repo created.

## Artifacts published to GitHub (this session)
| Artifact | Destination | Verification |
|---|---|---|
| `AUDIT_SCAN_13.md` | overview repo | DOCUMENTED (content matches supplied report) |
| `CERTIFICATION_SCAN_13.json` | overview repo | DOCUMENTED |
| `SCAN_14_PREP.md` | overview repo + scan13/ | DOCUMENTED |
| `scan13/SCAN_13_FORENSIC_AUDIT_REPORT.md` | overview repo | DOCUMENTED; auditor `.sig` provided |
| `scan13/ATTESTATION_R1..R5_*.txt` | overview repo | DOCUMENTED; auditor `.sig`s provided |
| `scan13/REMEDIATION_AND_CORRECTION_REGISTER.md` | overview repo | DOCUMENTED; auditor `.sig` provided |
| `scan13/SCAN_13_STATUS.json` | overview repo | DOCUMENTED |
| `scan13/auditor_ed25519_public.pem` | overview repo | SHA-256 `331a9d1a...b162` |
| `scan13/*.sig` | overview repo | Auditor-provided detached Ed25519 base64 signatures |
| `CERTIFICATION_SCAN_12.json` (consistency fix) | overview repo | LOCALLY edited for D3 consistency |
| `README.md` (status alignment) | overview repo | LOCALLY edited |
| portal `README.md` status alignment | portal repo | LOCALLY edited |

## Local-only prepared artifacts (not pushed)
| Artifact | Path | Verification |
|---|---|---|
| V3.2 continuation package (13 deliverables) | `/root/cain42-v3.2-continuation-2026-12-25T2042Z/` | LOCALLY_REPRODUCED manifest 12/12 OK |
| V3.2 architecture review package | `/root/cain42-v3.2-architecture-review/` | LOCALLY_REPRODUCED manifest 30/30 OK |
| Public release prep docs (this pack) | `/root/cain42_evidence/public_release/` | LOCALLY produced |
| Scan 13 local evidence copy | `/root/cain42_evidence/scan13/` | LOCALLY_REPRODUCED manifest OK after regen |
| Overview manifest fix (pending) | overview clone `scan13/LOCAL_EVIDENCE_MANIFEST.sha256` | LOCALLY fixed, not pushed |

## Not published / protected
No private keys, tokens, credentials, proprietary engine source (`cain/ksr81r`, `cain/meta_v3`, `cain/rsi42`), withheld Superorganism bundles, confidential customer data, or sensitive infrastructure details.
