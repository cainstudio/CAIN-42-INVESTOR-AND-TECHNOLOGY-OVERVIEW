# 12. Acceptance gate for a new generation

**A generation is adopted only if all twelve points hold and a person with authority signs.** One failed point stops it.

| | Requirement | Checked by | Failure gives | In code today |
|---|---|---|---|---|
| G1 | Source: repository, commit, tree | token, receipt | BLOCKED_AUTHORIZATION | PR 13 |
| G2 | Proposal unchanged, right parent | proposal hash | INVALID_EXPERIMENT | PR 12 |
| G3 | Valid approval to start | signature, single use | BLOCKED_AUTHORIZATION | PR 13, PR 12 |
| G4 | Ran only through the gate | permit | BLOCKED_AUTHORIZATION | PR 13, first engine only |
| G5 | Valid receipt, witness log intact | offline verifier | BLOCKED_AUTHORIZATION | PR 13, work package 1 |
| G6 | Protocol frozen before the data and followed | hash and date | INVALID_EXPERIMENT | PR 13 |
| G7 | Compute counted and equal | recount from rows | INVALID_EXPERIMENT | partly |
| G8 | Beats every mandatory control | `experiments/analysis/adoption_decision.py` | REJECT or INCONCLUSIVE | **prototype** |
| G9 | Security and regression tests pass, no protected group loses | suites, same program | REJECT or REQUIRES_REVIEW | tests yes, groups prototype |
| G10 | Lineage complete | lineage record | INVALID_EXPERIMENT | partly |
| G11 | All evidence present | manifest | INVALID_EXPERIMENT | per study |
| G12 | Adoption signed by another person | second signature | BLOCKED_AUTHORIZATION | PR 12, but one person so far |

## Order of the decision

1. Approval missing: `BLOCKED_AUTHORIZATION`. **Good results do not matter then.**
2. Experiment broken: `INVALID_EXPERIMENT`.
3. A worthwhile gain is ruled out, or a protected group loses: `REJECT`.
4. Not settled: `INCONCLUSIVE`.
5. All fine, but a warning is open: `REQUIRES_REVIEW`.
6. Otherwise `ACCEPT`. This means eligible. The program adopts nothing.

## Tested

- 28 cases, each changing one thing in a clear ACCEPT, gave the expected outcome.
- 96,000 simulated experiments, see document 7.

**Today's improver would get `BLOCKED_AUTHORIZATION`:** no frozen protocol, no approver, no second person. On the numbers alone it would not be accepted either, because it does not beat blind search.

The gate is not connected to the engine. Connecting it changes how adoption works and should come after the two code lines are one.

[Overview of this package](../README.md)
