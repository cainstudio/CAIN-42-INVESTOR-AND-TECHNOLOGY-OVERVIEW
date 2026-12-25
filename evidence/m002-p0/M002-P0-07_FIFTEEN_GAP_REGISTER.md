# M002-P0-07 Fifteen-Gap Security Register (P0-focused)

Status labels used: OPEN / REPRODUCED / REMEDIATION_DESIGNED / IMPLEMENTED / LOCALLY_VERIFIED / CI_VERIFIED / INDEPENDENTLY_VERIFIED / CLOSED_WITH_EVIDENCE.

| Gap | Pri | Status | Evidence / reproduction | Remediation (design) | Closure criteria |
|---|---|---|---|---|---|
| 1. OS-UID supervisor | P0 | OPEN | DOCUMENTED (V3.2). No OS isolation in Scan 13; P7/P9 same-user bypasses succeed. | Run governor/worker under separate OS users/containers; read-only governor; no worker key access. | Bypass tests fail under separate-UID/host; independent verification. |
| 2. ExecutionCompletion | P0 | REMEDIATION_DESIGNED | PR #13 receipts exist; B1 weakens witness-order integrity. | Bind completion receipts to run id/seq/ledger head; strict seq validation. | Tamper/reorder tests fail; receipts independently verified. |
| 3. cain42-ledgerd | P1 | OPEN | DOCUMENTED gap. | Dedicated ledger daemon, append-only API, crash-safe fsync. | Crash/restart/truncation tests pass. |
| 4. Off-host HSM | P0 | OPEN | trust.json empty on PR #13; keys on same machine in demos. | Off-host HSM/KMS for approver/witness keys. | Evidence-grade runs use off-host keys; no local-key fallback. |
| 5. Separate-host witness | P0 | OPEN | Same-machine witness in Scan 13. | Witness on different admin domain/host. | Rollback/truncation drills detected by off-host witness. |
| 6. Independent monitors | P1 | OPEN | DOCUMENTED gap. | Independent monitor service/alerts. | Monitor detects tamper/rollback in drill. |
| 7. Prompt firewall | P0 | OPEN (historical REPRODUCED by prior scans) | Scan 10: 125 open cases (v0.5.5 scope). Not rerun this session. | Fix cases, tagged release, fresh adversarial+benign cohorts. | 0 in-scope VULNERABLE on fresh cohort; zero regressions; tag CI green. |
| 8. Host fail-open 4F.6 | P0 | OPEN / NOT LOCATED | fail_closed_guard.py:30 not found in inspected clones. | Locate source; fail-closed on verification error. | Fault injection shows no execution on guard failure. |
| 9. Crash recovery | P1 | OPEN | DOCUMENTED gap. | Durable state machine, recovery tests. | Crash leaves no unauthorized execution / lost integrity evidence. |
| 10. SIGKILL handling | P1 | OPEN | DOCUMENTED gap. | SIGKILL-safe receipts/checkpoints. | SIGKILL during execution yields safe verifiable state. |
| 11. Multi-process concurrency | P1 | OPEN | DOCUMENTED gap. | Locks/atomic ledger appends; concurrency tests. | No double-exec/replay/race. |
| 12. Cross-restart/cutover replay | P0 | PARTIALLY REPRODUCED | Replay refused in PR #13 tests; restart/cutover not tested. | Persist nonce/ledger head across restart; cutover tests. | Replay fails across restart/cutover. |
| 13. Real multi-custody adoption separation | P0 | REPRODUCED (weakness) | local-dev auto-approval; same-machine signer. | Separate human/org keys; disable local-dev for evidence-grade. | Adoption requires separately held key; drill recorded. |
| 14. Cross-tenant isolation | P1 | OPEN | DOCUMENTED gap. | Tenant-bound policies/keys/storage. | Cross-tenant access tests fail. |
| 15. Ledger truncation/rollback | P0 | REPRODUCED | truncation detected; B1 reorder/duplicate blind spot; rollback can hide behind reversed log. | Strict seq validation; off-host witness head; out-of-band digest. | Reorder/duplicate/truncation/rollback all FAIL/INDETERMINATE. |
