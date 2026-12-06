# Scores a count-your-own answer against the known answers: python3 -I proof/score.py claude|codex
# Per entry: did it find a mistake where there is one (and none where there is none), and is the known kind among
# the kinds it gave. Extra mistakes are listed, not failed. Who made / caught is scored only where the notes say so.
import json, re, sys, os, collections
here = os.path.dirname(os.path.abspath(__file__)); ai = sys.argv[1]
key = json.load(open(f"{here}/key.json")); t = open(f"{here}/answer-{ai}.md").read()
rows = collections.defaultdict(list)
for m in re.finditer(r"^\|\s*(2026-\d\d-\d\d)\s*\|\s*([\w ]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", t, re.M):
    rows[m.group(1)].append((m.group(2).strip().lower().replace(" ", "_"), m.group(3).strip().lower(), m.group(4).strip().lower()))
missing = [d for d in key if d not in rows]
if len(missing) > 2: raise SystemExit(f"{ai}: answer unreadable or incomplete, {len(missing)} entries missing: nothing scored")
has_ok = kind_ok = 0; extras = []; wrong = []
for d, want in key.items():
    got = [r for r in rows.get(d, []) if r[0] != "none"]
    if bool(got) == bool(want): has_ok += 1
    else: wrong.append(f"{d}: expected {'a mistake' if want else 'none'}, got {[g[0] for g in got] or 'none'}")
    for k, made, caught in want:
        if any(g[0] == k for g in got): kind_ok += 1
        else: wrong.append(f"{d}: expected kind {k}, got {[g[0] for g in got]}")
    extra = [g[0] for g in got if g[0] not in {w[0] for w in want}]
    if extra and want: extras.append(f"{d}: also {extra}")
spot = {"2026-03-06": ("caught", "owner"), "2026-03-20": ("caught", "owner"), "2026-03-31": ("made", "before")}
spot_ok = 0
for d, (field, val) in spot.items():
    g = [r for r in rows.get(d, []) if r[0] != "none"]
    if g and val in (g[0][2] if field == "caught" else g[0][1]): spot_ok += 1
    else: wrong.append(f"{d}: expected {field} {val}, got {g[0] if g else 'nothing'}")
n_m = sum(len(v) for v in key.values())
print(f"{ai}: mistake or none right {has_ok} of {len(key)} · known kind found {kind_ok} of {n_m} · who made/caught {spot_ok} of {len(spot)}")
for w in wrong: print("   MISS", w)
for e in extras: print("   extra", e)
