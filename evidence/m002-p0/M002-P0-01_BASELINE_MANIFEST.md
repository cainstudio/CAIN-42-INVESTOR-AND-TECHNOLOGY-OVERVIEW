# M002-P0-01 Baseline and Source Manifest

Date: 2026-12-25 (local session). No production changes made. Read-only inspection.

## Live local clones inspected (read-only)

| Repo (local) | Branch | HEAD | Tree | Dirty files | Notes |
|---|---|---|---|---:|---|
| /root/scan12/clones/CAIN-42-INVESTOR-AND-TECHNOLOGY-OVERVIEW | main | 138f69dcfe35bb59eb9be2139440efd30c5caa91 | 7a086484d49d48e76359ed6115c9963978c10d7a | 0 | matches origin/main at inspection |
| /root/scan12/clones/cain-42-rsi-x | main | e49e58dd679c0f1297c8a4c00f3d167e4bae0f54 | 2bb9a6bb97d68f86ef4716d27efd049113dd2cf5 | 0 | Scan 10 anchor; diverges from expected integration base e81a2d2f |
| /root/cain42-mcpgate-core | evolution/mcp-gateway | f56500bfd5ea004de3a075a215996119c2d23dc2 | 7018a421cdf81b058cd0ccf794094a0a178229a7 | 0 | diverges from historical reference df108a0 (tag v0.5.0) |
| /root/scan12/clones/cain42-prompt-firewall-core | main | 7807f34514e286f2d62ab320e34fb262fa52dd38 | 7c353cbae309a22913dc42f06b7c9e803f347e0e | 0 | historical ref; Scan 13 noted main 5ffd4e54 / untagged v0.5.8-prep later |

## Historical references (from mission) — divergence recorded

| Component | Expected/reference | Observed local | Status |
|---|---|---|---|
| Overview | 138f69d | 138f69d | MATCH |
| Portal | 945c653 | origin/main 945c653 | MATCH |
| MCPGate | df108a0 (v0.5.0) | local clone f56500b (evolution/mcp-gateway) | DIVERGED (different branch/commit) |
| RSI-X integration base | e81a2d2f | local clone e49e58dd (Scan 10 anchor) | DIVERGED (older anchor clone) |
| Scan 10 anchor | e49e58dd | present | MATCH |

## Environment
- OS: Linux (workspace /root)
- Python: 3.13.5 (per Scan 13 report context; not re-benchmarked)
- No production systems touched. No frozen evidence modified.

## Frozen/protected (not modified)
- /root/cain42_evidence/scan13/* (auditor-signed artifacts)
- V3.2 continuation/review packages
- Scan 10/12/13 historical records
- All existing user working trees
