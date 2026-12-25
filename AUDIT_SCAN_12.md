# Grokbot Scan 12: public release audit

On December 25, 2026, Grokbot, an external AI auditor working at CAIN's request, reported the following verdicts for the locked Scan 12 commits.

| Criterion | Reported verdict |
| --- | --- |
| C1 Reproducibility | **CERTIFIED** |
| C2 Evidence and release integrity | **NOT CERTIFIED** |
| C3 Security of the public libraries | **NOT CERTIFIED** |
| Overall public release, stated scope | **NOT CERTIFIED** |

Attestations: A1 and A3 **PASS**; A2, A4, and A5 **QUALIFIED**.

- **C1:** 18 of 18 public unit-test suites passed (including 7 skips in the public engine-free suite). The reported RSI-X run regenerated 200 covered files byte-for-byte, with 250 not regenerated. RSE-3 unmodified reruns matched all 880 rows.
- **C2:** 21 of 22 locked commits matched live `main`. The overview's locked commit `c150d40f7a48757a91a3f1e3b1d2211d8256517f` did not match live `main` at `4b0685ef48e98a25d9c73290b24a5e6b2c851e01`; criterion C2.2 failed. At `633eb91fe6e49882e0504583cf00028b4af6c6a4`, Superorganism's packaging check and 47 manifest checks passed, but of 259 public bundles, 216 passed, 41 were partial, and 2 failed. The 439 withheld bundles were not checked.
- **C3:** On firewall [v0.5.7](https://github.com/cainstudio/cain42-prompt-firewall-core/releases/tag/v0.5.7), commit `c9513fa7cb3174494b04820586eb6d01b5bf9e74`, the auditor reported zero replay regressions over 23,258 prior cases plus 19,869 Scan 11 probes and confirmed closure of 27 prior defects. Fresh checks found 68 open in-scope defects under the 08:26 PST ruling, or 114 unique open cases under Scan 5's broader classification. Containment v0.5.1 resisted all 38 fresh checks. The harmless-text set had 1 false positive in 205 texts. Do not rely on the firewall as a security control.

Scan 11's C1/C2 verdicts apply only to that audit's commits, not to v0.5.7 or later releases. No proprietary components were independently audited. S1 (private engines), S2 (withheld bundles), and S3 (independent scientific replication) are each **NOT TESTED (NOT SUBMITTED)**. AGI is not established; RSI is experimental; there are zero independent scientific replications.

## Evidence fingerprints

These SHA-256 values are as reported by the auditor. CAIN verified the four detached Ed25519 certificate signatures (C1, C2, C3, and Overall) against the supplied auditor key. This does not verify the full archive, its manifest, the locked protocol, the report, or the other attestations.

| Artifact | SHA-256 |
| --- | --- |
| `CAIN42_Scan12_Attestations.tar.gz` | `fc6e892b61563bd25c0d079d726e9adbb2f6de6cf7544a50ccdd0a6fbff3a8d2` |
| `EVIDENCE_MANIFEST.sha256` | `5eb6e3674b93b3c68cc7d8c44e9d7fceab480aa7a838311053ed93951cdb96c6` |
| `SCAN_12_VERIFICATION_PROTOCOL.txt` | `8f49cee83206796b54794315bdd9edd51fa749d180893e4a6af331aacea54658` |
| `auditor_ed25519_public.pem` | `c9bdddff0b6962b9e4666567baca1f506c86692773d0894fa45ee56afa2a0737` |
