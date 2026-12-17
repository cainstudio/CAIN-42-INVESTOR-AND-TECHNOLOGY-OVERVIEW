# What different amounts of money would do
**Illustrative plans, written 17 December 2026. No such investment is claimed.** These are our own assumptions, without supplier quotes. They are not a budget, not terms, and **not an offer to sell securities.**

Every column adds up exactly. [make_capital.py](make_capital.py) checks that, and [scenarios.json](scenarios.json) holds the same numbers.

## By purpose
|  | $25,000 | $50,000 | $100,000 | $250,000 | $500,000 | $1,000,000 |
|---|---:|---:|---:|---:|---:|---:|
| Model research and training | $5,000 | $9,000 | $16,000 | $35,000 | $70,000 | $150,000 |
| Compute and infrastructure | $2,000 | $4,000 | $7,000 | $15,000 | $30,000 | $60,000 |
| Evaluation and outside review | $5,000 | $9,000 | $15,000 | $30,000 | $50,000 | $90,000 |
| Research and engineering people | $0 | $8,000 | $25,000 | $90,000 | $200,000 | $420,000 |
| Product development | $2,000 | $4,000 | $8,000 | $20,000 | $40,000 | $80,000 |
| Security and enterprise readiness | $3,000 | $5,000 | $9,000 | $20,000 | $35,000 | $60,000 |
| Customer acquisition | $2,000 | $3,000 | $6,000 | $13,000 | $25,000 | $50,000 |
| Legal, IP and company records | $4,000 | $5,000 | $8,000 | $12,000 | $20,000 | $35,000 |
| Operating reserve | $2,000 | $3,000 | $6,000 | $15,000 | $30,000 | $55,000 |
| **Total** | **$25,000** | **$50,000** | **$100,000** | **$250,000** | **$500,000** | **$1,000,000** |
| Planned to last | 6 months | 8 months | 12 months | 15 months | 18 months | 24 months |

## By stage
What each stage must deliver, and when it stops: [STAGES.md](STAGES.md).

|  | $25,000 | $50,000 | $100,000 | $250,000 | $500,000 | $1,000,000 |
|---|---:|---:|---:|---:|---:|---:|
| A. Foundation | $9,000 | $14,000 | $18,500 | $38,500 | $63,000 | $119,000 |
| B. Model improvement | $10,000 | $22,000 | $21,750 | $55,000 | $88,000 | $180,000 |
| C. RSI validation | $0 | $0 | $26,500 | $67,000 | $116,000 | $237,000 |
| D. Product | $2,000 | $8,000 | $18,750 | $52,500 | $78,500 | $158,000 |
| E. Commercial proof | $2,000 | $3,000 | $8,500 | $22,000 | $37,500 | $77,000 |
| F. Scale | $0 | $0 | $0 | $0 | $87,000 | $174,000 |
| Reserve, released only by a separate decision | $2,000 | $3,000 | $6,000 | $15,000 | $30,000 | $55,000 |
| **Total** | **$25,000** | **$50,000** | **$100,000** | **$250,000** | **$500,000** | **$1,000,000** |

## $25,000 over 6 months
| | |
|---|---|
| **Buys** | Rented GPU time for several small model rounds, one paid review of the method, basic security fixes, a lawyer's first review of ownership and licences |
| **Removes this bottleneck** | No GPU of our own, and no finished legal review of ownership and licences |
| **Experiments** | Two to four model rounds on a 9-billion-parameter model, each with a limit fixed beforehand |
| **Engineering** | No new staff. Repairs and simpler setup only |
| **Product** | One written pilot offer for MCPGate |
| **How you can tell it worked** | One finished M0 against M1 comparison with public raw answers, whatever the result. Legal review finished |
| **Main risk** | No money for people, so delivery depends on the present team |

## $50,000 over 8 months
| | |
|---|---|
| **Buys** | The same, plus about two months of part-time help and a second paid review |
| **Removes this bottleneck** | Too few hands to run research and product work together |
| **Experiments** | Four to six model rounds, the last with a second kind of task |
| **Engineering** | Studio Lab made usable by an outsider |
| **Product** | Five outside users try Studio Lab |
| **How you can tell it worked** | The model result repeated with fresh seeds, or given up in public. Five recorded user trials |
| **Main risk** | One failed round uses a large part of the research money |

## $100,000 over 12 months
| | |
|---|---|
| **Buys** | A part-time engineer, matched model and RSI studies, an outside security test of small scope, a first pilot's setup |
| **Removes this bottleneck** | No outside security test, and no second study of the improver |
| **Experiments** | A model program with two task types, and a second improver study that can show whether improving itself matters |
| **Engineering** | One training and test pipeline in place of separate scripts |
| **Product** | First paid pilot offered to named prospects |
| **How you can tell it worked** | Two planned studies finished and published. Security report summary public. One paid pilot signed, or the reasons buyers gave |
| **Main risk** | A negative science result leaves only the evaluation and control products to fund |

## $250,000 over 15 months
| | |
|---|---|
| **Buys** | One full-time engineer or two part-time, a larger open model, a full-scope security test, support for pilots |
| **Removes this bottleneck** | One person holding most of the knowledge |
| **Experiments** | Model rounds at about 30 billion parameters, a parent and child test for three generations |
| **Engineering** | Hosted research workspace, first version |
| **Product** | MCPGate installed at two pilot customers |
| **How you can tell it worked** | 3 paid pilots and 1 renewal. 8 of 10 outside users finish a comparison alone |
| **Main risk** | Hiring takes longer than planned |

## $500,000 over 18 months
| | |
|---|---|
| **Buys** | Two full-time people, repeated model programs, continuous security work, sales help |
| **Removes this bottleneck** | Research and product compete for the same people |
| **Experiments** | The method tested on a second model family, and on tasks from outside the company |
| **Engineering** | Scheduled reruns of every headline result |
| **Product** | Studio and MCPGate sold as one package |
| **How you can tell it worked** | One gain over a strong model that holds on outside tasks, or a public decision to stop that line. Costs to serve a customer known |
| **Main risk** | Spending grows before revenue does |

## $1,000,000 over 24 months
| | |
|---|---|
| **Buys** | Three to four full-time people, larger training runs, certification work when a buyer needs it |
| **Removes this bottleneck** | Too small a team for enterprise customers |
| **Experiments** | Five or more generations with both axes measured, rerun by unpaid outsiders |
| **Engineering** | Support, monitoring and recovery that a company can rely on |
| **Product** | Repeatable installation without the founder |
| **How you can tell it worked** | Recurring revenue that covers the cost of serving those customers. Two recent studies rerun by outsiders with public output |
| **Main risk** | The research question may still come out negative, whatever is spent |

## How to read this
- **More money does not buy a result.** It buys a fair test sooner. Each study can come out negative, and that would be published.
- **Paid reviews are not independent reproductions.** People who rerun our studies to check them are not paid.
- **Duration is an assumption:** the money divided over the planned work, with no revenue counted.
- **The first model round is limited to $50.** Its measured cost will replace our guesses here.

[How spending will be recorded](LEDGER.md) · [Scorecard](SCORECARD.md) · [12, 24 and 36 months](PLAN_12_24_36.md) · [Back to the Observatory](../README.md)
