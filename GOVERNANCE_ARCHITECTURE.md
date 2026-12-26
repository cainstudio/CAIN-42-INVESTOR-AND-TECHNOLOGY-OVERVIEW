# CAIN-42 Governance Architecture (public, evidence-linked)

**Status:** DOCUMENTED (architecture/intent) + mixed verification (see per-component).  
**Gate:** V3.2 architecture remains `BLOCKED_PENDING_APPROVAL` (AD-01..AD-14 0/14, D-012 0 validated, TOOL-01 blocked, 15 ops gaps unresolved, contradiction check/seal/custodian confirmation outstanding). This document does not advance that gate.

## Intended lifecycle (governance model)
AGENT PROPOSES → CAIN EVALUATES → AUTHORIZATION IS VERIFIED → MCPGATE ENFORCES → AUTHORIZED WORKER EXECUTES → INDEPENDENT VERIFIER EVALUATES → CLAWX PRESERVES EVIDENCE.

Core doctrine: **NO AUTHORIZATION → NO EXECUTION**.

## Component status (public evidence only)

| Component | Role (intended) | Public source reference | Implemented/verified (public evidence) | Known limits / gaps |
|---|---|---|---|---|
| CAIN-42 RSI-X (`cainstudio/cain-42-rsi-x`) | Governed recursive-improvement experiments/loop | Scan 10 anchor `e49e58dd` (CERTIFIED C1/C2 scope); integration base `e81a2d2f`; PR #13 `c2414c1d` (reference only, unmerged) | DOCUMENTED/LOCALLY_REPRODUCED by auditor in Scan 13: governed loop mechanics on PR #11/#12; start-gate refusals on PR #13 tested paths; verifier on PR #14. CI_VERIFIED on PR heads per Scan 13 census. | Gate not on main; frozen-copy/in-process/same-user bypasses (disclosed); same-machine approver/witness; local-dev auto-approval; RSI NOT ESTABLISHED. PR #13 not merged. |
| MCPGate (`cainstudio/cain42-mcpgate-core`, reconciled `df108a0...`, tag v0.5.0) | Policy/enforcement gateway for tool/execution calls | Reconciled commit recorded in source-of-truth; public offline evidence checkers/harness in public materials | DOCUMENTED; public checkers/harness verified as evidence-consistency only (Scan 13). | Runtime enforcing code private; NOT independently security-tested in Scan 13; cannot be cited as proven runtime enforcement without third-party code test. |
| ClawX | Evidence/provenance registry | Public registry (clawx.click/evidence) referenced by Scan 13 | DOCUMENTED (CAIN-hosted, CAIN-signed bundles). | NOT independently verifiable as independent witness (CAIN-signed/self-hosted); no public cainstudio clawx repo found in Scan 13 census. |
| PROOFLOOP / FALSEWORK / AETHER-33 / Agentic 75 / Studio | Platform components (research/eval/governance/product surfaces) | Public org repos exist (varied) | DOCUMENTED existence; not fully audited in Scan 13. | Component-by-component test/CI/security evidence requires per-repo reconciliation; do not assume integration. |
| Authorization/execution/ledger libs (cain42-ledgerd, HSM, off-host witness, monitors) | Production hardening targets | V3.2 package references | DOCUMENTED as gaps/targets. | 15 operational security gaps unresolved (see security register). |

## What is demonstrated vs not demonstrated
- **Demonstrated (scoped):** governed loop mechanics (proposal→approval→exam→receipts→adoption→inheritance) on synthetic tasks; first-order solver gains reproduce; start gate refuses tested unauthorized paths on PR #13; receipt verifier catches 20/20 documented tamper classes and 10/12 auditor fixture classes.
- **Not demonstrated:** universal governance of all RSI loops; admin/same-user resistant enforcement; off-host independent approver/witness in production; external third-party RSI engine governed end-to-end; sustained/recursive scientific RSI; production readiness; V3.2 approval/implementation.

## Required evidence for stronger claims
See `SCAN_14_PREP.md` (Track 1–3) and `security/operational-risk-register.md`.

## What the code does today
[The loop stage by stage, 26 December 2026](evidence/mission-006-grsi-evolution/architecture/ACTUAL_GRSI_ARCHITECTURE.md), and [the attacks that still work](evidence/mission-006-grsi-evolution/governance/GOVERNANCE_AND_SECURITY_HARDENING.md). No RSI-X program contains MCPGate or ClawX yet.
