"""Writes capital/scenarios.json and the pages built from it. usage: python3 capital/make_capital.py [--check]
--check rebuilds everything in memory and fails if a page differs or a sum is wrong."""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); CHECK = "--check" in sys.argv; bad = []
CAT = ["Model research and training", "Compute and infrastructure", "Evaluation and outside review", "Research and engineering people", "Product development", "Security and enterprise readiness", "Customer acquisition", "Legal, IP and company records", "Operating reserve"]
# Proposed split in dollars, same order as CAT
S = {25000: [5000, 2000, 5000, 0, 2000, 3000, 2000, 4000, 2000], 50000: [9000, 4000, 9000, 8000, 4000, 5000, 3000, 5000, 3000], 100000: [16000, 7000, 15000, 25000, 8000, 9000, 6000, 8000, 6000],
     250000: [35000, 15000, 30000, 90000, 20000, 20000, 13000, 12000, 15000], 500000: [70000, 30000, 50000, 200000, 40000, 35000, 25000, 20000, 30000], 1000000: [150000, 60000, 90000, 420000, 80000, 60000, 50000, 35000, 55000]}
# Share of each category that goes to stages A to F, in percent. The reserve is in no stage.
STG = ["A. Foundation", "B. Model improvement", "C. RSI validation", "D. Product", "E. Commercial proof", "F. Scale"]
SMALL = [[0, 100, 0, 0, 0, 0], [100, 0, 0, 0, 0, 0], [0, 100, 0, 0, 0, 0], [0, 50, 0, 50, 0, 0], [0, 0, 0, 100, 0, 0], [100, 0, 0, 0, 0, 0], [0, 0, 0, 0, 100, 0], [100, 0, 0, 0, 0, 0]]
MID = [[0, 50, 50, 0, 0, 0], [50, 0, 50, 0, 0, 0], [0, 50, 50, 0, 0, 0], [10, 25, 30, 25, 10, 0], [0, 0, 0, 100, 0, 0], [50, 0, 0, 50, 0, 0], [0, 0, 0, 0, 100, 0], [100, 0, 0, 0, 0, 0]]
BIG = [[0, 40, 45, 0, 0, 15], [30, 0, 40, 0, 0, 30], [0, 40, 45, 0, 0, 15], [10, 20, 25, 20, 10, 15], [0, 0, 0, 70, 0, 30], [40, 0, 0, 30, 0, 30], [0, 0, 0, 0, 70, 30], [100, 0, 0, 0, 0, 0]]
T = {
 25000: dict(months=6, buys="Rented GPU time for several small model rounds, one paid review of the method, basic security fixes, a lawyer's first review of ownership and licences", removes="No GPU of our own, and no finished legal review of ownership and licences", experiments="Two to four model rounds on a 9-billion-parameter model, each with a limit fixed beforehand", engineering="No new staff. Repairs and simpler setup only", product="One written pilot offer for MCPGate", measure="One finished M0 against M1 comparison with public raw answers, whatever the result. Legal review finished", risk="No money for people, so delivery depends on the present team"),
 50000: dict(months=8, buys="The same, plus about two months of part-time help and a second paid review", removes="Too few hands to run research and product work together", experiments="Four to six model rounds, the last with a second kind of task", engineering="Studio Lab made usable by an outsider", product="Five outside users try Studio Lab", measure="The model result repeated with fresh seeds, or given up in public. Five recorded user trials", risk="One failed round uses a large part of the research money"),
 100000: dict(months=12, buys="A part-time engineer, matched model and RSI studies, an outside security test of small scope, a first pilot's setup", removes="No outside security test, and no second study of the improver", experiments="A model program with two task types, and a second improver study that can show whether improving itself matters", engineering="One training and test pipeline in place of separate scripts", product="First paid pilot offered to named prospects", measure="Two planned studies finished and published. Security report summary public. One paid pilot signed, or the reasons buyers gave", risk="A negative science result leaves only the evaluation and control products to fund"),
 250000: dict(months=15, buys="One full-time engineer or two part-time, a larger open model, a full-scope security test, support for pilots", removes="One person holding most of the knowledge", experiments="Model rounds at about 30 billion parameters, a parent and child test for three generations", engineering="Hosted research workspace, first version", product="MCPGate installed at two pilot customers", measure="3 paid pilots and 1 renewal. 8 of 10 outside users finish a comparison alone", risk="Hiring takes longer than planned"),
 500000: dict(months=18, buys="Two full-time people, repeated model programs, continuous security work, sales help", removes="Research and product compete for the same people", experiments="The method tested on a second model family, and on tasks from outside the company", engineering="Scheduled reruns of every headline result", product="Studio and MCPGate sold as one package", measure="One gain over a strong model that holds on outside tasks, or a public decision to stop that line. Costs to serve a customer known", risk="Spending grows before revenue does"),
 1000000: dict(months=24, buys="Three to four full-time people, larger training runs, certification work when a buyer needs it", removes="Too small a team for enterprise customers", experiments="Five or more generations with both axes measured, rerun by unpaid outsiders", engineering="Support, monitoring and recovery that a company can rely on", product="Repeatable installation without the founder", measure="Recurring revenue that covers the cost of serving those customers. Two recent studies rerun by outsiders with public output", risk="The research question may still come out negative, whatever is spent"),
}
usd = lambda x: f"${x:,}"
out = {"status": "PROPOSED. Not a budget, not an offer, and not money received.", "prepared": "2026-12-17", "currency": "USD", "categories": CAT, "stages": STG, "scenarios": []}
for a, c in S.items():
    share = SMALL if a <= 50000 else MID if a <= 250000 else BIG
    if sum(c) != a: bad.append(f"{a}: categories sum to {sum(c)}")
    grid = []
    for x, p in zip(c, share):
        if sum(p) != 100 or any(x * q % 100 for q in p): bad.append(f"{a}: stage split is not exact")
        grid.append([x * q // 100 for q in p])
    st = [sum(g[k] for g in grid) for k in range(6)]
    if sum(st) + c[8] != a: bad.append(f"{a}: stages and reserve sum to {sum(st) + c[8]}")
    out["scenarios"].append(dict(amount=a, months=T[a]["months"], by_category=dict(zip(CAT, c)), by_stage=dict(zip(STG, st)), category_to_stage={CAT[i]: dict(zip(STG, g)) for i, g in enumerate(grid)}, **{k: v for k, v in T[a].items() if k != "months"}))
Q = out["scenarios"]; line = lambda cells: "| " + " | ".join(cells) + " |"
head = line(["", *(usd(s["amount"]) for s in Q)]) + "\n|---|" + "---:|" * 6
m = ["# What different amounts of money would do", "**Illustrative plans, written 17 December 2026. No such investment is claimed.** These are our own assumptions, without supplier quotes. They are not a budget, not terms, and **not an offer to sell securities.**", "", "Every column adds up exactly. [make_capital.py](make_capital.py) checks that, and [scenarios.json](scenarios.json) holds the same numbers.", "", "## By purpose", head]
m += [line([k, *(usd(s["by_category"][k]) for s in Q)]) for k in CAT] + [line(["**Total**", *(f"**{usd(s['amount'])}**" for s in Q)]), line(["Planned to last", *(f"{s['months']} months" for s in Q)])]
m += ["", "## By stage", "What each stage must deliver, and when it stops: [STAGES.md](STAGES.md).", "", head] + [line([k, *(usd(s["by_stage"][k]) for s in Q)]) for k in STG] + [line(["Reserve, released only by a separate decision", *(usd(s["by_category"][CAT[8]]) for s in Q)]), line(["**Total**", *(f"**{usd(s['amount'])}**" for s in Q)])]
for s in Q:
    m += ["", f"## {usd(s['amount'])} over {s['months']} months", "| | |", "|---|---|"] + [line([f"**{n}**", s[k]]) for n, k in (("Buys", "buys"), ("Removes this bottleneck", "removes"), ("Experiments", "experiments"), ("Engineering", "engineering"), ("Product", "product"), ("How you can tell it worked", "measure"), ("Main risk", "risk"))]
m += ["", "## How to read this", "- **More money does not buy a result.** It buys a fair test sooner. Each study can come out negative, and that would be published.", "- **Paid reviews are not independent reproductions.** People who rerun our studies to check them are not paid.", "- **Duration is an assumption:** the money divided over the planned work, with no revenue counted.", "- **The first model round is limited to $50.** Its measured cost will replace our guesses here.", "", "[How spending will be recorded](LEDGER.md) · [Scorecard](SCORECARD.md) · [12, 24 and 36 months](PLAN_12_24_36.md) · [Back to the Observatory](../README.md)", ""]
def put(n, s):
    p = f"{H}/{n}"
    if CHECK:
        if not os.path.exists(p) or open(p, encoding="utf-8").read() != s: bad.append(n + " differs from what make_capital.py builds")
    else: open(p, "w", encoding="utf-8").write(s)
put("scenarios.json", json.dumps(out, indent=1) + "\n"); put("SCENARIOS.md", "\n".join(m))
print(len(Q), "scenarios;", len(bad), "problems"); print(*bad, sep="\n"); sys.exit(bool(bad))
