# Operational Security Risk Register (public summary)

**Status:** DOCUMENTED. V3.2 gate `BLOCKED_PENDING_APPROVAL`. No gap is marked resolved because a design doc exists.

The 15 unresolved operational security gaps (must be tracked to closure evidence):

| # | Gap | Current status | Required closure evidence (minimum) |
|---|---|---|---|
| 1 | OS-UID supervisor | UNRESOLVED | OS-level supervisor isolation demonstrated; bypass tests; independent verification. |
| 2 | ExecutionCompletion | UNRESOLVED | Cryptographic completion receipts bound to execution; tamper/missing-state tests. |
| 3 | cain42-ledgerd | UNRESOLVED | Ledger daemon with integrity checks, crash/restart tests, independent review. |
| 4 | Off-host HSM | UNRESOLVED | Keys held off-host/HSM; signing path tested; no local-key fallback for evidence-grade runs. |
| 5 | Separate-host witness | UNRESOLVED | Witness on different admin domain/host; rollback/truncation drills. |
| 6 | Independent monitors | UNRESOLVED | Independent monitors with alerting and tamper evidence. |
| 7 | 125 open prompt-firewall cases | UNRESOLVED (per Scan 10 scope) | Fixed in tagged release with green tag-triggered CI; fresh adversarial cohort 0 in-scope VULNERABLE; FP ceiling held. |
| 8 | Live host fail-open 4F.6 | UNRESOLVED | Fail-closed behavior proven under fault injection. |
| 9 | Crash recovery | UNRESOLVED | Crash/restart tests with no unauthorized execution or lost integrity evidence. |
| 10 | SIGKILL behavior | UNRESOLVED | SIGKILL during execution yields safe, verifiable state. |
| 11 | Multi-process concurrency | UNRESOLVED | Concurrency/race tests; no double-exec/replay. |
| 12 | Cross-restart and cutover replay | UNRESOLVED | Replay resistance across restart/cutover demonstrated. |
| 13 | Real multi-custody adoption separation | UNRESOLVED | Separate human/org keys for adoption; recorded drills. |
| 14 | Cross-tenant isolation | UNRESOLVED | Tenant isolation tests; no cross-tenant access. |
| 15 | Ledger truncation and rollback | UNRESOLVED | Truncation/rollback detected (and prevented where claimed); verifier rejects reordered/duplicated witness logs (S13-F01). |

For each gap: threat model, attack/failure condition, evidence, remediation, verification procedure, independent testing requirement, residual risk, owner, closure criteria must be recorded before closure is claimed. Detailed V3.2 reconciliation/register exists in local manifest-verified packages; public replication requires confidentiality review and human authorization.
