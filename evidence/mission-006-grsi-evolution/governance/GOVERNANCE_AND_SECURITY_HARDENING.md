# 10. Governance and security

**On its branch the first engine refuses to compute without an approval. This is not true everywhere,** so "no authorization, no execution" is a rule under construction, not an established property.

## Attacks run in this mission

Each in a throwaway copy, at most one task computed. Raw output: `security/redteam/redteam_results.json`.

| | Attack | main | PR 11, PR 12 | PR 13 and work package 1 |
|---|---|---|---|---|
| RT-01 | Call the evaluator directly | NOT PREVENTED | NOT PREVENTED | refused |
| RT-02 | Same call in a frozen engine copy | - | - | **NOT PREVENTED** |
| RT-03 | Replace the check in memory | - | - | **NOT PREVENTED** |
| RT-04 | Edit the check as the same user | - | - | **NOT PREVENTED** |
| RT-05 | Invent environment variables | - | - | refused |
| RT-06 | Start through a link to an allowed check | - | - | refused |

| | Attack on the script gate of the PR 12 line | Before | After work package 2 |
|---|---|---|---|
| RT-07a | Start without approval | refused | refused |
| RT-07b, c | **Make an own key and approve yourself** | **NOT PREVENTED** | refused |
| RT-07d | Add the own key in a local commit first | - | NOT PREVENTED, but the receipt names a commit nobody reviewed |

RT-02 to RT-04 were known and disclosed before. **RT-07b is new.**

## Attack classes and their tests

PR 13 line, 120 tests passed on work package 1.

| Class | Result |
|---|---|
| Direct calls, other launchers, disguises, borrowed campaigns | refused |
| Wrong repository, commit, tree, target, arguments, protocol, compute limit | refused |
| Replay, simultaneous starts, race inside the transaction | one start at most |
| Expired, revoked, forged, malformed tokens | refused |
| Crash, SIGKILL, restart at many points | token stays used, end is recorded |
| Gate files damaged or missing | nothing starts |
| Background or scheduled start | none found |
| Wrong tenant | NOT APPLICABLE: RSI-X has no tenants |
| Administrator of the machine | **not stopped** |

## Separation of roles

| Role | Program part | Person today |
|---|---|---|
| Proposes | engine | software |
| Approves | signature | nobody is listed: 0 approvers |
| Executes | launcher | operator |
| Witnesses | witness process | nobody is listed: 0 witnesses |
| Verifies | offline verifier | anyone |
| Adopts | second signature, PR 12 | operator, with test keys |

**A witness on the same machine is not independent custody.**

## What to do, in order

1. One gate for all lines, on `main`.
2. Frozen copies into one hashed archive.
3. Named approver and witness on other machines.
4. The engine under a user account that cannot change gate, evaluator or ledger. Only this stops RT-03 and RT-04.
5. MCPGate as an outside enforcer, after 1 to 4.

[Overview of this package](../README.md)
