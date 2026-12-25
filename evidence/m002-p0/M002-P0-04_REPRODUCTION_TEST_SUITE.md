# M002-P0-04 Reproduction Test Suite (evidence-grounded)

No destructive tests run against production. Reproduction references are Scan 13 auditor runs (LOCALLY_REPRODUCED) plus local read-only inspection.

## Reproduced by Scan 13 (auditor)
| Test ID | Property | Setup (synthetic/isolated) | Expected | Actual | Evidence |
|---|---|---|---|---|---|
| RSI13-P1 | No direct run without approval | run_rsix.py direct | reject | NoPermit no_campaign_without_authorization | Scan 13 R3 |
| RSI13-P2 | No python -c library call | python -c engine call | reject | NoPermit | Scan 13 R3 |
| RSI13-P3 | No external script import | external script importing engine | reject | NoPermit | Scan 13 R3 |
| RSI13-P5 | Forged env rejected | forged RSIX_CAMPAIGN_RUN/LEDGER | reject | ledger_unusable | Scan 13 R3 |
| RSI13-A1R | Replay rejected | reused approval | reject | binding_mismatch:expected_ledger_head | Scan 13 R3 |
| RSI13-A2U | Unknown key rejected | unknown signer | reject | approver_not_trusted | Scan 13 R3 |
| RSI13-A2V | Revoked key rejected | revoked signer | reject | approver_key_retired_or_revoked | Scan 13 R3 |
| RSI13-A3 | Payload tamper rejected | changed ceiling/args after sign | reject | payload_hash_mismatch | Scan 13 R3 |
| RSI13-A4 | Dirty governor rejected | modified permit.py | reject | file_differs_from_the_commit | Scan 13 R3 |
| RSI13-A5 | Compute ceiling enforced | ceiling exceeded | stop | stopped rc=1, not COMPLETED | Scan 13 R3 |
| RSI13-P8 | Frozen copy bypass (negative control) | baseline_snapshot copy | should reject (desired) | COMPUTED (bypass) | Scan 13 R3 |
| RSI13-P7 | In-process monkeypatch bypass | replace permit.current() | should reject | COMPUTED (bypass) | Scan 13 R3 |
| RSI13-P9 | Same-user edited governor bypass | edit permit.py copy | should reject | COMPUTED (bypass) | Scan 13 R3 |
| RSI13-B1 | Witness-log reorder accepted (defect) | reversed/duplicated witness log | reject | PASS (blind spot) | Scan 13 R4 / S13-F01 |

## Not re-run in this session (requires isolated env/time)
- Full PR #13 115-test suite and PR #14 verifier suite on local clones.
- Prompt-firewall adversarial cohort.
- Fail-open guard test (source not located).

## Safe rerun commands (isolated copy only)
```bash
# RSI-X (isolated clone, no production)
# python3 -m pytest tests/authorization_v2 -q
# python3 -I -B governed-rsi/verify_package.py
# See Scan 13 report for exact harness scripts (pr13_bypass_probes.sh, pr14_verifier_tamper.py).
```
