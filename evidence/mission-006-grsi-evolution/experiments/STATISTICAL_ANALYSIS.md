# 7. Statistical analysis

**The unit is the lineage.** Tasks inside a lineage are averaged first, because they share an improver.

| Question | Method |
|---|---|
| Arm against arm | paired difference per lineage, t-interval |
| Several arms | Holm |
| "Better than all mandatory controls" | each must pass; no correction needed for acceptance |
| Many attempts against the same parent | attempt n may use 0.05 / (n(n+1)) of the error |
| Several runs | random effects, and a test whether they agree |
| No effect or too little data? | compare the upper limit with the smallest worthwhile gain |

## New results

**Too few lineages for small gains.** Needed for an 80% chance to beat two controls:

| True gain | Lineages | If the spread is at its upper limit |
|---|---|---|
| 0.005 | 15 to 16 | 32 to 35 |
| 0.0025 | 52 to 56 | 122 to 131 |

**The exam rarely adopts something that is not better.** In simulation with no real gain, 2.5% of lineages adopt at least one in 1 generation, 4.4% in 6, 4.9% in 50. The counter starts again after each adoption, so the limit holds per parent. A programme with many lineages must expect some false adoptions.

**The six-outcome rule behaves as intended**, 2,000 simulated experiments per row, 60 lineages, observed spread:

| Truth | ACCEPT | REJECT | INCONCLUSIVE |
|---|---|---|---|
| no gain | 0% | 100% | 0% |
| better than the original, equal to blind search | 0% | 100% | 0% |
| gain 0.0025 | 4% | 96% | 0% |
| gain 0.005 | 98% | 2% | 0% |
| gain 0.0075, harder tasks lose 0.015 | 0% | 100% | 0% |

Real gains below the smallest worthwhile gain are rejected on purpose.

## Assumptions and limits

- Differences are treated as roughly normal. With 16 lineages this cannot be tested well.
- "True spread" is estimated by subtracting exam noise.
- **Every number here was computed after the data existed.** It can guide a new test, not replace it.

Repeat it: `python3 -I experiments/analysis/reanalysis.py EXPLORE_ARMS.json EXPLORE_RECURSION.json`. Both files are in RSI-X at `76a20dd5`, folder `evidence/rsix/stage20/stage20.33-meta-learning/`.

[Overview of this package](../README.md)
