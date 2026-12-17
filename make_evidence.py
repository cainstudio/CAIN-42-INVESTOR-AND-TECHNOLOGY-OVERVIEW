"""Writes EVIDENCE.md: the exact version of every repository the hub relies on. Run before each release."""
import json, re, subprocess
USE = [("cain42-unified-loop-demo", "Unified loop demo and study"), ("cain-studio-lab", "Local lab for fair experiments"), ("cain42-cie-1-inheritance-study", "Inheritance across generations"),
 ("cain42-onjob-1-learning-study", "Learning from its own work"), ("cain42-mert-3-feedback-study", "Recompute-it-yourself example"), ("cain42-improver-1-self-improvement-test", "Improver test (running on 17 December 2026)"),
 ("cain42-project-genesis-omega", "Comparison with other labs; qualification ladder"), ("cain42-agi-rsi-superorganism-evidence-2026-12-14", "Research headquarters and capability ledger"), ("cain42-hiercomp-2-inverse-rsi", "Inventing reusable parts"),
 ("cain-42-claim-governed-memory", "Shared memory study"), ("cain-42-mcpgate", "Signed enforcement records"), ("cain-43-independent-reproduction", "KSR-81R kit, rerun by an outsider"), ("cain-42-external-review-ledger", "Amanda's signed review"), ("cain42-common-core", "One engine for outside puzzles (development)"), ("CAIN42-GENERATIONAL-RSI", "Generations on two axes"), ("CAIN42-OMEGA-ULTIMATE-RSI-INTELLIGENCE-LOOPS", "Check of older numbers; five-loop program"), ("cainstudio", "Profile and claim registry")]
gh = lambda p, q: subprocess.run(["gh", "api", p, "-q", q], capture_output=True, text=True).stdout.strip()
L = ["# Exact versions", "Read from GitHub on 17 December 2026. Links go to the version we relied on; newer ones may exist.", "", "| Repository | Used for | Commit | Release |", "|---|---|---|---|"]
for r, w in USE:
    c = gh(f"repos/cainstudio/{r}/commits/HEAD", ".sha"); t = gh(f"repos/cainstudio/{r}/releases?per_page=1", ".[0].tag_name // empty")
    assert re.fullmatch("[0-9a-f]{40}", c), r
    L.append(f"| [{r}](https://github.com/cainstudio/{r}/tree/{c}) | {w} | `{c[:10]}` | {f'[{t}](https://github.com/cainstudio/{r}/releases/tag/{t})' if t else '-'} |")
L += ["", "Darla Brown's signed report: [Zenodo 25246277](https://zenodo.org/records/25246277). Live pages (prices, limits, decision service) were read on the same day and can change."]
open("EVIDENCE.md", "w").write("\n".join(L) + "\n")
