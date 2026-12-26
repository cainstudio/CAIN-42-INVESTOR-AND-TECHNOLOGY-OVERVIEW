# 4. Second-order improvement

**Not established.** Improvers that learned are better than the original improver. They are not shown to be better than a fixed improver or than blind search at finding new improvers.

## Five measures, kept apart

| Measure | Definition | Result | Reading |
|---|---|---|---|
| **First order** | Solvers found by the learned improver against the original, equal compute per task | +0.0182 [+0.0157, +0.0207] | Positive, exploratory |
| **Second order** | Improvers found by the learned improver against those found by blind search | +0.0012 [-0.0019, +0.0042] | **Not shown** |
| **Transfer between generations** | With inheritance against without | +0.0050 [+0.0013, +0.0086], Holm p 0.045 | Positive, exploratory |
| **Recursion** | Each improver finds the next, against a fixed improver doing all the searching | three runs together +0.0012 [-0.0022, +0.0045] | **Not shown**, and the runs disagree (p 0.023) |
| **Compounding** | Gains that keep growing | gain per generation falls from 0.0081 to 0.0018 | **Not shown; the data point the other way** |

16 lineages, 95% intervals, synthetic tasks. The third run of the recursion row was made by Grokbot in Scan 13 with fresh seeds, at our request.

## Can RSI-X do these twelve things?

| | Ability | Answer |
|---|---|---|
| 1 | Find weaknesses in its own method | No. People do. It explains single generations |
| 2 | Generate other methods | Yes, inside 18 settings. New search moves: built, not run |
| 3, 4 | Compare them and choose by evidence | Yes, by an exam on 180 new tasks |
| 5 | Measure search efficiency | Yes: learning equals about 1.8 times the compute [1.72, 1.92] |
| 6 | Measure candidate quality | Yes |
| 7 | Measure generalization | Partly: new families from the same generator |
| 8 | Notice failing strategies | Partly: it counts them, and nothing changes by itself |
| 9 | Learn from refusals | Mechanism works, value not shown |
| 10, 11 | Keep and pass on good strategies | Yes, through the ledger |
| 12 | Show that successors improve the process itself | **No** |

## The price of learning

One lineage spends about 13,600 searches to learn. It pays back after about 16,650 solved tasks [14,900, 18,900]. This assumes that gains between tested compute levels follow a straight line on a doubling scale.

## The deciding test

Improvers grown for six generations against the original **and** against blind search, 60 lineages, rule fixed first. If the true gain is 0.0025, the rule would usually reject today's engine (96% of simulated experiments at the observed spread). **Improve the engine first (document 3), then spend the confirmatory run.**

[Overview of this package](../README.md)
