# Scan 10 / 12 / 13 Disclosure (scoped, exact)

## Scan 10 (Grokbot, external AI auditor, 24 Dec 2026) — baseline
- Audited repo: `cainstudio/cain-42-rsi-x`
- Audited commit: `e49e58dd679c0f1297c8a4c00f3d167e4bae0f54`
- C1 Reproducibility: **CERTIFIED**
- C2 Evidence and release integrity: **CERTIFIED**
- C3 Library security: **NOT CERTIFIED** (125 open prompt-firewall cases in `cain42-prompt-firewall-core` v0.5.5)
- Overall release: **NOT CERTIFIED**
- No Scan 11 authorized by owner.
- Scope limit: applies to audited commit/scope, not automatically to later commits or the entire CAIN ecosystem.

## Scan 12 (Grokbot, 25 Dec 2026)
- C1: **CERTIFIED**. C2: **NOT CERTIFIED**. C3: **NOT CERTIFIED**. Overall: **NOT CERTIFIED**.
- Scan 12 stands.

## Scan 13 (Grokbot, 25 Dec 2026) — RSI replication & governance audit (commissioned, disclosed)
- Not a C1/C2/C3/Overall certification scan. R1–R5: **QUALIFIED**.
- Claims: 1/3 QUALIFIED PASS; 2/4/5 PARTIAL; 6/7/8 NOT ESTABLISHED.
- Fresh governed runs improved 40/40 (mean +0.2564). Recursion null replicated (-0.0023). Recursive-vs-random did not replicate (+0.0025, CI crosses 0). PR #14 witness-log reorder blind spot (S13-F01).
- Archive SHA-256: `7b7c7833de18260bd5a7083109eee98c2e6e0f0db06a5997a0c42de52234c225`. Public key SHA-256: `331a9d1ad3de9f078423e60d7d402c255e12e2742a371f55df7e45995527b162`.

## Non-claims
No "fully certified", "fully verified", "security certified", "independently replicated (scientific)", AGI established, RSI established, universal governance established.
