# CAIN-42 — Positioning for investors and technical reviewers (proposal)

Status: PROPOSAL, for owner review. Draft PR, not merged. It reframes the pitch around what the evidence actually supports. It changes no result and removes no honest limitation.

## Lead with governance, not AGI or RSI

CAIN-42's defensible, fundable wedge today is **out-of-band execution governance for autonomous agents** — `NO AUTHORIZATION → NO EXECUTION`, MCP tool-call gating, signed single-use approvals, tamper-evident receipts, and replayable audit logs. Recursive self-improvement (RSI-X) is the **research lab**, not the product claim.

| Layer | What it is | Status today |
|---|---|---|
| **MCPGate** | permission gate for agent tool calls | open-core infrastructure; tests pass; **no external production users yet** |
| **Flight Recorder** | signed, replayable agent execution logs | mechanical replay + Ed25519 hash-chain verify work in the core suites |
| **Governed Memory / Quorum-Audit / Falsework / Proofloop** | authority-firewalled memory, multi-party authorization, faked-result detection, fix verification | open-core primitives with passing tests |
| **RSI-X (research)** | can a system improve its own improvement, checkably? | **EXPERIMENTAL**; see honest status below |

## Honest research status (unchanged)

> **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER IMPROVEMENT: NOT ESTABLISHED · SUSTAINED COMPOUNDING: NOT ESTABLISHED · INDEPENDENT EXTERNAL REPLICATIONS: 0**

- **First-order:** learned improvers beat the original at equal compute in 5/5 lineages (synthetic tasks, our own work).
- **Second-order (the headline question): NOT shown.** The larger repetition did not confirm the small first-run gain (recursive minus fixed +0.0018 [-0.0008, +0.0044]); a commissioned fresh-seed re-run did not confirm an advantage over random proposals.
- **Governance:** the gate blocks the attacks we have reproduced and closed (fake compiler, planted bytecode, witness-copy swap). **PARTIAL:** a same-account process can exchange the running copy mid-run — neither prevented nor noticed. Approver and witness ran on one machine. Independent security review (G3): not yet obtained.

## Where CAIN stands vs the field (honest)

The strongest published second-order result is HyperAgents/DGM-H (cross-domain transfer of meta-level improvements); CAIN-42 is **behind** on exactly that axis and makes no superiority claim. CAIN's distinction is not capability but the **measured, cryptographically-gated execution path** around the loop — and that is a differentiator only while the gate holds. Full per-system comparison: evidence/grsi-x10/02-competitive-research/ in cain-42-rsi-x.

## What a reviewer can verify without contacting us

1. Clone cain-42-rsi-x, run `bash quick_verify.sh` (about 90s): recompute the first campaigns byte-for-byte with tamper tests.
2. Read the per-result table in the RSI-X README; every row links to a fixed commit.
3. Read the competitor matrix and the X9-1 preregistration (design only; no run) under evidence/grsi-x10/.

## What we do not claim

No AGI. No established RSI. No sustained compounding. No competitive superiority. No paying customers or external production deployments yet. No independent external replication.
