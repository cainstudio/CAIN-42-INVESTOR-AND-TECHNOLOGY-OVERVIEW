# Mission 008: a checkable manifest for every governed run

**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · SECOND-ORDER RSI: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATIONS: 0**

26 December 2026. The project's own work, not checked by anyone outside. No experiment was run, and no approval was given.

**A gap was found and closed.** An approved program could take its numbers from an old, unguarded copy of the engine. Nobody counted that work, and the receipt still passed. Now those copies are out of reach in a governed run, and every run gets a manifest that can be worked out again from the signed evidence.

Code: [pull request 18](https://github.com/cainstudio/cain-42-rsi-x/pull/18), a draft, commit `c844efe12456120055f9aec10a0e6b32b1428d13`. Not merged.

## Before and after

| Attack | Before, `eb091e36` | Now, `c844efe1` |
|---|---|---|
| Approved program imports an engine copy | Receipt PASS with 0 evaluations counted | Program fails: the copy is not there |
| Same by file path or in a subprocess | Same gap, not run separately | Fails |
| Engine copy as the campaign's target | Accepted | Refused before the approval is used |
| Program makes up a number, nothing counted | Same gap, not run separately | `INVALID_EXPERIMENT` |
| Result file improved afterwards | Refused | Refused |
| Any checked field of the manifest changed | No manifest existed | Refused, every field tried |

Raw output: [before](raw/before.json), [all attacks](raw/attack_results.jsonl).

## The manifest

| Part | Where it comes from | Can it be checked later? |
|---|---|---|
| Source, permission, configuration, limits, outcome, evaluation count | Receipt, ledger and Git | Yes |
| `reported`: dataset, seed, candidates, result, interval | The program | Unchanged since the run, yes. True, no |
| `measured`: processor time, memory, processor | The launcher | No |

- A value nobody recorded is `{"unavailable": "reason"}`. It is never guessed. Graphics processor time is never measured today.
- [Schema](rsix.experiment_manifest.v1.schema.json) · [example](raw/example_manifest.json), a test run with invented results · [answer of the checker](raw/example_check.json)

## Decision after each run

| Decision | When |
|---|---|
| `BLOCKED_AUTHORIZATION` | Permission or its evidence is missing |
| `INVALID_EXPERIMENT` | Contradiction, rehearsal, not completed, over the limit, nothing counted, or a confirmatory run leaves out what it must report |
| `REQUIRES_REVIEW` | Valid run. The answer lists what people still have to judge |

**It never says `ACCEPT`.** Equal compute, controls and adoption need a frozen analysis plan and a second person. The code has neither.

## Why a mode switch is not enough

A second approach, in [pull request 17](https://github.com/cainstudio/cain-42-rsi-x/pull/17), blocks the retired evaluator when an environment variable says "governed". Tested on a copy of that work:

| Attack | Stopped? |
|---|---|
| Direct call with the variable set | Yes |
| Variable not set | **No** |
| Program removes the variable | **No** |
| Second engine copy | **No** |
| Release gate given evidence files that do not exist | **No, it says ACCEPT** |

It also changes the retired evaluator's file. An older check recognizes that evaluator by its hash and no longer does, so two CI jobs fail. The two approaches are for different branches. [Output](raw/environment_switch_probe.json)

## Tests

| Check | Result |
|---|---|
| Attack suite | 140 passed: 120 earlier, 20 new. [Parts](raw/attack_suite.txt) |
| Release tests, pinned files, rename test | 32 passed, 408 entries match, passed |
| `quick_verify.sh` | 4 of 4 |
| Remove one new check, 7 times | All 7 noticed. One was missed at first, so a direct test was added. [Record](raw/removed_checks.txt) |
| Other listed removals (212) | NOT RUN |

```bash
git clone https://github.com/cainstudio/cain-42-rsi-x && cd cain-42-rsi-x && git checkout c844efe12456120055f9aec10a0e6b32b1428d13
python3 -B -m pytest -q tests/authorization_v2/test_experiment_manifest.py   # needs pytest, git, openssl, Linux; about a minute
bash quick_verify.sh --commit c844efe12456120055f9aec10a0e6b32b1428d13
```

## Still open

- **Mixed numbers.** A program that has some work counted and invents the rest, or takes an old engine out of the Git history, gets `REQUIRES_REVIEW`. Only reading the program finds that.
- **Outside the launcher** the copies still calculate. They get no receipt.
- **Same user, same machine:** code inside the process can switch off the gate.
- **Other branches:** `main`, the engine of PR 12 and the Stage 19 line do not have this gate. Their campaign programs were not moved.
- **No campaign can start:** nobody is listed as approver or witness.

## Acceptance

| | Requirement | Status |
|---|---|---|
| 1 | Campaign programs run only through the governed path | PARTIAL: both programs on this branch; other branches not |
| 2 | Full manifest schema | PASS |
| 3 | Command-line validator | PASS |
| 4 | Wrong manifests are refused | PASS |
| 5 | Copied evaluators, subprocesses, other entry points tested | PASS, with the limits above |
| 6 | Checks before and after a run in the real runner | PASS |
| 7 | Complete acceptance decision for a new generation | PARTIAL: no controls, no adoption |
| 8 | Better improver, second order | NOT_RUN: needs a signed experiment |
| 9 | Checked by someone outside | NOT_RUN |

## Of the 42 stages, what changed

| Stage | Status | Reason |
|---|---|---|
| 5 Complete run records | LOCALLY_VERIFIED, as before | Each run now also has a manifest |
| 25 No start without approval | PARTIAL, as before | Only on this branch |
| 26 Frozen copies closed | NOT_STARTED → PARTIAL | Out of reach in governed runs, still in the repository |
| 13, 31, 37 to 42 | No change | No new run, no outside check |

**Next:** one code line with this gate and the engine of PR 12, then the signed search-moves experiment.
