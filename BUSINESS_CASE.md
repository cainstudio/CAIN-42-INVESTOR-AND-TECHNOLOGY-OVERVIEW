# Business case
Written 17 December 2026. This page describes a business. **It is not an offer to sell, or a request to buy, any security.**

## The problem
Teams that build AI agents face two questions they cannot easily answer:
1. **Did this change really make the system better**, or did it just use more compute, see the test, or get lucky?
2. **Was the agent allowed to do that, and can we prove it later?**

CAIN-42 works on both with one method: state the rule first, control what runs, and keep evidence that others can check without trusting us.

## What we can and cannot say about demand
| | Status on 17 December 2026 |
|---|---|
| **Existing revenue** | Not disclosed. The hosted service has published plans |
| **Validated customer demand** | None shown yet. No named customer, contract or partnership is claimed |
| **Prospective demand** | Other companies are buying in this area (below). That shows interest in the area, not in CAIN |
| **Commercial hypotheses** | Everything under "Pricing to test" |
| **Future opportunities** | Products built on general intelligence research. Nothing to sell there today |

**Signs of interest in the area:** Boomi [bought the AI gateway maker Lunar.dev](https://boomi.com/blog/lunar-dev-boomi-acquisition/) in July 2026. Palo Alto Networks [said on 30 April 2026 that it would buy Portkey](https://zuplo.com/blog/mcp-gateway-after-the-portkey-acquisition), which also makes an AI gateway (as reported by Zuplo, which sells a rival product). **The other side of that:** large vendors are entering, and will bundle this for customers they already have.

## Who it is for
| Customer | Job to be done | Fit today |
|---|---|---|
| **AI research teams and university labs** | Fair comparisons, rerunnable studies | Methods, checkers and a [local lab](https://github.com/cainstudio/cain-studio-lab) are public and free. Hosted workspace is planned |
| **Teams shipping AI agents** | Show a buyer's security reviewer what the agent may do and what it did | Assessment and decision service can be bought now |
| **Companies in regulated fields** | Records that stand up to an audit | **Poor fit now:** no SOC 2, no ISO 27001, no outside security test |

We would start with the second group. It has a deadline, a budget and a problem that the existing product addresses.

## What can be bought today
From our own public pages, 17 December 2026. Listing is not evidence of sales.

| Offer | Listed price |
|---|---|
| [Agent or MCP server assessment](https://cainstudio.online/assessment/), 3 business days, fixed scope | $500 |
| [Hosted plans](https://cainstudio.online/pricing): Free, Professional, Enterprise | $0, $19.75 and $49.75 a month, with a 30-day evaluation |
| [Fixed-scope catalogue](https://cainstudio.online/2027.html), 18 offers | From $499 a month |

## Pricing to test
These are guesses to check with real buyers. Today there are three separate price lists: monthly plans, an 18-offer catalogue and the assessment. We think that is too many to explain or support.

| Package | What is in it | Price to test | Compared with |
|---|---|---|---|
| **Open** | Checkers, demo, published studies | Free | Free tiers elsewhere |
| **Studio Team** | Compare systems fairly, keep provenance, export proof | $49 per person a month, or $249 per team | [LangSmith Plus $39 per seat](https://www.langchain.com/pricing), [W&B Pro from $60](https://wandb.ai/pricing), [Braintrust Pro $249](https://www.braintrust.dev/pricing) |
| **Assessment** | Map what an agent can do, set rules, deliver evidence | $500 entry; $5,000 to $10,000 for a full system | Outside security tests often cost [$5,000 and up](https://www.getastra.com/blog/penetration-testing/cost/) |
| **MCPGate Enterprise** | Runs in the customer's systems, with support | Pilot first, then yearly | No public price list found to compare |

Recurring revenue would come from Studio subscriptions and MCPGate licences. Assessments bring in first customers but do not scale. **We have not measured what any of these cost us to deliver,** so we give no margins.

## Competition
| Alternative | Better than us at | What we try to do differently |
|---|---|---|
| LangSmith, Braintrust, Weights & Biases | Maturity, integrations, customers, team size | Equal-compute comparison, plans fixed in advance, and failure reporting as the default |
| AI and MCP gateways from large vendors | Reach, certifications, support | Evidence a customer can check without trusting the vendor |
| Self-improvement research labs | **Results:** [three systems report positive same-start tests of an improver](https://github.com/cainstudio/cain42-project-genesis-omega/blob/main/competitors/COMPETITOR_INTELLIGENCE_REPORT.md). Ours so far is [one small internal one](https://github.com/cainstudio/CAIN42-OMEGA-ULTIMATE-RSI-INTELLIGENCE-LOOPS/blob/main/stage0/BASELINE_CHECK.md): +7.8 points, in a study that missed its main pass mark | Publishing the failures and the fair controls beside every gain |
| Doing it in-house | Control and no new vendor | Ready-made methods and checkers |

## What protects it
| | Status |
|---|---|
| Copyright in our code and text | Exists. Public research repositories are mostly open source, so others may reuse them |
| Private product code and engines | Kept private as trade secrets |
| Patents | **None filed.** [Draft ideas only](https://cainstudio.online/ip-roadmap.html); earlier publication may limit what can be patented. Needs a lawyer |
| Trademark registration | None claimed |
| Public record of plans, failures and corrections | Exists, and is slow to copy. It is an asset only if buyers care |
| Customer lock-in, network effects | None yet |

The single building blocks (signing, hash chains, permits, program search) are well known. A capable team could rebuild them.

## What more money would speed up
No amount, terms or offer is given here. In order of how much doubt each one removes:
1. **Outside proof:** an independent security test, and support for people who rerun our studies. Reproductions stay unpaid.
2. **Fair tests with strong models:** compute and model access, to find out whether CAIN adds anything to a good language model.
3. **First pilots:** the Studio workspace, simpler packaging and customer support.
4. **Readiness:** legal work on company records, patents and trademarks, then certification once a buyer needs it.

Each item maps to a [milestone](MILESTONES.md) with a public finish line.

## What would raise or lower the value of this
**Raises it:** a named paying customer, an outside security report, one clear gain over a strong model on an outside benchmark, outside reruns with public output. **Lowers it:** IMPROVER-1 and its follow-up both failing, no paid pilot by the end of 2027, or a large vendor giving the same evidence away.
