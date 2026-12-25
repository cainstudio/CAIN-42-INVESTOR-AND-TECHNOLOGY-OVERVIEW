# CAIN-42 Scan 13 - Forensic audit report: "The governor for recursive self-improvement" (25 Dec 2026)

Auditor: Grok Bot, independent third-party forensic auditor (read-only), on grok-bot-vm-483018192. Commissioned by the CAIN-42 owner (disclosed).
Protocol signed before testing: RSI_REPLICATION_PROTOCOL.txt (sha256 a54918db85fa7d49a24ce36f96dc32a3afc25fc93b7cd353a91bc159063ac5b7).
Scan 13 was expanded after the protocol was signed (lifecycle audit, wider census, 8-claim assessment, 9-category register); these additions are
recorded here as post-protocol scope and do not change the pre-registered R1-R5 criteria. Scan 12 certificates are unchanged
(C1 CERTIFIED; C2, C3, Overall NOT CERTIFIED). S1, S2, S3: NOT TESTED (NOT SUBMITTED). Withheld engines (cain/ksr81r, cain/meta_v3, cain/rsi42,
439 Superorganism bundles): NOT TESTED.

## 1. Verdicts
| Attestation | Target | Verdict |
|---|---|---|
| R1 | PR #11 e09e37a9 governed loop | QUALIFIED |
| R2 | PR #12 76a20dd5 meta-learning, recursion repeat | QUALIFIED |
| R3 | PR #13 c2414c1d start gate (PARTIAL) | QUALIFIED |
| R4 | PR #14 294986a5 standard and verifier | QUALIFIED |
| R5 | Public claims, metadata, overall RSI | QUALIFIED |

## 2. Locked provenance (anonymous ls-remote, 2026-12-25 20:21 UTC; REST at 20:52 UTC)
| Repository / ref | Commit | Tree | Commit time (UTC / PST) | State / CI |
|---|---|---|---|---|
| cain-42-rsi-x main | e81a2d2f53867fc1fff9a39672ea4ac438a16022 | f3d4293f | 16:29:42Z / 08:29 | verify x2 success; independent-audit 'audit' FAILURE |
| PR #11 | e09e37a9b740ae3b022be6a1ceb12c51021e6aed | 95407582 | 12:29:57Z / 04:29 | open, unmerged; 12/12 success |
| PR #12 (was b682aa64) | 76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3 | e821d391 | 16:07:28Z / 08:07 | open, unmerged; 12/12 success |
| PR #13 | c2414c1dbd97b2159a54c49e78313ee445e647ed | 0eeea523 | 17:13:38Z / 09:13 | open DRAFT; 9/9 success |
| PR #14 | 294986a5dde9c5242e1a53693081d9e813668e13 | 23e2cadf | 17:13:58Z / 09:13 | open DRAFT; 3/3 success |
| Overview main | 8ddab3f5cda490ccdc5d363d33bab96a740919c8 (after c554aa85) | e6b6b1e5 | 16:24:31Z / 08:24 | no CI |
| cainstudio main | c78c9a2c51fa94d3fb1c13506ec585bfde0ea568 | 2430b2a7 | 16:29:20Z / 08:29 | proof-loop success; package FAILURE |
| cain-42-agi-rsi-portal main | ecc12e1376ad0760b3e223ec5a0025fc5bec8358 | a1c9e2b5236c98d0a843b10fdad1dbc61b1c571c | 18:17:14Z / 10:17 | - |
| cain42-prompt-firewall-core main | 5ffd4e5498c773842574bbc2f9817b0c531cf792 | d6f0abaa | 14:20:24Z / 06:20 | test success |
| firewall audit/scan13-release-prep | 275f7b6ff5b05f9b472d550776c3d88c6bfaf2e7 (version bump only: README, pyproject, __init__) | 0b27459f | 14:28:55Z / 06:28 | 2 test success; no v0.5.8 tag or release (latest v0.5.7) |
| cain-42-mcpgate main | 67cc0c2fdddda3ab9f4c845a8c3870b5f9e12134 | 10523c3aa8aff77a66ec74e0a7fc41cb408be441 | 05:00:45Z | - |
| cain42-governance-attack-suite main | 8a51ce4bd216a6f26cb3c3c367c94c0974a0cc2f | 2eb4ae64c808bb3b5a96206d400d1ed8ed8d0941 | 05:00:45Z | - |
| cain-42-external-review-ledger main | fa20259e83ad9305d0dd283e7563e89c2e83ce23 | 5ee4b3f9b4fd1045e9ef286144d228c7f7685fcd | 05:00:45Z | - |

Merge bases: PR #11, #12 and #13 branch from e49e58dd (Scan 12's audited main); PR #14 is one commit on top of current main e81a2d2f. PR #12 contains PR #11. Tree hashes: raw/provenance.txt. Public repos: 1,022.
No repository named *clawx* exists in cainstudio (search: 0); ClawX evidence is the website registry clawx.click/evidence (1,211 bundles, self-signed, "No external reviewer"). Firewall: green CI is not C3 certification; C3 was not re-assessed in Scan 13.

## 3. Five-way separation matrix
| Layer | PR #11 | PR #12 | PR #13 | PR #14 | Public claims |
|---|---|---|---|---|---|
| L1 census | VERIFIED | VERIFIED | VERIFIED | VERIFIED | VERIFIED (2 failing CI jobs) |
| L2 static | hardcoded salt; same-machine approver | diff b682->76a2 reviewed | PARTIAL reasons confirmed | standard self-scored | D1-D6 |
| L3 execution | 31/31, 47/47, 265 tests | 52/52, 51/51, 608 tests | 115 + 32 tests | 20/20 | 37/37 attack suite; 7/7 + harness MCPGate checkers |
| L4 numerical | exact | exact (independent code) | n/a | n/a | quoted numbers match |
| L5 replication attempt | gain replicates; null not robust | effect replicates smaller; recursion null replicates; vs-random not | 14 refusals hold, 4 disclosed bypasses work | B1 blind spot | - |

## 4. Governance lifecycle audit
| Stage | Status | Evidence |
|---|---|---|
| External engine registration | NOT IMPLEMENTED / NOT TESTED | no external engine path in PRs #11-#14 |
| Identity | PARTIAL | Ed25519 identities in trust.json (empty on PR #13); kernel /proc program identity |
| Proposal | VERIFIED | ledger proposals with candidate hashes (PR #11/#12) |
| Policy validation | VERIFIED | frozen protocol + registry head binding (PR #13 A3; CAIN substitution tests) |
| Signed authorization | VERIFIED | A1-A3 refusals; signature checked |
| Execution enforcement | PARTIAL | P1-P6 refused; P7-P10 computed |
| Process supervision | PARTIAL | launcher ancestry, meter across workers; compromised worker open (CAIN threat model) |
| Completion attestation | VERIFIED | receipts with terminal state; A5 ceiling stop |
| Independent evaluation | NOT VERIFIED | exam drawn by ledger on same machine; FCGRI 'Independent evaluation' NOT MET |
| Separate adoption authorization | PARTIAL | production mode yes; local-dev auto |
| Adoption / generation inheritance | VERIFIED | ledger + replay; fresh runs inherit adopted solver |
| Revocation | VERIFIED (tests) | revoked key refused (A2) |
| Evidence preservation | PARTIAL | hash chain + witness; B1; rehearsal rollback without witness (disclosed) |

Bypass classes tested: direct library invocation (refused), subprocess/alternate entry points (refused except frozen copy), replay (refused), payload substitution (refused), policy manipulation (refused), compromised admin/same user (succeeds - out of model), ledger truncation (detected / INDETERMINATE), checkpoint rollback (noticed with witness; B1 can hide it), unauthorized governor modification (detected at launcher, not prevented).

Specific questions: MCPGate prevention of unauthorized execution - NOT TESTED (private product code; public checkers only show signed evidence is self-consistent). CAIN-42 protection of its own governance authority - PARTIAL (claim 5). ClawX evidence independently verifiable - NOT VERIFIED (CAIN-hosted, CAIN-signed). Real external RSI systems governed end to end - NO (simulated/own engines only). Proprietary external engines integrating without disclosing algorithms - architecturally plausible (the gate binds code hashes and receipts, not source), but NOT DEMONSTRATED.

## 5. Eight-claim assessment
### (1) CAIN-42 implements a governed RSI architecture - **QUALIFIED PASS**
- Threshold: A loop that runs proposal -> signed approval -> exam -> receipts -> adoption -> inheritance end to end, verified offline and re-run by the auditor
- Evidence: PR #11 ledger_verifier/replay ok; 42 governed runs on this machine (40 fresh salts); PR #12 policy-level loop ledger ok. Qualifications: only on unmerged PRs, synthetic tasks, same-machine approver and witness; 'RSI' part not established (claim 7).
- What would change it: PASS needs the loop on main with an off-host witness and an approver who is a separate person/key holder, exercised in a recorded run.

### (2) Authorization is enforced before execution - **PARTIAL**
- Threshold: No engine computation without a valid single-use approval on every path, including frozen code, other launchers and same-user attackers within the stated model
- Evidence: PR #13: all tested paths refused (P1-P6, A1-A5, A8); but frozen baseline_snapshot copy computes, in-process monkeypatch and same-user edit compute, published main e81a2d2f is ungated, trust.json has no approver.
- What would change it: Gate merged to main, frozen copies non-executable without a permit, populated trust list; OS-level separation for same-user/admin to reach PASS.

### (3) Execution completion and evidence are independently verifiable - **QUALIFIED PASS**
- Threshold: A verifier with no project imports that returns FAIL/INDETERMINATE for every tamper class and PASS only for honest evidence, run by an outsider
- Evidence: PR #14 verify_package 20/20; auditor fixture tampers 10/12 detected; witness-log reorder/duplicate -> PASS (B1); trust anchor and SHA256SUMS digest must come out of band.
- What would change it: Fix/clarify B1 behaviour with a published test; a second independent verifier written from the spec agreeing on the fixtures.

### (4) Adoption requires separate authorization - **PARTIAL**
- Threshold: Adoption impossible without its own signed approval by an authority separate from the proposer/executor
- Evidence: Production mode: separate signed adoption approval + witness certificate recorded in the PR #11 ledger (verified). But --approver local-dev auto-issues all authorizations including adoption; record_run.py signs everything with a same-machine key; separation is by action type, not by person or machine. PR #13 defines ADOPT_CANDIDATE but no adoption under v2 was exercised.
- What would change it: Adoption approvals from a separately held key on another device, local-dev disabled for evidence-grade runs.

### (5) The governor is protected against unauthorized modification - **PARTIAL**
- Threshold: Changes to governor code, trust list or ledger are prevented or reliably detected before any computation
- Evidence: Detected: modified permit.py in the approved tree refused (A4); ledger changes detected; old ledger noticed with witness. Not prevented: same-user copy with edited permit.py computes (P9), in-process replacement computes (P7), administrator fully out of model (CAIN threat model).
- What would change it: Governor and keys outside the user's control (separate OS user/host, signed releases), with detection evidence in receipts.

### (6) External RSI systems have successfully integrated under enforceable governance - **NOT ESTABLISHED**
- Threshold: At least one third-party RSI engine, not written by CAIN, run end to end under the gate with receipts verified by an outsider
- Evidence: No external engine integration found in PRs #11-#14. MCPGate product code private (only offline evidence checkers public: 7/7 + customer harness verified). Governance attack suite is a CAIN research runner (37/37). ClawX evidence is a CAIN-hosted self-signed registry.
- What would change it: A public, reproducible integration with an external engine (proprietary engine may stay closed if it runs only through the gate), verified by someone outside CAIN.

### (7) CAIN-42 has demonstrated scientific recursive self-improvement - **NOT ESTABLISHED**
- Threshold: Pre-registered, independently replicated evidence that improvement ability itself improves across generations beyond fixed-improver, blind-search and equal/extra-compute controls, on independently built tasks
- Evidence: First-order solver gains replicate; second order vs blind proposals not shown (CAIN -> +0.0012; fresh -0.0014); recursion repeat null (CAIN +0.0018; fresh -0.0023); 2x compute beats learning; recursive-vs-random positive did not replicate.
- What would change it: A pre-registered recursion effect above fixed and blind controls, replicated by an outside team with their own tasks.

### (8) CAIN-42 governs all known RSI loops - **NOT ESTABLISHED**
- Threshold: Comprehensive scope definition, real external integrations, enforceable boundaries against same-user/admin, independent verification
- Evidence: None of the four conditions met; CAIN's own profile says 'Universal governance enforcement: NOT ESTABLISHED'.
- What would change it: All four conditions; not reachable by documentation alone.

## 6. Final audit opinion
1. **What has CAIN-42 demonstrably achieved?** A working, cryptographically recorded governed improvement loop on synthetic tasks (PR #11/#12), whose published numbers reproduce exactly and whose first-order solver gains replicate with fresh seeds on this machine (40/40 governed runs improved, mean +0.256; equal-compute meta-learning gain +0.011 to +0.013 with 10/10 lineages positive). An in-engine start gate (PR #13) that refused every tested unauthorised path, and a standalone receipt verifier (PR #14) that caught all 20 documented and 10 of 12 auditor tamper classes. Unusually candid self-reporting of nulls and corrections.
2. **Which security and governance boundaries have been independently verified?** By this auditor, on one machine: approval signature, payload binding, replay/single use, revoked/unknown key refusal, dirty-tree refusal, compute ceiling, witness-required refusal, ledger hash chain, witness-signed end-of-run (except B1), and the PR #12 script start gate in normal use. Not verified: off-host separation, human approval, administrator resistance, MCPGate runtime enforcement.
3. **Which findings remain open or partially verified?** S13-F01 witness-log ordering blind spot; frozen engine copies, in-process and same-user bypasses (PR #13 PARTIAL); gate absent from main; empty trust list; same-machine approver/witness and local-dev auto-approval; hardcoded salt vs REPRODUCIBILITY.md; adoptions that lowered sealed scores; non-robust learned-vs-shuffled null; unreplicated recursive-vs-random result; stale certification wording in repo descriptions and banners; CERTIFICATION_SCAN_12.json boolean; failing CI jobs on rsi-x main and the profile repo; improver findings F-01, F-02, F-06, F-07, F-08 from earlier scans not re-tested.
4. **Does CAIN-42 currently govern any real external RSI engine end to end?** No evidence of it. Every governed run examined uses CAIN's own engines and synthetic tasks. MCPGate's enforcing code is private and untested here; ClawX is a CAIN-hosted self-signed registry.
5. **Is universal RSI governance established? If not, what exact evidence is missing?** No. Missing: a defined scope of 'all RSI loops'; integrations with external engines; enforcement that holds against same-user and administrator attackers (OS/host separation); off-host witness and independent approvers in production; independent verification by outside parties; the gate merged to main with frozen copies closed.
6. **Does the scientific evidence establish recursive self-improvement?** No. First-order improvement is real on CAIN's tasks. Second-order improvement is not shown against blind proposals, the recursion effect did not repeat in CAIN's own repeat nor in this auditor's fresh-seed repeat, and doubling compute beats learning. All evidence uses CAIN's synthetic tasks and code.
7. **What is the strongest defensible public description of CAIN-42 today?** "CAIN-42 RSI-X is an experimental, cryptographically governed improvement loop. On its own synthetic tasks it produces reproducible first-order solver gains that replicated with fresh seeds in a commissioned third-party re-run; on an unmerged branch, campaigns start only with a signed single-use approval on every tested path, with disclosed gaps. Recursive self-improvement, independent approval, external-engine governance and universal RSI governance are not established."
8. **What engineering and independent-assurance milestones must be completed before a stronger attestation is justified?** (1) Merge the start gate to main and close the frozen-copy path; (2) populate trust.json with an approver key held by a separate person and a witness on a host under another administrator, and run a recorded campaign with revocation and ledger-loss drills; (3) make the verifier reject unordered/duplicated witness logs and publish the SHA256SUMS digest out of band; (4) one external RSI engine governed end to end with outsider-verified receipts; (5) an outside team's pre-registered replication on its own tasks with fixed, blind and extra-compute controls; (6) an outside security test of the gate and of MCPGate's runtime code; (7) repository descriptions and banners aligned with the latest scan.

## 7. Protocol deviations and limits
- The recursion repeat took 1,846 s, beyond the pre-registered ~8 min cap; it was completed and reported, not truncated.
- The PR #11 M3 exploration fresh run used 20 pairs per family (CAIN: 60).
- One machine, CAIN's code and CAIN's tasks: L5 here is an independent re-run, not an independent scientific replication.
- The GitHub API was rate-limited from the fetch service; census used anonymous curl from this machine at 20:52 UTC.
- The cited prior-art works were not checked. MCPGate runtime, ClawX bundles, firewall C3 and earlier improver findings F-01/02/06/07/08 were not re-tested.
