# Writes CHECKLIST.md from the skill, so the one-page list can never disagree with it: python3 tools/make_checklist.py
import re, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
s = open("skill/design-review/SKILL.md").read()
out = ["# Design review checklist", "", "Most common mistake first. Answer each: PASS, FAIL (where), or NOT CHECKED (what was missing); for 6, the taste step, DONE or NOT DONE.",
       "Generated from skill/design-review/SKILL.md, which has a real example for each check.", ""]
for m in re.finditer(r"^### (\d+)\. (.+?)\n(.*?)(?=^### |\Z|^## )", s, re.S | re.M):
    n, title, body = m.groups()
    rule = re.search(r"- \*\*(Pass rule|Done when):\*\* (.+?)(?=\n- \*\*|\n\n|\Z)", body, re.S)
    out.append(f"- [ ] **{n}. {title}**  \n      {(lambda t: t[0].upper() + t[1:])(re.sub(r'\s+', ' ', rule.group(2)).strip())}")
n = len(out) - 5
assert n == 12, f"expected 12 checks, read {n}"
open("CHECKLIST.md", "w").write("\n".join(out) + "\n")
print("CHECKLIST.md:", n, "checks")
