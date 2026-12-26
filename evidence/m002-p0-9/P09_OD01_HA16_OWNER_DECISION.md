# P09 OD-01 — HA-16 Disposition (PENDING_OWNER_DECISION)

## Decision required
Owner must explicitly choose Alternative A or B. No agent selection.

## Alternative A — Adopt HA-16 by versioned amendment
- Adopt HA-16 (pilot exit/rollback/sunset: retire pilot keys, archive signed witness ledger+SHA256 manifest, publish honest pilot report) as official requirement.
- Preserve published HA-01..HA-15 baseline unchanged; add HA-16 via documented amendment version.
- Governance: explicit closure/exit control. Security: reduces dangling trust roots/unarchived logs. Operational: adds exit checklist/key-retirement procedure.
- Requires: owner + Architecture Custodian approval (both AUTHORITY_UNASSIGNED). Versioned amendment record, migration note, dependency-graph update (HA-15->HA-16). Publication of amendment only after OD-03-like approval.
- Deferral risk: none if executed; risk if adopted but not resourced.

## Alternative B — Keep HA-16 local-only
- HA-01..HA-15 remains published baseline. HA-16 retained as local draft, not deleted/renumbered.
- Governance: baseline preserved; ambiguity remains. Security: exit/sunset weaker (must be covered implicitly by HA-15). Operational: simpler now.
- Requires: owner decision to defer/reject with recorded rationale. Future owner decision needed to adopt/revise/supersede.
- Deferral risk: dangling pilot keys/logs, unclear closure obligations.

## Required evidence for either decision
Named approving authority, authority scope, UTC timestamp, exact selected alternative, signature/verification record, immutable evidence ref. Status remains PENDING_OWNER_DECISION until verified.
