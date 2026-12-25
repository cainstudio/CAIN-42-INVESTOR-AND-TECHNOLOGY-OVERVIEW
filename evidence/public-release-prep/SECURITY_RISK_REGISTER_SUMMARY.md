# Operational Security Gaps / Residual Risk Summary (15 items)

Source: V3.2 continuation package (`V32_RESIDUAL_RISK_REGISTER.md`, `V32_SECURITY_RECONCILIATION.md`) — LOCALLY_REPRODUCED manifest-verified. Publication of full details requires human authorization/confidentiality review.

The 15 unresolved gaps named for disclosure (all unresolved unless independently evidenced otherwise):
1. OS-UID supervisor
2. ExecutionCompletion
3. cain42-ledgerd
4. Off-host HSM
5. Separate-host witness
6. Independent monitors
7. 125 open prompt-firewall cases
8. Live host fail-open 4F.6
9. Crash recovery
10. SIGKILL behavior
11. Multi-process concurrency
12. Cross-restart and cutover replay
13. Real multi-custody adoption separation
14. Cross-tenant isolation
15. Ledger truncation and rollback

For each gap, full register must include: threat description, attack/failure condition, current status, existing evidence, required remediation, verification procedure, independent testing requirement, residual risk, responsible owner, closure criteria. No gap is marked resolved because a design doc exists.
