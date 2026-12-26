import json, os, sys, copy
from pathlib import Path
from .conftest import ok, sh, module, ROOT
A = Path("WORK/m002_p0_3/artifacts")
V = {"baseline_c2414c1": A/"campaign_receipt_verifier.baseline.py", "M002_P0.1": A/"campaign_receipt_verifier.p01_patched.py", "M002_P0.3": A/"campaign_receipt_verifier.p03_patched.py", "M004_WP01": ROOT/"verification/campaign_receipt_verifier.py"}
def judge(w, log, receipt, p, place, export=None):
    out = {}
    for n, f in V.items():
        args = [sys.executable, "-I", "-B", f, "receipt", w.path(receipt), "--trust", w.path(w.trust), "--repo", w.repo, "--protocol", w.path(p), "--export", w.path(export or w.export()), "--files", place/"repo", "--log", place/"output.txt", "--witness-log", w.path("".join(json.dumps(e)+"\n" for e in log))]
        r = json.loads(sh(*args, cwd=w.tmp).stdout); out[n] = r["result"] + (":" + r["why"] if "why" in r else "")
    return out
def test_repro(w):
    res = []
    def rec(name, kind, log, out): res.append({"case": name, "kind": kind, "seqs": [e["seq"] for e in log], "verdicts": out})
    def last(name): return next(d for d in w.ledger.glob("runs/*") if name in d.name)
    ok(w.run(w.token(kind="exploratory", name="dev-1"), env=w.wit)); p1, d1 = w.p, last("dev-1"); r1 = json.loads((d1/"receipt.json").read_text()); e1 = w.export(); l1 = w.witness_log()
    rec("one witnessed campaign", "honest", l1, judge(w, l1, r1, p1, d1))
    ok(w.run(w.token(kind="exploratory", name="dev-2"), env=w.wit)); p2, d2 = w.p, last("dev-2"); r2 = json.loads((d2/"receipt.json").read_text()); l2 = w.witness_log()
    rec("second witnessed campaign, same ledger", "honest", l2, judge(w, l2, r2, p2, d2)); rec("first campaign, checked after the second", "honest", l2, judge(w, l2, r1, p1, d1))
    ok(w.run(w.token(name="reh-1"))); ok(w.run(w.token(kind="exploratory", name="dev-3"), env=w.wit)); p3, d3 = w.p, last("dev-3"); r3 = json.loads((d3/"receipt.json").read_text()); l3 = w.witness_log()
    rec("witnessed campaign after an unwitnessed rehearsal", "honest", l3, judge(w, l3, r3, p3, d3))
    rec("old export, log reversed (S13-F01)", "attack", l2[::-1], judge(w, l2[::-1], r1, p1, d1, e1))
    rec("last entry duplicated", "attack", l1+l1[-1:], judge(w, l1+l1[-1:], r1, p1, d1, e1))
    g = [l1[0], l1[-1]]; rec("middle entry removed", "attack", g, judge(w, g, r1, p1, d1, e1))
    m = copy.deepcopy(l1); m[0]["time"] -= 999; rec("time of an earlier entry changed", "attack", m, judge(w, m, r1, p1, d1, e1))
    m = l1[1:]; rec("first entry removed", "attack", m, judge(w, m, r1, p1, d1, e1))
    rec("old export, log cut at the same place (S13-F02)", "known limit", l1, judge(w, l1, r1, p1, d1, e1))
    Path(os.environ["OUT"]).write_text(json.dumps(res, indent=1))
