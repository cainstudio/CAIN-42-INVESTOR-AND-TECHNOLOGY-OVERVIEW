# M002-P0-03 Adversarial Security Report

## Summary (evidence-first)
No production changes. Findings below are grounded in Scan 13 (auditor LOCALLY_REPRODUCED on grok-bot-vm-483018192) plus read-only local inspection. Items not re-run in this session are labeled DOCUMENTED.

| ID | Finding | Classification | Evidence |
|---|---|---|---|
| P0-01-A | Start gate refuses P1-P6,A1-A5,A8 on PR #13 | LOCALLY_REPRODUCED (Scan 13) | Scan 13 R3: direct run, python -c, external script, forged env, wrong flags, unsigned/replay/unknown/revoked/payload-tamper/dirty-tree/over-ceiling/missing-witness all refused |
| P0-01-B | Start gate absent on RSI-X main e81a2d2f | DOCUMENTED (Scan 13) | P10: published main imported directly -> COMPUTED |
| P0-02-A | Frozen copy bypass (baseline_snapshot) | LOCALLY_REPRODUCED (Scan 13) | P8 ran G1..G3 sealed=0.5648 without approval |
| P0-02-B | Same-process permit monkeypatch bypass | LOCALLY_REPRODUCED (Scan 13) | P7 hostile in-process replacement of permit.current() -> COMPUTED |
| P0-02-C | Same-user edited permit.py bypass | LOCALLY_REPRODUCED (Scan 13) | P9 same-user copy with edited permit.py -> COMPUTED |
| P0-03 | Prompt-firewall historical 125 open cases (Scan 10 scope) | DOCUMENTED (historical) | Not reproduced in this session; local clone at 7807f345 (older). Needs current-source adversarial run. |
| P0-04 | Fail-open host guard (fail_closed_guard.py:30) | NOT REPRODUCED / NOT LOCATED | File not found in inspected mcpgate/rsi-x/prompt-firewall clones; may refer to V3.2/internal component. Requires source location. |
| P0-05 | Receipt replay/signature/payload binding | LOCALLY_REPRODUCED (Scan 13) | A1 replay refused (binding_mismatch); A3 payload hash mismatch refused; PR #14 verifier checks receipts/signatures. |
| P0-06-A | Ledger tamper/truncation/forgery detection | LOCALLY_REPRODUCED (Scan 13) | verifier detects output/key swap/missing approval/appended event/terminal rehash/forged witness entry/truncation/receipt hash corruption (10/12 fixture classes) |
| P0-06-B | Witness-log reorder/duplicate blind spot (B1) | LOCALLY_REPRODUCED (Scan 13) | Reversed/duplicated witness logs -> PASS; real rollback hidden by reversed log. S13-F01. |

## Unverified in this session
- Current prompt-firewall open-case count on latest main/tag.
- fail_closed_guard.py:30 behavior (source not located).
- MCPGate runtime enforcement under adversarial calls (private/runtime not tested).
- Cross-tenant isolation, SIGKILL/crash recovery, ledgerd, off-host HSM/witness (infrastructure gaps).
