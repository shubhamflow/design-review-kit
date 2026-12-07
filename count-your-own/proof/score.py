# Scores a count-your-own answer against the known answers and writes proof/score-<ai>.txt.
# From the repo root: python3 -I count-your-own/proof/score.py claude|codex
#                     python3 -I count-your-own/proof/score.py --control   (proves the scorer fails wrong answers)
# Per entry: did it find a mistake where there is one (and none where there is none); is each known mistake's kind
# among the kinds it gave for that entry. A missing entry is wrong, never "none". Extra mistakes are listed, not failed.
# Who made / caught is scored only where the notes say so. Totals and shares at the end of an answer are not scored.
import json, re, sys, os, collections
here = os.path.dirname(os.path.abspath(__file__))
key = json.load(open(f"{here}/key.json"))
SPOT = {"2026-03-06": ("caught", "owner"), "2026-03-20": ("caught", "owner"), "2026-03-31": ("made", "before")}
N_MISTAKES = sum(len(v) for v in key.values()); N_KINDS = len({m[0] for v in key.values() for m in v})

def score(text):
    rows = collections.defaultdict(list)
    for m in re.finditer(r"^\|\s*(2026-\d\d-\d\d)\s*\|\s*([\w ]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", text, re.M):
        rows[m.group(1)].append((m.group(2).strip().lower().replace(" ", "_"), m.group(3).strip().lower(), m.group(4).strip().lower()))
    missing = [d for d in key if d not in rows]
    if len(missing) > len(key) // 2: return None, [f"unreadable: {len(missing)} of {len(key)} entries missing"]
    has_ok = kind_ok = spot_ok = 0; notes = []
    for d, want in key.items():
        if d in missing: notes.append(f"MISS {d}: no answer for this entry"); continue
        got = [r for r in rows[d] if r[0] != "none"]
        if bool(got) == bool(want): has_ok += 1
        else: notes.append(f"MISS {d}: expected {'a mistake' if want else 'none'}, got {[g[0] for g in got] or 'none'}")
        left = [g[0] for g in got]
        for k, made, caught in want:
            if k in left: kind_ok += 1; left.remove(k)
            else: notes.append(f"MISS {d}: expected kind {k}, got {[g[0] for g in got]}")
        if left and want: notes.append(f"extra {d}: also {left}")
    for d, (field, val) in SPOT.items():
        g = [r for r in rows.get(d, []) if r[0] != "none"]
        if g and val in (g[0][2] if field == "caught" else g[0][1]): spot_ok += 1
        else: notes.append(f"MISS {d}: expected {field} {val}, got {g[0] if g else 'nothing'}")
    return (has_ok, kind_ok, spot_ok), notes

def line(ai, r):
    return (f"{ai}: mistake or none right {r[0]} of {len(key)} · known mistakes found by kind {r[1]} of {N_MISTAKES} "
            f"({N_KINDS} kinds) · who made/caught {r[2]} of {len(SPOT)}")

if sys.argv[1] == "--control":
    kinds = sorted({m[0] for v in key.values() for m in v})
    def answer(f): return "\n".join(f"| {d} | {k} | {mb} | {cb} | x |" for d, want in key.items() for k, mb, cb in (f(want) or [("none", "-", "-")]))
    perfect = answer(lambda w: list(w))
    shifted = answer(lambda w: [(kinds[(kinds.index(k) + 1) % len(kinds)], mb, cb) for k, mb, cb in w])
    all_none = answer(lambda w: [])
    two_gone = "\n".join(l for l in perfect.split("\n") if not l.startswith(("| 2026-03-02", "| 2026-03-04")))
    full = (len(key), N_MISTAKES, len(SPOT))
    res = {"perfect": score(perfect)[0], "kinds shifted": score(shifted)[0], "every entry none": score(all_none)[0],
           "two entries missing": score(two_gone)[0]}
    for name, r in res.items(): print(f"control {name:20} {r}")
    ok = res["perfect"] == full and all(res[n] != full for n in res if n != "perfect") and res["kinds shifted"][1] == 0 \
         and res["every entry none"][1] == 0 and res["two entries missing"][0] == len(key) - 2
    print("control:", "the scorer gives full marks only to the right answer" if ok else "FAILED: the scorer can pass a wrong answer")
    sys.exit(0 if ok else 1)

ai = sys.argv[1]
r, notes = score(open(f"{here}/answer-{ai}.md").read())
if r is None: raise SystemExit(f"{ai}: {notes[0]}: nothing scored")
out = [line(ai, r)] + ["   " + n for n in notes]
open(f"{here}/score-{ai}.txt", "w").write("\n".join(out) + "\n"); print("\n".join(out))
