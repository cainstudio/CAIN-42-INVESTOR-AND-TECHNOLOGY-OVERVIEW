# 6. Controls with equal compute

**One unit is one search: 324 task runs.** The evaluator counts, not the improver.

| Learned improver minus | Difference, 16 lineages | Holm p | Compute equal? |
|---|---|---|---|
| Original | +0.0182 [+0.0157, +0.0207] | <0.001 | per task yes; learning cost extra |
| Random candidates | +0.0056 [+0.0025, +0.0087] | 0.009 | yes |
| No inheritance | +0.0050 [+0.0013, +0.0086] | 0.045 | yes |
| Frozen parent | +0.0045 [+0.0005, +0.0086] | 0.095 | yes |
| Scrambled settings | +0.0021 [-0.0016, +0.0057] | 0.31 | yes |
| Fixed improver | +0.0018 [-0.0008, +0.0044] | 0.31 | yes |
| Stopped after generation 1 | +0.0109 [+0.0068, +0.0150] | <0.001 | **no** |
| Original, 2x compute | **-0.0029** [-0.0047, -0.0011] | 0.018 | twice per task |
| Original, 4x compute | **-0.0151** [-0.0172, -0.0130] | <0.001 | four times per task |

## What "equal" leaves out

- **Learning:** about 13,600 searches per lineage. Always report it beside the gain.
- **Exams:** part of the learning cost.
- **Development by people:** not measured, and favours the learned arms, since the search space was designed with experience.
- **Wall-clock time and memory:** NOT MEASURED in the stored rows. A new run should record both.

## Rule for new experiments

Same number of task runs per arm, checked from the rows after the run. One lineage that differs makes the experiment `INVALID_EXPERIMENT`, not "corrected".

[Overview of this package](../README.md)
