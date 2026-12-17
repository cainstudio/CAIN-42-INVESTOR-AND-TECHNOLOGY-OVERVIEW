#!/bin/bash
# Runs CAIN-42's public demonstrations from fresh copies. Needs git, curl and Python 3.10+. Nothing is installed.
# usage: ./run_all.sh [--full]    --full also rebuilds the CIE-1 inheritance study's checks (needs g++, slow)
set -u; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; cd "$T" || exit 1; fail=0; G=https://github.com/cainstudio
say(){ printf '\n=== %s\n' "$*"; }; result(){ if [ "$1" = 0 ]; then echo "PASS: $2"; else echo "FAIL: $2"; fail=1; fi; }
say "1. Live decision service: may an unknown agent read? delete?"
ask(){ curl -sS -m 20 -X POST -H 'content-type: application/json' -d "{\"action\":\"$1\",\"resource\":\"production-db\"}" https://cainstudio.online/api/v1/decision | python3 -I -c 'import json,sys; d=json.load(sys.stdin); print(d["action"], d["decision"], d["enforcement"], d["evidence_id"])'; }
a=$(ask read); b=$(ask delete); echo "$a"; echo "$b"; [[ $a == "read ALLOW"* && $b == "delete DENY"* ]]; result $? "decision service answers"
say "2. Unified loop: learning, invention, inheritance, transfer, permits, evidence"
git clone -q --depth 1 $G/cain42-unified-loop-demo && (cd cain42-unified-loop-demo && python3 -B demo.py 113 && ./verify.sh); result $? "unified loop demo and its checks"
say "3. Reproducible research: recompute MERT-3's verdicts from raw scores"
git clone -q --depth 1 $G/cain42-mert-3-feedback-study && (cd cain42-mert-3-feedback-study && sha256sum --quiet -c SHA256SUMS RAW.sha256 && python3 -B analyze.py raw.tsv | diff -q - RESULTS.txt >/dev/null); result $? "MERT-3 verdicts reproduced"
say "4. CAIN Studio Lab: recheck a finished experiment and run 20 answers again"
git clone -q --depth 1 $G/cain-studio-lab && (cd cain-studio-lab && python3 -B lab.py verify examples/change-making/experiment.json --rerun 20); result $? "lab example rechecked"
if [ "${1:-}" = --full ]; then say "5. CIE-1 inheritance study"; git clone -q --depth 1 $G/cain42-cie-1-inheritance-study && (cd cain42-cie-1-inheritance-study && ./verify.sh); result $? "CIE-1 rechecked"; fi
echo; [ $fail = 0 ] && echo "ALL PASS" || echo "SOMETHING FAILED"; exit $fail
