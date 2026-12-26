# 13. What was changed in the code

Two defects repaired, each on its own branch. Neither makes RSI-X smarter. Both make its records harder to fake.

## How they were chosen

Scores 1 to 5, judged by the author.

| Candidate | Science | Security | Reliability | Low risk | Can be undone | Possible now | Sum |
|---|---|---|---|---|---|---|---|
| **Witness log check** | 2 | 5 | 5 | 5 | 5 | 5 | **27** |
| **Approver key from a reviewed list** | 2 | 5 | 4 | 4 | 5 | 5 | **25** |
| Search moves experiment | 5 | 1 | 3 | 4 | 5 | 1, needs a signature | 19 |
| One gate for all lines | 3 | 5 | 4 | 1 | 2 | 2, needs a decision | 17 |
| Archive for frozen copies | 1 | 4 | 3 | 2 | 3 | 2, needs a decision | 15 |

## Work package 1: witness logs

| | |
|---|---|
| Base, result | `776cfb005f0fd56905a605ad241145d3ea16e0c6`, `96e356f2de092576c16a1344beddf93ea5c5853a` |
| Weakness | Reversed, repeated or changed witness logs passed |
| Change | The verifier checks number, chain, signature and order of the whole log. New option `--witness-head` |
| Files | `verification/campaign_receipt_verifier.py`, `scripts/campaign_witness.py`, new `tests/authorization_v2/test_witness_log.py`, workflow, and generated lists of hashes |
| Tests | 120 of 120 attack tests, 32 release tests, `quick_verify.sh` 4 of 4 |
| Are the tests real? | Each of the 5 new checks was removed once. A test failed 5 of 5 times. The other 212 listed changes were NOT RUN |
| Before and after | 5 of 5 forged logs passed before, 0 of 5 now. 4 of 4 honest logs pass |
| Undo | `git revert 96e356f2` |

The base contains one earlier unpublished commit, `776cfb0`: orderly refusal of odd input, random-input tests, and the tool that tests the tests.

## Work package 2: who may approve a script

| | |
|---|---|
| Base, result | `76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3`, `faca0ecb8b923e81ffd780adb6e5ed2d804f4688` |
| Weakness | The person who starts a script named the approver's key. An own key and signature were enough |
| Change | The key must be on a list, read from the running commit. The list is empty, so **no script starts until the owner adds a key** |
| Files | `improver/governance/entry.py`, new `script_approvers.json`, `tests/governance/test_script_approval.py` |
| Tests | 603 passed, 38 of them for this gate, 10 new; release tests 33 passed |
| Are the tests real? | Both places of the check were removed once. Tests failed both times |
| Before and after | Self-approval started the script; now refused |
| Not covered | a local commit that adds a key; direct calls; `run_rsix.py --approver production`; `manager.py`, whose key is fixed by its frozen protocol |
| Undo | `git revert faca0ecb` |

`quick_verify.sh` refuses this branch and also unchanged PR 12, because without `--commit` it accepts only the version on `main`.

## Decision prototype

`experiments/analysis/adoption_decision.py`, see document 12. Not connected.

[Overview of this package](../README.md)
