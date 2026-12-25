# M002-P0-08 Threat and Rollback Assessment

| Patch proposal | Threat addressed | Risk of patch | Compatibility | Rollback | Approval |
|---|---|---|---|---|---|
| Unify gate on main (P0-01/02) | Unauthorized execution on main/frozen copies | May break existing scripts; needs migration path | Affects RSI-X entrypoints | Revert commit/merge | Human code approval + CI |
| Close frozen-copy bypass | P8 ungoverned execution | Could break historical experiment reproduction | Keep copies as data/read-only, not executable | Restore copy with explicit non-prod marker | Human approval |
| OS/host isolation for governor | P7/P9 same-user bypass | Operational complexity | Requires deployment model change | Revert to supervised mode | Human + infra approval |
| Verifier strict seq validation (B1) | Witness reorder/duplicate rollback hiding | May reject malformed legacy logs | Versioned verifier behavior needed | Revert verifier; keep old evidence labeled | Human approval |
| Prompt-firewall fixes | Prompt injection/separator evasion | False positives on benign text | Must pass benign cohorts | Revert/tag rollback | Human + release approval |
| Fail-closed guard | Fail-open execution | Availability impact if over-broad | Needs careful error taxonomy | Revert guard | Human approval |
