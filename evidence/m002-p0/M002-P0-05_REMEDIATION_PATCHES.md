# M002-P0-05 Remediation Patches (proposals only — NOT applied)

No production code modified. No protected branches changed. Patches are design-level proposals requiring isolated implementation + human authorization.

## P0-01/P0-02 Gate coverage
- **Target:** cain-42-rsi-x main + PR #13/12.
- **Original:** gate absent on main; frozen baseline_snapshot copy executable; entry.py/permit.py split across branches.
- **Proposed:** merge unified start gate to main covering run_rsix.py/run_campaign2.py/campaign.py/manager.py/operators.py/recursion_arms.py; remove/disable executable frozen copies or enforce permit in package load path not editable by worker; make trust.json required with non-empty approver/witness for evidence-grade runs.
- **Threat analysis:** closes P10/P8 partially; P7/P9 remain under same-user/admin (needs OS isolation).
- **Rollback:** revert merge; keep audit artifacts.
- **Approval required:** code review + human authorization + CI.

## P0-06 B1 Witness-log order
- **Target:** campaign_receipt_verifier.py (PR #13/#14).
- **Original:** compares only last seq.
- **Proposed:** validate strict monotonic seq (`seq[i]==seq[i-1]+1`), no duplicates/gaps, bind to ledger export head; return FAIL/INDETERMINATE on violation. Add negative tests for reverse/duplicate/drop.
- **Rollback:** revert verifier change.
- **Approval required:** isolated branch, tests, human authorization.

## P0-03 Prompt firewall
- **Target:** cain42-prompt-firewall-core.
- **Proposed:** reproduce 68/125 open cases on current source; fix separator/encoding/homoglyph normalization per 2026-12-24 08:26 PST ruling; add regression + fresh adversarial + benign FP cohorts; cut tagged release with tag-triggered CI.
- **Approval required:** code changes in firewall repo, release authorization.

## P0-04 Fail-open guard
- **Target:** fail_closed_guard.py:30 (source not located in inspected clones).
- **Proposed:** locate actual source; add fail-closed default on verification error; adversarial test proving no execution on guard failure.
- **Blocked:** source location unknown.
