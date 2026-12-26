# P09 OD-02 — Authority Appointment Register (PENDING_OWNER_DECISION)

All roles AUTHORITY_UNASSIGNED. No names/contacts/titles/signatures invented.

| Role | Purpose / boundary | May approve | May NOT approve | Independence | Required evidence |
|---|---|---|---|---|---|
| Corporate decision authority (FIRME AI owner) | final governance/budget/publication decisions | OD-01..05, HA policy approvals | technical key ops alone; witness operation | conflicts disclosed | named human + authority scope + identity binding + signature |
| Technical system owner | CAIN-42 technical scope/acceptance | technical acceptance within scope | governance policy, key custody, witness independence | separate from witness operator | appointment record + scope |
| Security authority | key custody/rotation/revocation/IR/data exposure | HA-05,06,07,08,10,14 | budget/publication alone | independent of witness admin | appointment + security mandate |
| Infrastructure administrator | host/network/deploy ops if approved | infra runbooks within approved scope | key custody, trust roots, witness admin | separate from witness operator/admin | appointment + access scope |
| Cryptographic key custodian | key generation/handling/retirement | HA-06 execution records, custody actions | policy approval alone | separate from witness operator | custody procedure + appointment |
| Independent witness operator | operate witness independently | witness ops within approved scope | producer-side approvals, trust policy | MUST be separate admin/org/host/keys from producer | independence proof + agreement |
| Independent auditor | external verification | audit reports | system changes/approvals | independent of producer & witness | engagement record |
| Publication approver | approve exact public evidence publication | OD-03 specific publication | infra/keys/witness/gate | conflicts disclosed | appointment + scope |

Delegation/revocation: must be written, scoped, time-bound where possible, revocable, evidenced. No role active until verified.
