"""Checks the ledger and the scenario pages. usage: python3 checks/check_capital.py [LEDGER.csv ...]   Standard library only."""
import csv, datetime, os, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H + "/capital")
CAT = ["Model research and training", "Compute and infrastructure", "Evaluation and outside review", "Research and engineering people", "Product development", "Security and enterprise readiness", "Customer acquisition", "Legal, IP and company records", "Operating reserve"]
bad = []
for f in sys.argv[1:] or [H + "/capital/ledger.csv", H + "/capital/ledger_example_INVENTED.csv"]:
    got = 0.0; ok = {}; used = {}; n = os.path.basename(f); R = list(csv.DictReader(open(f, encoding="utf-8")))
    for i, r in enumerate(R, 2):
        e = lambda s: bad.append(f"{n} line {i}: {s}")
        try:
            datetime.date.fromisoformat(r["date"]); a = float(r["amount_usd"]); assert a > 0
        except (ValueError, AssertionError, TypeError): e("needs a date and an amount above zero"); continue
        k = (r["project"], r["category"])
        if r["kind"] == "received": got += a; continue
        if r["category"] not in CAT: e("unknown category")
        if r["milestone"] not in list("ABCDEF") or not r["project"]: e("needs a project and a stage A to F")
        if r["kind"] == "authorized":
            ok[k] = ok.get(k, 0) + a
            if sum(ok.values()) > got + 1e-9: e("more authorized than received")
        elif r["kind"] == "spent":
            used[k] = used.get(k, 0) + a
            if used[k] > ok.get(k, 0) + 1e-9: e("spent more than was authorized for this project and category")
            if not (r["deliverable"] and r["result"] and r["evidence_url"].startswith("https://")): e("spent, but no deliverable, result or evidence link")
            try:
                if abs(a - float(r["budget_usd"]) - float(r["variance_usd"])) > .005: e("variance is not spent minus budget")
            except ValueError: e("needs budget and variance")
        else: e("unknown kind")
    if "INVENTED" not in n and any("example" in (r["project"] + r["evidence_url"]).lower() for r in R): bad.append(n + ": an invented example is in the real ledger")
    print(f"{n}: {len(R)} rows")
p = subprocess.run([sys.executable, "-B", H + "/capital/make_capital.py", "--check"], capture_output=True, text=True); print(p.stdout.strip())
if p.returncode: bad.append("scenario pages are wrong or out of date")
print(*bad, sep="\n"); print("FAIL" if bad else "PASS"); sys.exit(bool(bad))
