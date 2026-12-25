# M002-P0-06 P0 Verification Harness (plan + existing references)

## Harness requirements (for next authorized dev session)
1. Clean isolated checkout (temp dir/worktree).
2. Baseline source identification (repo/commit/tree).
3. Legitimate authorized execution case.
4. Unauthorized execution rejection cases (P1-P6, A1-A8).
5. Gateway bypass attempts (direct import, frozen copy, env forgery, in-process monkeypatch).
6. Replay attempts.
7. Tampering attempts (payload, ledger, witness log reorder/duplicate/truncation).
8. Crash/recovery/SIGKILL tests.
9. Concurrent execution tests.
10. Evidence generation + SHA-256 manifest.
11. Independent verification of generated artifacts with zero-import verifier.
12. Machine-readable JSON results.

## Existing harness evidence (Scan 13)
- `scripts/pr13_bypass_probes.sh`, `scripts/test_zz_auditor_pr13.py` (auditor, isolated /tmp clone) — LOCALLY_REPRODUCED.
- `scripts/pr14_verifier_tamper.py` — LOCALLY_REPRODUCED.
- CAIN suites: `tests/authorization_v2` (115 pass), verifier 20/20, attack suite 37/37.

## Minimal command skeleton (isolated copy)
```bash
set -euo pipefail
TMP=$(mktemp -d)
git clone <repo> "$TMP/repo" && cd "$TMP/repo" && git checkout <commit>
python3 -m pytest tests/authorization_v2 -q --junitxml=/tmp/p0-authz.xml
python3 -I -B governed-rsi/verify_package.py
# run bypass probes in disposable copy only
```
All runs must record commit/tree/env/timestamps/exit codes/artifact hashes.
