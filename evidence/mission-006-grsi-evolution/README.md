# Mission 006: governed recursive self-improvement, evidence of 26 December 2026

**CAIN-42 is an AGI research and development platform by FIRME AI CORPORATION.** This folder shows what its research system RSI-X can do today, what it cannot do, and what was repaired.

> AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · FULL, SECOND-ORDER AND COMPOUNDING RSI: NOT ESTABLISHED · LEVEL E: NOT ESTABLISHED · INDEPENDENT SCIENTIFIC REPLICATIONS: 0

## In short

1. **A governed improvement loop runs from end to end,** on a branch, on one machine, with one person holding all keys.
2. **Learned improvers beat the original one** with equal compute per task: +0.0182 [+0.0157, +0.0207], exploratory, synthetic tasks.
3. **Self-improvement of the improver is not shown.** Learned improvers do not clearly beat blind search, and twice the compute still beats learning.
4. **Why it stalls:** its candidates get worse with each generation. The exam is not the main cause.
5. **Two holes were found and closed:** forged witness logs passed the verifier, and a person could approve their own script. Both repairs are pull requests, not merged.

Everything here was made and tested by the project itself, with AI assistance. No certificate covers it.

## Read

| | |
|---|---|
| 1 | [Repositories and commits](baseline/AUTHORITATIVE_REPOSITORY_BASELINE.md) |
| 2 | [The architecture that exists](architecture/ACTUAL_GRSI_ARCHITECTURE.md) |
| 3 | [Why the engine stalls, and what to change](research/RSI_X_IMPROVEMENT_ENGINE_EVOLUTION.md) |
| 4 | [Second-order improvement](research/SECOND_ORDER_GRSI_RESEARCH.md) |
| 5, 6, 7 | [Protocols](experiments/EXPERIMENTAL_PROTOCOLS.md) · [controls](experiments/COMPUTE_MATCHED_CONTROLS.md) · [statistics](experiments/STATISTICAL_ANALYSIS.md) |
| 8 | [Negative results and failures](limitations/NEGATIVE_RESULTS_AND_FAILURES.md) |
| 9 | [Generational inheritance](generations/GENERATIONAL_INHERITANCE.md) |
| 10, 11 | [Governance and security](governance/GOVERNANCE_AND_SECURITY_HARDENING.md) · [evidence integrity](verification/EVIDENCE_INTEGRITY_AND_VERIFICATION.md) |
| 12 | [Acceptance gate](generations/GENERATION_ACCEPTANCE_GATE.md) |
| 13 | [What was changed in the code](implementation/IMPLEMENTED_ENGINEERING_IMPROVEMENTS.md) |
| 14 | [42 stages](manifests/CAIN42_42_STAGE_GRSI_ROADMAP.md) |
| 16 | [Public claims with their limits](manifests/PUBLIC_CLAIM_REGISTRY.md), [as JSON](PUBLIC_CLAIM_REGISTRY.json) |
| 17 | [What was published where](GITHUB_PUBLICATION_REPORT.md) |
| 18 | [Blockers and next mission](limitations/REMAINING_BLOCKERS_AND_NEXT_MISSION.md) |

## Check it yourself

```bash
sha256sum -c --quiet SHA256SUMS && echo files unchanged
python3 -I experiments/analysis/adoption_decision.py selftest > /dev/null      # 28 cases

# recompute the statistics from the raw rows, needs git and Python 3.10 or newer
git clone -q -b stage20.33-meta-learning https://github.com/cainstudio/cain-42-rsi-x.git rsix
D=rsix/evidence/rsix/stage20/stage20.33-meta-learning
python3 -I experiments/analysis/reanalysis.py $D/explore-arms.json $D/explore-recursion.json | diff - experiments/results/reanalysis.json && echo same numbers
```

The list of hashes shows that files are unchanged since it was written. It does not show who wrote them or that nothing is missing.
