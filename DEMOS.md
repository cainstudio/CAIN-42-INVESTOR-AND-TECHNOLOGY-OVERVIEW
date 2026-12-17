# See it work
**AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL.** Every command here works from any ordinary computer, with no account and no access to our servers.

**Run the main ones together** (git, curl, Python 3.10 or newer; a few minutes):
```bash
git clone https://github.com/cainstudio/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW
cd CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW && ./demos/run_all.sh
```
Expected last line: `ALL PASS`. What we got is in [demos/OUTPUT.txt](demos/OUTPUT.txt).

| What you want to see | Where | Time |
|---|---|---|
| Controlled agent action | [1. Live decision service](#1-ask-the-live-decision-service) | Seconds |
| The whole loop, before and after, inheritance, transfer | [2. Unified loop](#2-watch-the-whole-loop) | About a minute |
| A complete self-improvement experiment | [3. IMPROVER-1](#3-follow-a-complete-self-improvement-experiment) | Read, or hours to rerun |
| Inheritance across generations, full study | [4. CIE-1](#4-recheck-the-inheritance-study) | Minutes or more |
| A result you can recompute | [5. MERT-3](#5-recompute-a-published-result) | Seconds |
| Something outsiders have rerun | [6. KSR-81R](#6-rerun-what-an-outsider-reran) | 6 to 30 minutes |
| Checking signed evidence | [7. MCPGate records](#7-check-signed-evidence) | Seconds |
| Your own fair experiment | [8. CAIN Studio Lab](#8-run-your-own-fair-experiment) | Minutes |

## 1. Ask the live decision service
```bash
curl -s -X POST -H 'content-type: application/json' \
  -d '{"action":"delete","resource":"production-db"}' https://cainstudio.online/api/v1/decision
```
**Expect** `"decision":"DENY","enforcement":"BLOCK"`. Change `delete` to `read` and expect `ALLOW`. Or use [the page](https://cainstudio.online/demo).
**Limits:** this shows the decision. Nothing is really read or deleted. For customers, blocking is off until they turn it on.

## 2. Watch the whole loop
```bash
git clone https://github.com/cainstudio/cain42-unified-loop-demo && cd cain42-unified-loop-demo
python3 demo.py 113  # one typical run
./verify.sh          # recheck the full 24-seed study
```
**Expect** the whole loop to solve far more puzzles than blind search at the same work limit. Results and limits: [its README](https://github.com/cainstudio/cain42-unified-loop-demo#readme).
**Limits:** made-up puzzles, built to share structure. The permit gate is a teaching version, not MCPGate.

## 3. Follow a complete self-improvement experiment
[IMPROVER-1](https://github.com/cainstudio/cain42-improver-1-self-improvement-test) asks whether an improver that improves itself becomes a better improver. The plan, code and [reading rules](https://github.com/cainstudio/cain42-project-genesis-omega/blob/main/QUALIFICATION_LADDER.md) were public before its final runs.
**Expect** a mixed result: the evolved improver makes better solvers, but the original does as well with the same rounds of edits. `./verify.sh` there rescores one lineage in about 5 minutes. **Limits:** made-up worlds; both scorings by sessions of the same AI model.

## 4. Recheck the inheritance study
```bash
git clone https://github.com/cainstudio/cain42-cie-1-inheritance-study && cd cain42-cie-1-inheritance-study && ./verify.sh
```
Needs g++ with C++20. **Expect** `PASS`. **Limits:** inheriting helped only while the world stayed the same; it did harm after a full change.

## 5. Recompute a published result
```bash
git clone https://github.com/cainstudio/cain42-mert-3-feedback-study && cd cain42-mert-3-feedback-study
sha256sum -c SHA256SUMS RAW.sha256 && python3 analyze.py raw.tsv | diff - RESULTS.txt && echo "same results"
```
**Expect** `same results`. **Limits:** this recomputes verdicts from our raw scores. The README there shows how to rerun the experiment itself.

## 6. Rerun what an outsider reran
The [KSR-81R kit](https://github.com/cainstudio/cain-43-independent-reproduction) is the engine that Darla Brown reran on their own device and [signed a report about](https://zenodo.org/records/25246277) (run output not public yet).
**Limits:** that engine [shows no gain from recursion at equal compute](https://github.com/cainstudio/cain42-agi-rsi-superorganism-evidence-2026-12-14/blob/main/corrections-2026-12-15/README.md#3-ksr-81r). It is here because others can rerun it, not because it is our strongest finding.

## 7. Check signed evidence
```bash
pip install cryptography
git clone https://github.com/cainstudio/cain-42-mcpgate && cd cain-42-mcpgate/evidence
(cd e345r-immediate-revocation-2026-11-26 && python3 verify_e345r_offline.py | tail -1)
```
**Expect** `34/34 checks passed`. **Limits:** a pass means the record was not altered. It does not prove the record describes the world correctly.

## 8. Run your own fair experiment
```bash
git clone https://github.com/cainstudio/cain-studio-lab && cd cain-studio-lab
python3 lab.py verify examples/change-making/experiment.json --rerun 20
```
**Expect** `PASS`. Then follow its README to test your own program. **Limits:** a local preview, not part of the hosted Studio. It cannot stop a program that is determined to cheat.
