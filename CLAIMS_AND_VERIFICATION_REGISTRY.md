# CAIN-42 Claims and Verification Registry (prepared 2026-12-25)

Labels (used exactly as defined): DOCUMENTED | LOCALLY_REPRODUCED | CI_VERIFIED | INDEPENDENTLY_REPRODUCED | EXTERNALLY_CERTIFIED. Never promote a label without evidence.

| Claim / Item | Required public status | Current evidence label | Evidence / note |
|---|---|---|---|
| AGI | NOT_ESTABLISHED | DOCUMENTED | No evidence supports AGI; all scans/reports state NOT ESTABLISHED. |
| Sustained compounding RSI | NOT_ESTABLISHED | DOCUMENTED | Scan 13: recursion null replicated; recursive-vs-random not replicated. |
| RSI experimental capability | EXPERIMENTAL | DOCUMENTED; partially LOCALLY_REPRODUCED (Scan 13 fresh runs by auditor) | Governed loop + first-order solver gains reproduced; not sustained compounding RSI. |
| Level E | NOT_ESTABLISHED | DOCUMENTED | No evidence. |
| Independent external scientific replications | 0 | DOCUMENTED | Scan 13 is independent re-run on CAIN code/tasks, not independent scientific replication on independently authored tasks. |
| Architecture approval (V3.2) | NOT_MET | DOCUMENTED | V3.2 gate BLOCKED_PENDING_APPROVAL (0/14 decisions, 0 D-012 sigs). |
| Implementation verification (V3.2 as approved architecture) | NOT_MET | DOCUMENTED | Normative V3.2 drafting/production implementation not authorized. |
| Security certification (overall public release) | NOT_MET | EXTERNALLY_CERTIFIED (negative) | Scan 10/12: C3 NOT CERTIFIED, Overall NOT CERTIFIED. |
| Production readiness | NOT_MET | DOCUMENTED | 15 operational security gaps unresolved; gate blocked. |
| Scan 10 C1 reproducibility (audited commit scope) | CERTIFIED (scoped) | EXTERNALLY_CERTIFIED | Grokbot Scan 10, 24 Dec 2026, commit `e49e58dd679c0f1297c8a4c00f3d167e4bae0f54`. |
| Scan 10 C2 evidence & release integrity (scoped) | CERTIFIED (scoped) | EXTERNALLY_CERTIFIED | Same Scan 10 scope. |
| Scan 10 C3 library security | NOT CERTIFIED | EXTERNALLY_CERTIFIED (negative) | 125 open prompt-firewall cases in `cain42-prompt-firewall-core` v0.5.5; no Scan 11 authorized by owner. |
| Scan 10 Overall release | NOT CERTIFIED | EXTERNALLY_CERTIFIED (negative) | Scoped to audited commit. |
| Scan 12 C1 | CERTIFIED | EXTERNALLY_CERTIFIED | Scan 12, 25 Dec 2026. |
| Scan 12 C2 / C3 / Overall | NOT CERTIFIED | EXTERNALLY_CERTIFIED (negative) | Scan 12 stands. |
| Scan 13 R1–R5 (RSI replication/governance) | QUALIFIED (not C1/C2/C3 cert) | DOCUMENTED (auditor-signed package) | Archive SHA-256 `7b7c7833...c225`; public key SHA-256 `331a9d1a...b162`. |
| V3.2 continuation package manifest (13 deliverables) | N/A | LOCALLY_REPRODUCED | `V32_FINAL_SHA256_MANIFEST.txt`: 12/12 OK on this host (2026-12-25). |
| V3.2 architecture-review manifest | N/A | LOCALLY_REPRODUCED | `V32_ARCHITECTURE_REVIEW_SHA256_MANIFEST.txt`: 30/30 OK on this host. |
| "44/45 public-package integrity result; discrepancy involving verification_report.json" | preserve as reported | DOCUMENTED (not re-verified here) | Known record referenced by release instruction; original discrepancy must be preserved, not silently repaired. |
| Universal/comprehensive RSI governance | NOT_ESTABLISHED | DOCUMENTED | Scan 13 Claim 8 NOT ESTABLISHED; scope/boundaries/independent verification not met. |

**Claims of 26 December 2026,** each with commit, command, result and limits: [Mission 006 registry](evidence/mission-006-grsi-evolution/manifests/PUBLIC_CLAIM_REGISTRY.md).
