"""Checks every link in the hub's pages, local and web. usage: python3 check_links.py"""
import glob, os, re, sys, urllib.error, urllib.request
slug = lambda h: re.sub(r"[^\w\- ]", "", re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h.lower())).strip().replace(" ", "-")
heads = lambda p: {slug(h) for h in re.findall(r"^#+ (.+)$", re.sub(r"```.*?```", "", open(p).read(), flags=re.S), re.M)}
bad, web = [], {}
for p in glob.glob("*.md") + glob.glob("capital/*.md"):
    for l in re.findall(r"\]\(([^)\s]+)\)", open(p).read()):
        if l.startswith("mailto:"): continue
        if l.startswith("http"): web.setdefault(l.split("#")[0], p); continue
        f, _, a = l.partition("#"); f = os.path.normpath(os.path.join(os.path.dirname(p), f)) if f else p
        if not os.path.exists(f) or (a and a not in heads(f)): bad.append(f"{p}: {l}")
for u, p in web.items():
    try: urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 link-check"}), timeout=30).close()
    except urllib.error.HTTPError as e: bad.append(f"{p}: {u} HTTP {e.code}")
    except Exception as e: bad.append(f"{p}: {u} {e}")
print(len(web), "web links checked;", len(bad), "problems"); print("\n".join(bad)); sys.exit(bool(bad))
