# Publication Authorization Checklist (human review required)

## Already done (explicitly requested "update github...")
- [x] Pushed Scan 13 evidence + Scan 14 prep to `cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW` main (commit `842569dbf7044846163bac33bec5d7d93703fc8e`).
- [x] Pushed portal README status alignment to `cainstudio/cain-42-agi-rsi-portal` main (commit `945c653`).

## Proposed (NOT executed) — requires explicit human authorization
- [ ] Push 1-file manifest consistency fix to overview: `scan13/LOCAL_EVIDENCE_MANIFEST.sha256` (local change only; no other files).
- [ ] Update GitHub repo descriptions (metadata): `CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW` and `cain-42-agi-rsi-portal` to align with Scan 12/13 (D1/S13-F10).
- [ ] Patch stale banners/descriptions in `cain-42-mcpgate`, `cain42-governance-attack-suite`, `cain-42-external-review-ledger` (clone, edit, PR/push only after review).
- [ ] Decide whether to publish V3.2 continuation/review packages publicly; perform secret/proprietary review; choose destination; then authorize copy/push.
- [ ] Create/rename any repo (e.g. `cain-42-governed-rsi-evidence`) only if needed — overview repo already serves as authoritative evidence destination.
- [ ] Any release/tag/deploy/public-doc push beyond above.

## Explicitly forbidden without separate human decisions
- [ ] Approve AD-01..AD-14 / sign D-012 / provision TOOL-01.
- [ ] Modify production engines / frozen evidence / Scan 10-13 artifacts.
- [ ] Merge PR #13.
- [ ] Publish proprietary source/keys/tokens/confidential data.
- [ ] Change V3.2 gate status from BLOCKED_PENDING_APPROVAL.
