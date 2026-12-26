# 2. The architecture that exists

**A complete governed loop runs, but only on a branch, on one machine, with one person holding every key.** The outside chain "agent proposes, CAIN decides, MCPGate enforces, ClawX preserves" is a design. No RSI-X program contains it.

```mermaid
flowchart TB
  subgraph one["One machine, one user account"]
    direction TB
    subgraph p12["PR 12 line: engine and adoption ledger"]
      G["Candidate generation"] --> S["Selection on development tasks"] --> X["Exam: 180 new tasks, drawn after the candidate is fixed"]
      X --> R["Receipt, checked by a second process"] --> P["Proposal, PENDING"] --> C{"Signed approval for exactly this proposal?"}
      C -->|yes| I["Adopted, new version"] --> G
      C -->|no| N["Refused and recorded"]
    end
    subgraph p13["PR 13 line: start gate"]
      T["Signed token, single use"] --> K{"Commit, target, arguments, compute limit fit?"} -->|yes| E["First engine runs with counted budget"] --> Q["Receipt"]
      K -->|no| Z["Nothing is computed"]
    end
    W["Witness process, own key"] -.-> p12
    W -.-> p13
  end
  H["Person with the approver key"] --> C
  H --> T
  V["Offline verifier, can run anywhere"] -.-> Q
  M["MCPGate, ClawX, HEARTFORGE, LSD, CRYPTON: not connected"]:::off
  classDef off stroke-dasharray: 5 5
```

**The two boxes are not joined.** The start gate protects the first engine. The newer engine has its own gate for scripts and its own ledger for adoption.

## Each stage of the loop

The full record, with inputs, state changes and failure behaviour, is in `architecture/lifecycle.json`.

<!--LIFECYCLE-->
| Stage | Code | Approval needed | Status | Known limit |
|---|---|---|---|---|
| **1 Discovery and diagnosis** | PR 12: improver/improvement_engine/meta.py `diagnosis`, meta_improver/learn.py `generation` | none; reads only | PARTIAL | It explains single generations. No program looks at the whole history and chooses what to work on; people do that |
| **2 Hypothesis** | none | - | NOT IMPLEMENTED | Hypotheses are written by people and AI assistants in plans, not by RSI-X |
| **3 Candidate generation** | PR 12: meta_improver/learn.py `child`, search.py `_propose`; first engine: candidate_generation/generator.py, invention_engine/invent.py | PR 13 line: `require()` in each function of the first engine. PR 12 line: none | WORKS | All candidates are points in a space that people designed |
| **4 New kinds of search moves** | PR 12: improver/operator_language | experiment script needs a signed start | BUILT, NOT RUN | Built and tested, never run as an experiment |
| **5 Selection during development** | PR 12: meta_improver/search.py `search` | none of its own | WORKS | One third of all final settings end at the edge of the allowed range |
| **6 Start of a campaign** | PR 13: governance/campaign_gate.py `run`, permit.py; PR 12: governance/entry.py `permit` | one signed, single-use approval for commit, tree, target, arguments and compute limit | PARTIAL | Two different gates on two branches. On main there is none |
| **7 Isolated execution** | PR 13: campaign_gate.py `snapshot`, `_child`; verification/sandbox | inherited from stage 6 | PARTIAL | Same user, same machine. Hostile code in the process can replace the check (RT-03) |
| **8 Exam draw** | PR 12: authorization.py `open_exam` | own signed approval | WORKS | In local-dev mode the program draws its own seed |
| **9 Evaluation** | PR 12: evaluation_engine/evaluator.py, meta_improver/yields.py | through stage 8 | WORKS | Evaluator and candidate run under the same user. All tasks are synthetic |
| **10 Statistical exam** | PR 12: improvement_engine/gate.py `paired_gate` | none; a pure function | WORKS | Error is limited per parent, not for a whole lineage or program |
| **11 Receipt check** | PR 12: authorization.py `verify_receipt`, verification/receipt_verifier.py | none | WORKS | The checker starts as another process of the same user |
| **12 Proposal for adoption** | PR 12: authorization.py `propose_adoption` | none; it only stores | WORKS | - |
| **13 Approval of adoption** | PR 12: `SignedApprover`, scripts/sign_approval.py | a person with the approver key | MECHANISM ONLY | In all runs so far the same operator held every key, on the same machine |
| **14 Adoption** | PR 12: authorization.py `commit_adoption` | signature for exactly this proposal, single use | WORKS | Does not exist on the PR 13 line |
| **15 Rejection** | PR 12: authorization.py `reject_adoption`; run_rsix.py | none needed | WORKS | Candidates that fail the exam are kept in the run record, without a proposal |
| **16 Evidence** | PR 12: authorization.py `export`, `_event`; PR 13: campaign_gate.py `make_receipt`, scripts/campaign_witness.py | none | PARTIAL | The witness ran on the same machine. A ledger replaced as a whole is noticed only with a head kept elsewhere |
| **17 Inheritance of the result** | PR 12: run_rsix.py `run_all`, authorization.py `incumbent` | only COMMITTED versions | WORKS | - |
| **18 Inheritance of search knowledge** | PR 12: meta_improver/learn.py, authorization.py `check_knowledge`; memory.py `clean` | signed, like stage 14 | WORKS, VALUE NOT SHOWN | Scrambled knowledge worked as well as learned knowledge, so its value is not shown |
| **19 Improvement of the improver** | PR 12: meta_improver/search.py applied to policies; stage20.33-meta-learning/recursion_arms.py | as 6 and 14 | WORKS, SECOND ORDER NOT SHOWN | Better than the original, not shown better than a fixed improver or blind search |
| **20 Decision about a whole experiment** | PR 12: decide.py; this package: analysis/adoption_decision.py | adoption still needs a signature | PROTOTYPE | The six-outcome rule is a prototype and is not connected |

## Who has to be trusted

| Boundary | What holds today | What gets past it |
|---|---|---|
| Person to gate | Ed25519 signature for one exact action | Whoever holds the approver key. All test keys were on the same machine |
| Gate to engine | Every generating and evaluating function asks for a permit (PR 13) | Code inside the process, the user of the machine, two old copies |
| Candidate to exam | Tasks are drawn after the candidate is fixed | Someone who controls the process in local-dev mode |
| Ledger to reader | Hash chain and a separate witness | Replacing ledger and witness together, unless a head is kept elsewhere |

## Problems found in the structure

1. **Duplicate parts:** two gates, two ledgers, two receipt formats, several copies of the evaluator.
2. **Old doors:** 24 files of two frozen engine copies compute without approval.
3. **Missing connections:** hypothesis writing, MCPGate and ClawX are not in the code.
4. **Large functions:** `run_all` in `run_rsix.py` has 445 lines on the PR 12 line. It works, but is hard to review.
5. **Names that promise more:** "sealed" tasks are generated from public code. "Production" mode only means that signatures are asked for.

[Overview of this package](../README.md)
