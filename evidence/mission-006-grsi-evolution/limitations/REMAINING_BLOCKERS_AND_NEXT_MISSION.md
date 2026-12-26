# 18. Blockers and next mission

## Only the owner can decide

| | Decision | Why it matters |
|---|---|---|
| 1 | Merge order of PR 11 to 13 and the two repairs | main has no gate |
| 2 | Withdraw the Mission 002 verifier patches P0.1 and P0.3 | they refuse honest logs |
| 3 | Name an approver and a witness, on other machines | today no campaign can start |
| 4 | Sign the search-moves experiment | the best idea for a better engine waits for it |
| 5 | Confirm 0.005 as the smallest worthwhile gain | fixes the size of the confirmatory test |
| 6 | Archive the two frozen engine copies | closes 24 open files |

## Request for the experiment, ready to sign

- **Action:** run `evidence/rsix/stage20/stage20.33-meta-learning/operators.py run` once.
- **Commit:** work package 2, `faca0ecb`, plus one reviewed commit that adds the approver's key to the list. `operators.py` is unchanged since `81997efb`, when it was fixed; that older commit has no gate and must not be used to start.
- **Limit:** 10 lineages, 4 generations, 3 arms. No adoption, no repeat, everything kept.
- **How:** the first start writes a request. The approver signs it on another machine with `scripts/sign_approval.py`.

## Open scientific and security limits

- Second order, recursion and compounding: not established. Outside replications: 0.
- Same user, same machine: code in the process can get past the gate.
- Two gates, two ledgers. MCPGate and ClawX are not connected.
- A witness log cut at its end is noticed only with a head kept elsewhere.
- Library versions are not checked before inheriting.
- NOT RUN: 212 further mutation tests, second-language verifier, Scan by outsiders of the new commits, IMPROVER-1 and LSD reruns.

## Next mission

**One code line with one gate, then the search-moves experiment.** Merge the engine of PR 12 and the gate of PR 13 so that every stored result still repeats exactly. Then run the signed experiment. If moves built by the improver do not beat blind search, change the task world before spending the 60 lineages.

[Overview of this package](../README.md)
