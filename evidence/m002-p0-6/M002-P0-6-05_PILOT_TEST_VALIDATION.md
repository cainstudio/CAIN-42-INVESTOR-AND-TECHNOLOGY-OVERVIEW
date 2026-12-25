# M002-P0-6-05 Pilot Test Validation

All P0.5 pilot tests are defined but NOT EXECUTED in a real independent-witness environment.

| Case | Expected | Observable evidence | Independent verification | Pass criterion | Executed |
|---|---|---|---|---|---|
| Valid checkpoint | ACCEPTED | signed ack/log | auditor verifies signatures/chain | valid ack | NO |
| Missing witness ack | UNWITNESSED | no ack record | auditor confirms absence | no freshness claim | NO |
| Duplicate checkpoint | REJECTED/IDEMPOTENT | logs | auditor replay | policy-consistent | NO |
| Conflicting checkpoint | REJECTED | logs | auditor replay | conflict detected | NO |
| Stale checkpoint | REJECTED | logs | auditor replay | stale detected | NO |
| Prefix truncation | REJECTED/INDETERMINATE | verifier+anchor | auditor replay | no PASS | NO |
| Suffix truncation | INDETERMINATE/DETECTED | verifier+anchor | auditor replay | no false PASS | NO |
| Historical rollback | REJECTED | anchor compare | auditor replay | detected | NO |
| Cross-campaign replay | REJECTED | logs | auditor replay | context bound | NO |
| Cross-repo replay | REJECTED | logs | auditor replay | context bound | NO |
| Witness key substitution | REJECTED | sig fail | auditor verifies | rejected | NO |
| Witness service outage | UNWITNESSED | outage logs | auditor confirms | no freshness claim | NO |
| Witness admin compromise | residual risk/detected per controls | audit/monitor | external audit | evidenced | NO |
| Recovery after interruption | consistent | manifests/logs | auditor replay | consistent | NO |

Machine-readable: `artifacts/pilot_test_matrix.json`. No test claimed as passed.
