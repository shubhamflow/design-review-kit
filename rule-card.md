# Rule card

A written rule didn't stop its mistake coming back in my count. A rule with a check behind it, proven to fail, is the
version I trust. One card per rule; keep them next to your rules.

| | |
|---|---|
| **Rule** | One sentence, specific enough that anyone can tell whether a page follows it. |
| **Why** | The mistake that taught it, and the date. |
| **The check** | Who or what checks it (a person, a script, an AI with a skill), how, and its pass rule. |
| **Proof it can fail** | The fault you planted on purpose, and the date the check failed on it. |
| **Look again** | When you will plant the fault again, because checks go blind as things change. |

## A filled example

| | |
|---|---|
| **Rule** | Every button shows a visible focus ring: 2px, Ink, 2px outside its edge. |
| **Why** | A button's focus state looked exactly like its default, and no check caught it. The owner did (19 August 2026). |
| **The check** | Check 4 (States) and check 7 (Access) in `skill/design-review/SKILL.md`: put every state side by side; tab through every control. |
| **Proof it can fail** | `proof/faults.json`, "states": the focus outline removed. Both AIs failed the States check on it, and passed the clean copy (proof run, 8 December 2026). |
| **Look again** | Whenever the button changes. |
