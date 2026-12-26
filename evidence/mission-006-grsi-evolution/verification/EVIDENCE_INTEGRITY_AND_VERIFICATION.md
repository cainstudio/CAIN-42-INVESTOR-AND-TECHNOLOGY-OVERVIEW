# 11. Evidence integrity

| Question | Answered by | Limit |
|---|---|---|
| Has the file changed? | SHA-256 list | says nothing about who made it or what is missing |
| Who approved? | Ed25519 signature | the key was on the same machine |
| In which order? | hash chain in ledger and witness log | none |
| Is something missing at the end? | a head kept somewhere else | **only if someone keeps it** |
| Is the number right? | recomputation from raw rows | same tasks, same authors of the tasks |

## The witness log, repaired

The verifier used to look only at single entries. Work package 1 checks the whole log.

| Witness log | Before | Mission 002 patches | Work package 1 |
|---|---|---|---|
| Honest, one campaign | pass | pass | pass |
| Honest, second campaign in the same ledger (3 cases) | pass | **refused, wrongly** | pass |
| Reversed | **pass** | refused | refused |
| Last entry repeated | **pass** | refused | refused |
| Entry removed, middle or start | **pass** | refused | refused |
| Time of an old entry changed | **pass** | P0.1 pass, P0.3 refused | refused |
| Cut at the end, with an old export | **pass** | **pass** | **pass**, refused with `--witness-head` |

Without `--witness-head`, a PASS now says that a cut at the end was not checked.

## Tested on receipts and ledgers

Changed fields, exchanged or invented receipts, missing files, wrong signatures, duplicate names in JSON, rollback, reordering: refused in `test_evidence`, `test_ledger`, `test_format` and `test_witness_log`. A missing file gives INDETERMINATE, never PASS.

**Two languages:** NOT TESTED. All verifiers are in Python. A second one in another language would find mistakes in the shared text format.

## Trust today

- **Local and repeatable:** yes.
- **Independent:** no. Approver, witness and operator were one person on one machine.
- **Anchored outside:** Git commits on GitHub only. No external witness was started; that needs the owner.
- Scan 13 rated all five evidence points QUALIFIED. It was commissioned by CAIN.

[Overview of this package](../README.md)
