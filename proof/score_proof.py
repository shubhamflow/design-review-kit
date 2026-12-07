# Scores the proof runs and writes proof/score-<ai>.txt: python3 -I proof/score_proof.py claude|codex
# A check is proven when its fault copy FAILS it and the clean sample PASSES it. Other checks failing on a fault copy
# are listed, not judged: read each one to tell a true consequence of the fault from a false alarm. A run that cannot
# be read is reported, never scored as a pass.
import json, sys, os, re
here = os.path.dirname(os.path.abspath(__file__)); ai = sys.argv[1]; res = f"{here}/results-{ai}"
KEYS = ["records", "checks", "sizes", "states", "roles", "taste", "access", "names", "drift", "typed", "artwork", "parts"]
out = []; print = lambda s="": out.append(str(s))   # every line goes to the score file as well as the screen
faults = [f["check"] for f in json.load(open(f"{here}/faults.json"))]
def read(name):
    p = f"{res}/{name}.raw"
    if not os.path.exists(p): return None
    t = open(p).read(); m = re.search(r"\{.*\}", t, re.S)
    try: o = json.loads(m.group(0)) if m else None
    except json.JSONDecodeError: return None
    return o if o and all(k in o for k in KEYS) else None
def verdict(v): return v.split(":")[0].strip().upper().split()[0] if v else "?"
clean = read("clean")
if not clean: raise SystemExit(f"clean run unreadable for {ai}: nothing scored")
print(f"{ai}: clean sample")
for k in KEYS: print(f"   {k:8} {verdict(clean[k]):12} {clean[k][:110]}")
proven, alarms = 0, 0
print(f"\n{ai}: each fault copy")
for f in faults:
    o = read(f)
    if not o: print(f"   {f:8} UNREADABLE"); continue
    own = verdict(o[f]); others = [k for k in KEYS if k not in (f, "taste") and verdict(o[k]) == "FAIL" and verdict(clean[k]) != "FAIL"]
    ok = own == "FAIL" and verdict(clean[f]) == "PASS"; proven += ok; alarms += len(others)
    print(f"   {f:8} own check {own:12} {'PROVEN' if ok else 'NOT PROVEN'}   other checks failing: {others or 'none'}")
    if not ok: print(f"            said: {o[f][:160]}")
cf = [k for k in KEYS if k != "taste" and verdict(clean[k]) != "PASS"]
print(f"\n{ai}: {proven} of {len(faults)} checks proven · clean sample not passing: {cf or 'none'} · other checks also failing on fault copies: {alarms}")
open(f"{here}/score-{ai}.txt", "w").write("\n".join(out) + "\n"); __builtins__.print("\n".join(out))
