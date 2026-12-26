# P09 Decision Gate and Stop Conditions

| Gate | Entry | Evidence | Authority | Pass | Fail/Stop | Permitted next |
|---|---|---|---|---|---|---|
| 1 Evidence integrity | P0.7/P0.8 present | manifests OK, ancestry verified | reviewer | hashes/ancestry match | mismatch/missing | Gate 2 |
| 2 Authority establishment | Gate 1 pass | roster, identity, scope, delegation/revocation | owner | roles assigned+verified | unverified authority | Gate 3 |
| 3 Owner decisions | Gate 2 pass | OD-01..05 records | assigned owners | each recorded independently | missing/ambiguous | Gate 4 |
| 4 Decision verification | Gate 3 records | identity/sig/scope checks | security/auditor | verified ACCEPTED/REJECTED | invalid sig/scope conflict | Gate 5 |
| 5 Publication authorization | Gate 4 pass | OD-03 explicit approval | publication approver | exact publication approved | no/ambiguous approval | publish only if separately executed |
| 6 Wave 1 authorization | Gate 4 pass | OD-04 explicit approval | owner | review authorized | not authorized | Wave 1 review only |
| 7 Future operational authorization | Gate 6 + later gates | HA/infra/key/witness approvals | designated authorities | explicitly approved | any missing | only approved action |

Fail closed on any stop condition. No silent repair.
