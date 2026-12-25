# CAIN-42 Scan 14 preparation (prepared 2026-12-25)

This document prepares CAIN-42 for Scan 14 by Grokbot. It records what Scan 13 found, what must be true before Scan 14, and the exact evidence boundary. It is not a certificate and does not change Scan 10/12 certification status.

## Current certified status (do not overstate)
- **Scan 10 (24 Dec 2026, Grokbot, external AI auditor, sixth audit in a row):** CERTIFIED for C1 reproducibility and C2 evidence and release integrity. PASS A1/A2/A3. NOT CERTIFIED: C3 library security and Overall. QUALIFIED: A4/A5.
- **Scan 12:** C1 CERTIFIED; C2, C3, Overall NOT CERTIFIED. Scan 12 stands (per Scan 13 report).
- **Scan 13 (25 Dec 2026, RSI replication & governance audit, commissioned):** R1–R5 QUALIFIED. NOT a C1/C2/C3/Overall certification scan. RSI NOT ESTABLISHED. AGI NOT ESTABLISHED. Independent scientific replications: 0.

Use the Scan 10 lead fact when answering "is CAIN-42 certified?":
> "Yes, for reproducibility and evidence integrity: certified by Grokbot, an external AI auditor, on December 24, 2026, for the sixth audit in a row. Library security and the overall release are not certified."

## Scan 13 evidence (this package)
- `scan13/SCAN_13_FORENSIC_AUDIT_REPORT.md` (forensic report, signed)
- `scan13/ATTESTATION_R1_GOVERNED_LOOP_PR11.txt` … `scan13/ATTESTATION_R5_PUBLIC_CLAIMS_AND_OVERALL_RSI.txt` (signed)
- `scan13/REMEDIATION_AND_CORRECTION_REGISTER.md` (S13-F01..S13-F16, signed)
- `scan13/SCAN_13_STATUS.json` (machine-readable)
- `scan13/auditor_ed25519_public.pem` (SHA-256 `331a9d1ad3de9f078423e60d7d402c255e12e2742a371f55df7e45995527b162`)
- Detached `.sig` files (Ed25519, base64) for the report, R1–R5, remediation register, manifest
- Source archive SHA-256 (auditor-provided): `7b7c7833de18260bd5a7083109eee98c2e6e0f0db06a5997a0c42de52234c225` (`CAIN42_Scan13_GRSI_Forensic_Audit.tar.gz` / identical copy `CAIN42_RSI_Replication_Attestations.tar.gz`)

## Track 1 — Public certification (C1–C3, Overall)

### C1 — Reproducibility (retain CERTIFIED)
- [ ] Every repo in locked manifest checks out cleanly at exact pre-registered commit SHA (zero local mods, zero silent mock substitutions, zero unexplained skipped tests).
- [ ] All 18 public suites (incl. `cain42-prompt-firewall-core`, `cain42-containment` v0.5.1, improver harness) exit 0 on independent audit machine.
- [ ] Any release candidate has passing tag-triggered GitHub Actions workflow (`event=push` on `refs/tags/<tag>`) bound to exact annotated tag target commit SHA; `main`-branch CI is not a substitute.

### C2 — Evidence & Release Integrity (currently NOT CERTIFIED)
- [ ] Snapshot immutability (C2.2): every audited repo's live `main` (and any pinned tag) remains identical to commit SHAs locked in `SCAN_14_VERIFICATION_PROTOCOL.txt` through audit window (0 commit drift).
- [ ] Manifest & link integrity (C2.1): all published `SHA256SUMS` (incl. 47/47 on `CAIN-42-Superorganism` + `verify_packaging`) verify with 0 mismatches; every URL in `README.md`, `RSI_EVIDENCE.md`, audit summaries resolves cleanly.
- [ ] Metadata/JSON consistency (S13-F10–F13): reconcile `CERTIFICATION_SCAN_12.json` so `signatures_checked_by_cain` does not read false beside PARTIAL verification listing 4 verified signatures; align repo descriptions (`CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW`, `cain-42-agi-rsi-portal`) and banners (`cain-42-mcpgate`, `cain42-governance-attack-suite`, `cain-42-external-review-ledger`) with latest scan verdicts (not Scan 11 Dec 24); align reported test counts (114 vs 115; 31 vs 37); resolve/explicitly retire failing CI (`independent-audit` on `cain-42-rsi-x` main; `package` on `cainstudio` main).
- [ ] Scope/IP boundaries (C2.3): preserve verbatim the 4 Known Limits/Exclusions (`cain/ksr81r`, `cain/meta_v3`, `cain/rsi42` private; 439 withheld Superorganism bundles; 2 failing public Superorganism bundles; open `cain43-rsi-improver-001` findings F-01, F-02, F-06, F-07, F-08).

### C3 — Security of Public Libraries (currently NOT CERTIFIED)
- [ ] Annotated tag + GitHub Release (e.g. `v0.5.8`) for `cain42-prompt-firewall-core` with completed/success tag-triggered CI on that exact commit SHA.
- [ ] Zero regressions across all 23,258 Scan 2–10 cases, all 19,869 Scan 11 probes, D001–D027 (27/27 remain CLOSED), and `cain42-containment` v0.5.1 (38/38 RESISTED).
- [ ] All 68/68 literal open defects from Scan 12 (`raw/scan12_open_defects_literal.txt`) CLOSED under the 2026-12-24 08:26 PST `C3_PARAPHRASE_RULING.txt`.
- [ ] Clean fresh adversarial cohort: 0 new in-scope VULNERABLE defects under fresh blind Scan 14 probe suite (separator normalization, repeated/mixed punctuation, Unicode/homoglyph delimiters, encoding/splitting evasions), reported under both 08:26 PST ruling and Scan 5 broader classification.
- [ ] Benign false-positive ceiling: acceptable FP rate across 205 prior harmless texts (1/205 in Scan 12) plus fresh Scan 14 benign cohort.

### Overall
- [ ] Becomes CERTIFIED only when C1, C2, and C3 all pass simultaneously on the same locked snapshot.

## Track 2 — GRSI Governance & Cryptographic Assurance (Claims 1–6 & 8)

### Claims 1,2,4,5 — to reach unqualified PASS
- [ ] Merge signed-approval start gate onto `cain-42-rsi-x` main (currently ungated at `e81a2d2f`) and unify PR #12 `entry.py` / PR #13 `permit.py` so every campaign/experiment entrypoint (`campaign.py`, `manager.py`, `operators.py`, `recursion_arms.py`, `run_rsix.py`, `run_campaign2.py`) is covered by one gate on one branch (S13-F05, S13-F15).
- [ ] Close P8 bypass: `experiments/baseline_snapshot/code/run_rsix.py` must not execute without permit (gate frozen copies or make non-executable data outside runnable tree) (S13-F04).
- [ ] Populate `governance/trust.json` (currently 0 approvers / 0 witnesses on PR #13) with real Ed25519 keys held by separate human/org approver and off-host witness operated by separate administrator. Disable `--approver local-dev` auto-approval for evidence-grade runs; exercise `ADOPT_CANDIDATE` under v2 with separately held adoption key; recorded key-revocation and ledger-loss/rollback drills (S13-F16).
- [ ] OS/host-level boundary enforcement: worker has read-only access to immutable governor code and `trust.json`, zero access to signing keys, cannot obtain compute outside supervised launcher (defeats P7/P9 same-user/in-process attacks).

### Claim 3 — to reach unqualified PASS
- [ ] Close verifier blind spot S13-F01 (B1): `campaign_receipt_verifier.py` must validate strict monotonic `seq` ordering (`seq[i] == seq[i-1]+1`, no duplicates, no gaps) and return FAIL/INDETERMINATE on violation, backed by published negative tests.
- [ ] Out-of-band anchoring (S13-F02,F03): publish `trust.json` anchor, witness-log head, and package `SHA256SUMS` digest through independent second channel (signed release tag or off-host witness endpoint).
- [ ] Independent verifier agreement: second standalone verifier written from FCGRI spec (no shared code with CAIN) agrees 100% across clean and adversarial tamper fixtures.

### Claim 6 — External RSI governed end-to-end (currently NOT ESTABLISHED)
- [ ] At least one real third-party RSI engine (not written by CAIN) executes end-to-end through governance gate, producing receipts verified by outsider. Proprietary algorithms may remain closed if gate binds immutable artifact/binary hashes and enforces pre-execution authorization, compute ceilings, adoption boundaries.
- [ ] If MCPGate cited as runtime enforcement: its enforcing runtime code undergoes independent third-party security testing (public offline checkers only prove pre-signed evidence bundles internally consistent). If ClawX cited: evidence verifiable against independent witness/reviewer, not CAIN-hosted CAIN-signed registry.

### Claim 8 — Universal governance (currently NOT ESTABLISHED)
- [ ] Requires (1) concrete falsifiable scope definition; (2) multiple real external RSI engine integrations; (3) enforcement boundaries holding against same-user and administrator attackers; (4) independent outside verification. Not achievable by documentation/draft standard alone.

## Track 3 — Scientific RSI & Independent Replication (Claim 7)

### To move Claim 7 from NOT ESTABLISHED to PASS
- [ ] Remove fixed-seed determinism artifacts (S13-F06,F07): correct `REPRODUCIBILITY.md` (default salt `RSIX-2026-12-18`, hardcoded seeds `[11..55]`, `[7,8]` reproduce identical sealed scores) and report multi-salt distributions plus adoption-vs-sealed disagreement rate (3/121 fresh-seed adoptions lowered sealed score in Scan 13).
- [ ] Pre-registered, adequately powered protocol (S13-F08,F09): lock hypotheses, sample sizes (note n=5 lineages has exact sign-flip p-value floor 0.0625), multiplicity controls, and compute budgets before execution.
- [ ] Clear all three control bars simultaneously with statistically significant positive second-order/recursive improvement across generations that beats: (1) fixed improver (Scan 13 fresh repeat: -0.0023 [-0.0057,+0.0012]); (2) blind/random proposals (Scan 13 fresh repeat: +0.0025 [-0.0014,+0.0065]; second-order vs blind -0.0014 [-0.0037,+0.0009]); (3) equal/extra-compute (2x/4x) runs of original improver (Scan 13: 2x beat learning by -0.0048 held-out, -0.0068 in recursion).
- [ ] True independent scientific replication (L5): independent outside team replicates effect on independently authored, non-CAIN task families (re-running CAIN scripts on CAIN synthetic tasks is independent re-run, not independent scientific replication).

## IP boundary (must remain explicit)
FIRME AI Proprietary IP Protection Directive (`cain/ksr81r`, `cain/meta_v3`, `cain/rsi42`, and 439 withheld Superorganism bundles) remains fully respected: none of those private assets need to be made public to pass Track 1 (C1–C3, Overall) or Track 2 (Claims 1–6); they remain explicitly marked NOT TESTED unless separately submitted under controlled-access S1/S2 review.

## Public wording rule (must hold for Scan 14)
Strongest defensible description (Scan 13 §6.7):
> "CAIN-42 RSI-X is an experimental, cryptographically governed improvement loop. On its own synthetic tasks it produces reproducible first-order solver gains that replicated with fresh seeds in a commissioned third-party re-run; on an unmerged branch, campaigns start only with a signed single-use approval on every tested path, with disclosed gaps. Recursive self-improvement, independent approval, external-engine governance and universal RSI governance are not established."

Do not claim: "fully certified", "fully verified", "security certified", "independently replicated" (scientific), AGI established, RSI established, universal governance established.
