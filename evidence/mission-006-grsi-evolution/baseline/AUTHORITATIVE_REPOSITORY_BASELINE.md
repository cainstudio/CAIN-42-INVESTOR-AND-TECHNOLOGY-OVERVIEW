# 1. Repository baseline

State of 26 December 2026, about 01:30 UTC, read from GitHub. Trees and parents of all cited repositories: `baseline/components.json`.

## The three target repositories

| Repository | Default branch | Commit | Tree | Parent |
|---|---|---|---|---|
| cainstudio/cain-42-rsi-x | main | `e81a2d2f53867fc1fff9a39672ea4ac438a16022` | `f3d4293fc3d1441703f9e018068d3899842500de` | `42d1ff366fad60e3d525fd0714f4ffb48d299c0e` |
| cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW | main | `e369bc0ad82a66a191c5fe5b056cc876d62259f4` | `2d8dfcc67cdf091852e6edae4c1bc8d5eda701c2` | `af61f84ba4e6ffb50b3a8d37c5ed1efd8343b714` |
| cainstudio/cain-42-agi-rsi-portal | main | `2fa141ec9b3e0bcf57fd47fe9ba893634e4f773c` | `6f97547c8bb7d5730512461b7d37f83c8c2ed0b1` | `49e4e90a2bd83af00c9bfd44bdf97a02affc7f9b` |

## Where RSI-X really is

**The newest engine and the approval gate are not on `main`.** They are in open pull requests, and the two lines do not merge cleanly: 9 files conflict.

| Line | Commit | State | Contains |
|---|---|---|---|
| main | `e81a2d2f` | published | first engine, G0 to G10. No approval check |
| Audited commit | `e49e58dd679c0f1297c8a4c00f3d167e4bae0f54` | on main, 24 December | what Scan 10 certified |
| PR 11 | `e09e37a9b740ae3b022be6a1ceb12c51021e6aed` | open | governed loop, adoption ledger |
| PR 12, contains PR 11 | `76a20dd52dc4d89fa5c7df0a5fe4a6ba003adfe3` | open | the improver improves its search, 6-arm experiment |
| PR 13 | `c2414c1dbd97b2159a54c49e78313ee445e647ed` | draft | engine refuses to compute without a signed approval |
| PR 14 | `294986a5dde9c5242e1a53693081d9e813668e13` | draft | standard and public verifier |
| PR 3 | `166d0bbfdfbfb9353550d76c49640e945f66f398` | open | sealed holdout pilot |

## Related engines and tools

Read and, where a test suite exists, run on this machine.

| Repository | Commit | Own tests here | Used by RSI-X code? |
|---|---|---|---|
| cain-42-heartforge (holds CRYPTON) | `38efb11803a91fd4fbc9af3cd1bf185075910bcf` | 54 passed | no |
| cain42-lsd-large-scale-discovery | `3d2929cc9fdb466721cc7d576a5d0bb2ae873885` | none in the repository | no |
| cain43-rsi-improver-001 | `7be4c382d9413a986e98c0864e69eef47ccbc281` | 3 passed, 7 skipped | no |
| cain42-improver-1-self-improvement-test | `1b116415fc9f811423e3cbd4e07c654c90ba94ee` | NOT RUN | no |
| cain42-mcpgate-core | `df108a0501554aef86984d86805d994a5b309204` | 137 passed, 1 skipped, 1 failed. The failing test has a name too long for this system; with a short name it passes | no |
| cain42-proofloop | `14796fffd0db056628c7ff27a52faa5da9ef96f8` | 3 passed | no |
| cain42-falsework | `b0283e0cbb5bf5583e6cef2cf8f4b5c7a324d278` | 7 passed | no |
| aether-33-core | `763093edcc309accb2e2b79ecfad8645088fa334` | 19 passed | no |
| cain42-governed-memory | `09cbc8e1cab774acb33c8fc45cddab5586cc1321` | 6 passed | no |
| cain42-governance-attack-suite | `8a51ce4bd216a6f26cb3c3c367c94c0974a0cc2f` | 1 passed | no |

ClawX is a public registry on a website operated by CAIN. No ClawX source repository was found, so its code was not checked.

## Frozen material, tests and open findings

- **Frozen, not touched:** `experiments/`, stored evidence of Stage 20, the preregistrations of Stages 11 to 13, the signed audit files.
- **Preregistration for the next test:** a draft, not frozen, not approved.
- **Checks on GitHub** were green for PR 13 and PR 14 at the commits above. The other two repositories have no test workflow.
- **Open before this mission:** Scan 13 findings on witness logs (S13-F01, F02) and on two separate gates (S13-F15); 24 unguarded files of frozen engine copies.

[Overview of this package](../README.md)
