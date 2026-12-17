# Architecture
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**

The parts below exist separately. **They do not yet form one intelligent system that has been tested on outside tasks.** The [unified loop demo](https://github.com/cainstudio/cain42-unified-loop-demo) connects small versions of all of them on made-up puzzles.

```mermaid
flowchart TB
  subgraph CORE["Intelligence: research engines"]
    R["Reasoning: search for programs that solve a task"] --> K["Check on hidden examples"]
    K --> M["Memory: what worked, and where it came from"]
    M --> I["Invention: new reusable parts"]
    I --> R
    M --> N["Inheritance: next generation, next domain"]
    N --> R
  end
  subgraph LAB["Evaluation and improvement"]
    P["Public plan and pass mark"] --> T["Fair test at equal compute"] --> V["Separate recheck"] --> X["Publish, pass or fail"]
  end
  subgraph TRUST["Trust layer"]
    D["CAIN decides"] --> E["MCPGate enforces"] --> L["Evidence log"]
  end
  CORE --> LAB
  LAB -->|"next question"| CORE
  TRUST -.->|"permits and records"| CORE
```

## Interfaces and their real state
| Interface | What passes through it | Today |
|---|---|---|
| Reasoning | Task examples in, program and work used out | Several research engines, each with its own format. One shared format exists only in the demo |
| Memory | Checked solutions and invented parts | Tested in [CIE-1](https://github.com/cainstudio/cain42-cie-1-inheritance-study) and [governed memory](https://github.com/cainstudio/cain-42-claim-governed-memory) |
| Planning and execution | Steps toward a distant goal | **No controlled test on an outside planning benchmark** |
| Experiment and invention | Candidate parts, evidence for each | Tested in CIE-1 and [HIERCOMP-2](https://github.com/cainstudio/cain42-hiercomp-2-inverse-rsi) |
| Evaluation | Plan, seeds, raw answers, verdict | Working: every recent study ships its plan, raw data and checker |
| Recursive improvement | An improver in, a changed improver out | [IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test): a better improver came out, but improving itself was not the reason |
| Authorization | Action and arguments in, ALLOW or DENY out | [Live public endpoint](DEMOS.md#1-ask-the-live-decision-service). Most research engines do not run through it |
| Evidence | Chained or signed records | Working, with offline checkers |

## Who does what
**Agent proposes → CAIN decides → MCPGate enforces → system executes → evidence remembers.**

| Product | Role | State |
|---|---|---|
| **CAIN Studio** | Hosted platform | Live website, decision service, docs and command line tool. A [local lab preview](https://github.com/cainstudio/cain-studio-lab) runs experiments. The hosted workspace for running intelligence experiments is **planned** |
| **MCPGate** | Enforcement on the customer's own systems | [Evidence is public](https://github.com/cainstudio/cain-42-mcpgate), product code is private |
| **ClawX** | Local agent interface and human approval | Today [clawx.click](https://clawx.click/evidence/) is mainly a registry of evidence. We have no public measurement of the approval interface |

On the hosted service, blocking is **off by default**: CAIN decides and records, but a customer must turn enforcement on ([what it does not do yet](https://cainstudio.online/not-yet)).

## The three largest gaps
From a platform inspection on 17 December 2026:
1. **No common system.** Each engine has its own task format, operations and memory. A [common core](https://github.com/cainstudio/cain42-common-core) now joins them for four kinds of outside puzzle. One engine solves 90 of 685 development tasks from five outside benchmarks; its two parts alone solve 78 and 77. These are development tasks; the final test has not run. Shared memory has shown no gain so far.
2. **Very little outside evaluation.** Without a language model, CAIN's own engine solved 10 of 400 ARC-AGI-1 and 0 of 120 ARC-AGI-2 public evaluation tasks.
3. **No transfer between real domains.** No matched test shows something learned in one real domain helping in another.

## Who does the research
AI agents (mainly Claude, by Anthropic) design most studies and write most code, directed by FIRME AI CORPORATION. That is the language model's ability, not CAIN's. CAIN's own engines do the searching, learning and inheriting inside each study.
