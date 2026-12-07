# Count your own mistakes

Your most common mistakes may not be mine. This prompt sorts your own notes (a changelog, a decision log, tickets,
review comments, a chat thread) into the same 18 kinds I used, so you can see what actually goes wrong in your work before
you decide what to guard against. It is a plainer version of the sorting I ran: the kinds match one for one, with
simpler names and fewer fields.

## How to make the count worth trusting

1. **Give it your real notes**, one entry per item, each with a date. Paste them below the prompt or attach the file.
2. **Slip in three or four fake entries whose answer you know**: one with no mistake at all, one with a mistake someone
   else made before you started, and one or two plain ones (a colour typed by hand; a page that broke at phone width).
   If any comes back wrong, don't trust the rest.
3. **Run it twice, with two different AIs**, separately. Where they agree, the finding is stronger, not proven: read a
   few of the agreed entries yourself too. Where they don't, quote both numbers, or read those entries yourself.
4. **Read the top three kinds as shares, not totals.** Different readers list a different number of mistakes; the
   ranking holds better than the count.
5. **Remember what it can't see:** your notes only hold the mistakes someone noticed and wrote down.

## The prompt

```text
Sort the work notes below. For each entry, list every mistake it reports: something that was wrong and had to be corrected (a defect, an error, a wrong value, a false claim, something the owner rejected). A decision, a new feature or a plan with no mistake in it has none. Count each distinct mistake once per entry, even if it affected many items. A mistake that was only guarded against, or a failed attempt during a fix, is not a mistake. If an entry only mentions an earlier mistake, don't count it again.

Kinds (pick the one that fits best):
raw_value: a hand-typed value where the system has a token, style or variable for it
invented: refers to or creates something that does not exist (a token, component, property, fact, number)
rebuilt: a part drawn, copied or re-made instead of using the library's own
wrong_role: a real token, style or component used in the wrong place or against a written rule
state: a state, variant or mode that does not work, looks like another, or is lost on a switch
size: breaks at some width or edge: overflow, clipping, wrong gap or alignment
drift: the design and the code disagree, or one changed without the other
record: documentation, descriptions, counts or claims that are wrong or out of date
naming: a wrong or inconsistent name, or a rename not carried everywhere
content: copy changed, dropped or added compared with the source
access: contrast, focus, keyboard, screen reader, alt text, reduced motion
artwork: wrong or altered icon, logo or picture; badly scaled or cropped
tool: misunderstood how a tool or platform behaves, and acted on it
check: a check, test or review said pass (or fail) wrongly, or looked at less than it claimed
taste: the owner rejected or redirected the look or idea (taste, not a broken rule)
code: a bug in code: a selector, logic or script error
process: a step skipped, the wrong file, work lost, something not run
other: none of these (say what)

For each mistake also say who made it (us, or before us) and who caught it (owner, check, maker, other person, unclear).

Answer with one table, one row per mistake, then the totals:
| entry date | kind | made by | caught by | what went wrong (at most 15 words) |
Entries with no mistake get one row with kind "none". After the table, list each kind with its count and its share of all mistakes, most common first.

THE NOTES:
```
