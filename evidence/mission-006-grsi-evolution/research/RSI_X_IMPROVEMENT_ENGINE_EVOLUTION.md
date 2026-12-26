# 3. The improvement engine: why it stalls and what to change

**The engine stalls because its candidates stop getting better, not because its exam gets too strict.** This comes from a new analysis of stored data: 16 lineages, 6 generations, 6 arms. It is exploratory.

## What the data show

Arms recursive, fixed and scrambled, each distinct candidate counted once.

| Generation | Mean exam gain of the candidate | Real spread between candidates | Chance to pass if the true gain is 0.005 |
|---|---|---|---|
| 1 | 0.0081 | 0.0066 | 43% |
| 2 | 0.0045 | 0.0041 | 51% |
| 3 | 0.0043 | 0.0043 | 55% |
| 4 | 0.0019 | 0.0037 | 50% |
| 5 | 0.0010 | 0.0027 | 43% |
| 6 | 0.0018 | 0.0027 | 45% |

- **After three adoptions, candidates gain 0.0003 on average.** Before the first they gained 0.0087.
- **Few good ones are lost.** Refused candidates had an estimated true gain of only 0.0004 to 0.002.
- **The search runs into its walls.** A third of all final settings are at 0 or 1.
- **Two bigger levers exist:** twice the compute still beats six generations of learning, by 0.0029.

## Failure types checked

| Failure | Finding |
|---|---|
| Stagnation, shrinking returns | **Yes**, see above |
| Loss of variety | **Yes.** Spread falls by more than half |
| Repeated rediscovery | Limited by design: a known candidate is not taken twice in one generation. Across generations NOT MEASURED |
| Benchmark overfitting | No sign: held-out families gain 0.0146 against 0.0186 on known ones |
| Evaluator exploitation, reward hacking | None found. Tasks are drawn after the candidate is fixed. The user of the machine could still change the evaluator |
| Harmful inheritance | None found. Scrambled knowledge works as well as learned knowledge |
| False attribution | **Found earlier and corrected:** in the first engine a changed name alone changed the score |
| Compute | One lineage costs about 13,600 searches |

## Changes, in order

| | Weakness | Change | Success is | State |
|---|---|---|---|---|
| 1 | Candidates come from 18 fixed settings | **Let the improver build its own search moves**, nine numbers each | Better than settings alone and than blind search on held-out families, equal compute | Built, 12 tests pass. **Experiment not run: it needs the owner's signature** |
| 2 | Settings end at the edge | Wider or changing ranges, restarts from other lineages | Fewer at the edge and higher final gain | Not started |
| 3 | Learning costs too much | Reuse stored outcomes. LSD saw 15 times less compute that way, on its own tasks | Same gain with half the searches | Not started; the LSD result has not been tested here |
| 4 | Knowledge adds nothing visible | Record why a candidate failed, by task family | Learned beats scrambled | Not started |

**No change to the search itself was made in this mission.** None could have been shown to help without a new run. What was changed are two governance defects, see document 13.

The program for change 1 has been fixed since commit `81997efbba362594f9afb9143348e669a058073a`: `operators.py`, 10 lineages, 4 generations, 3 arms, one run. The gate asks for a signature of the approver, and the assistant did not make one.

[Overview of this package](../README.md)
