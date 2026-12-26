# 8. Negative results and failures

Original records stay where they are. This is an index with the lesson of each.

| Date | What was tried | Result | Lesson |
|---|---|---|---|
| 25 Dec | Recursion repeated, 16 lineages | +0.0018 [-0.0008, +0.0044], the first +0.0040 was not confirmed | small effects need more lineages |
| 25 Dec | The same by Grokbot with fresh seeds, Scan 13 | -0.0023 [-0.0057, +0.0012] | the runs disagree; nothing shown |
| 25 Dec | Learned improver against random, fresh seeds, Scan 13 | +0.0025, interval includes 0 | our +0.0056 did not repeat clearly |
| 25 Dec | Learned against blind search, second order | +0.0012 [-0.0019, +0.0042] | the hard rival is not beaten |
| 25 Dec | Learned against original with 2x compute | -0.0029 | learning does not yet replace compute |
| 25 Dec | Scrambled knowledge | as good as learned knowledge | what is remembered does not matter yet |
| 23 Dec | Three earlier second-order results | came from different code and baselines | same code for all arms |
| 21 Dec | Stage 13, preregistered | full inheritance against none 0.000, p 0.54 | negative |
| 21 Dec | Stage 12, preregistered, 144 lineages | repeated gains in 3 of 12 lineages, 6 needed | plateau |
| 19 Dec | C4 and SO2 | +0.0014 and +0.0140, both include 0 | not supported |
| 17 Dec | IMPROVER-1, another engine | better improver, but not because it improved itself | the same pattern in a second engine |
| Dec | HEARTFORGE Genesis XIII | 0.12, 0.13, 0.11 against 0.12; nothing promoted | no generational gain |
| Dec | HEARTFORGE Genesis XV | with inheritance 0.050, without 0.089 | inheritance did not help; 3 seeds only |
| Dec | LSD | improver reaches a plateau at level L2 | same pattern |

**The same pattern appears in RSI-X, IMPROVER-1, HEARTFORGE and LSD: a first gain, then a plateau.** All are small synthetic worlds with a search space written by people. That is the best clue for what to change.

## Failures of this mission

- **Our earlier repair would have made things worse.** The verifier patches prepared in Mission 002 (P0.1 and P0.3) refuse 3 of 4 honest witness logs, every ledger with a second campaign. They should be withdrawn. Their published files are left unchanged.
- **First stall analysis was wrong:** shared candidates were counted up to five times. Corrected before use.
- **First self-approval attack was wrong:** the signature was invalid, so the refusal proved nothing. Corrected; the attack then worked.
- **One MCPGate test fails here** because of the length of its name.
- **The FALSEWORK scanner reports 11 findings** in our tests, "no assertion". The two that were inspected check through a helper or by not failing. The other nine were NOT inspected.

[Overview of this package](../README.md)
