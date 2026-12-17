#!/bin/bash
# Every check of this repository. Needs python3 and, for the link check, the internet.
cd "$(dirname "$0")/.."; e=0
for c in checks/check_*.py; do echo "== $c"; python3 -B "$c" || e=1; done
[ "$1" = offline ] || { echo "== links"; python3 -B check_links.py || e=1; }
[ $e = 0 ] && echo "ALL PASS" || echo "FAIL"; exit $e
