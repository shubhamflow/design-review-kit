# Builds one copy of the clean sample per planted fault: python3 -I make_faults.py
# Every edit's original text must occur exactly once in the clean file, or nothing is built.
import json, shutil, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
F = json.load(open("faults.json"))
for f in F:
    for fn, a, b in f["edits"]:
        n = open(f"clean/{fn}").read().count(a)
        if n != 1: raise SystemExit(f"NOT BUILT: {f['check']}: '{a[:50]}' occurs {n} times in clean/{fn}")
shutil.rmtree("faults", ignore_errors=True)
for f in F:
    d = f"faults/{f['check']}"; shutil.copytree("clean", d)
    for fn, a, b in f["edits"]:
        s = open(f"{d}/{fn}").read(); open(f"{d}/{fn}", "w").write(s.replace(a, b, 1))
    changed = [fn for fn in os.listdir("clean") if os.path.isfile(f"clean/{fn}") and open(f"clean/{fn}", "rb").read() != open(f"{d}/{fn}", "rb").read()]
    assert changed, f["check"]
print(len(F), "fault copies built:", ", ".join(f["check"] for f in F))
