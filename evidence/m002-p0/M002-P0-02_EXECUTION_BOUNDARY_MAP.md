# M002-P0-02 Execution-Boundary Map (public-safe, evidence-grounded)

Classification: DOCUMENTED (static inspection + Scan 13 report). Not a complete runtime proof.

## Intended lifecycle
AGENT PROPOSES → CAIN EVALUATES → AUTHORIZATION IS VERIFIED → MCPGATE ENFORCES → WORKER EXECUTES → INDEPENDENT VERIFIER EVALUATES → CLAWX PRESERVES EVIDENCE. Doctrine: NO AUTHORIZATION → NO EXECUTION.

## RSI-X (PR #13 / Scan 13 audited)
| Boundary | Enforcement point | Evidence | Bypass / gap |
|---|---|---|---|
| Campaign start | `improver/governance/entry.py` / `permit.py` (PR #13) | Scan 13: P1-P6,A1-A5,A8 refused (LOCALLY_REPRODUCED by auditor) | Gate on draft PR #13, not main e81a2d2f (P10 computes on main) |
| Direct run/import | permit check in engine functions | P1/P2/P3/P4 refused | P7 in-process monkeypatch of permit.current() computes; P9 same-user edited permit.py computes |
| Frozen copy | should require permit | P8 `experiments/baseline_snapshot/code/run_rsix.py` ran G1..G3 without approval | UNPROTECTED COPY (disclosed) |
| Approval binding | signature+payload hash+ledger head+single-use+revocation | A1-A3/A8 refused | trust.json has 0 approvers/0 witnesses on PR #13 |
| Ledger/evidence | hash chain + witness | ledger_verifier ok; tamper detected | B1: verifier accepts reordered/duplicated witness logs (S13-F01) |
| Adoption | separate signed action (production) | PR #11 production path | local-dev auto-issues adoption; same-machine key |

## MCPGate (local clone f56500b, read-only static inspection)
| Boundary | Evidence | Limit |
|---|---|---|
| Policy default | `policy.py` default deny (`default="deny"`, invalid default rejected); `engine.py` uses `policy.default` when no rule matches | Static inspection only; not runtime-proven across all entrypoints |
| Gateway/API | gateway/http_gateway modules exist with tests present | No full adversarial runtime audit performed in this session |
| Trust/identity | separate authorization product concern | MCPGate runtime code not independently security-tested (Scan 13) |

## ClawX
- Evidence preservation/provenance role; CAIN-hosted/signed registry. No independent witness. (DOCUMENTED)

## Unprotected/uncertain paths (priority)
1. RSI-X main (e81a2d2f) has no PR #13 gate (confirmed by Scan 13).
2. Frozen baseline_snapshot executable copy bypasses gate (P8).
3. Same-user/in-process can bypass Python-level permit (P7/P9) — admin/same-user out of threat model.
4. PR #14 verifier B1 witness-log reorder/duplicate accepted.
5. Prompt-firewall fail-open (historical claim) — not located/reproduced in this session; requires targeted test against current source.
