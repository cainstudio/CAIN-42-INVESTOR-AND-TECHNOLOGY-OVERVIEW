# P09 P0.8 Integrity Reconciliation

## P0.8 (local)
- Path: `/root/cain42_evidence/m002_p0_8/` (10 files + SHA256SUMS)
- SHA256SUMS verification: all entries OK (`sha256sum -c SHA256SUMS.txt`, exit 0). Verified files include M002-P0.8-09_MISSION_EXECUTION_REPORT.md and artifacts/owner_decision_register.json (tail confirmed; full run OK).

## P0.7 (local)
- Path: `/root/cain42_evidence/m002_p0_7/` (12 files + SHA256SUMS)
- SHA256SUMS verification: all entries OK.

## Live GitHub (verified)
- Repo: `cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW`
- Branch: main | HEAD=origin/main=`d43926df5090e854f9acd42f07f090a855d615b4` | tree=`edb561ec0f5d656fd8bfae483f0aed38eb4d4301`
- Ancestry (recent): d43926d (P0.6) <- 4a2eeb4 (P0.5) <- eb65b41 (P0.4) <- 900db62 (P0.3) <- aec3628 (P0.2) <- c856ee5 (P0.1)

## Discrepancy preserved
- Published P0.5 (4a2eeb4) HA register: HA-01..HA-15. Local draft `/root/cain42_evidence/m002_p0_5/` contains HA-01..HA-16 variant (NOT published). No silent repair.

## Scans
- P0.7/P0.8 secret-pattern scan: 0 hits (local). No private identity evidence/credentials/keys/proprietary implementation details in proposed public artifacts.

Status: VERIFIED (integrity checks), LOCALLY_REPRODUCED (hash scans).
