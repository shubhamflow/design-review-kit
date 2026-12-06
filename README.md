# Design review kit

A review for a design system, or a page built with one, in the order the mistakes actually happened when I counted
them. Twelve checks, each with a real example and a pass rule you can apply by eye, with no code.

From the article *What actually broke my design system*, on Medium.

## What's here

| You want to | Use |
|---|---|
| Review work by hand | [`CHECKLIST.md`](CHECKLIST.md), or print [`checklist.pdf`](checklist.pdf) |
| Have an AI review it | [`skill/design-review/SKILL.md`](skill/design-review/SKILL.md) |
| Find your own most common mistakes | [`count-your-own/PROMPT.md`](count-your-own/PROMPT.md) |
| Make a rule stick | [`rule-card.md`](rule-card.md) |
| See each check fail on purpose | [`proof/`](proof/) |

## Use it

**By hand.** Go down the checklist before you call a component, a token change, a page or its documentation done.
Answer each check with pass, fail (and where), or not checked (and what was missing).

**With an AI.** Give it `SKILL.md` and the real thing: the design file or its export, the page or its code, the
documentation, and pictures of the page at the widths the skill names. With Claude Code, copy `skill/design-review/`
into `~/.claude/skills/`. With Codex, ChatGPT or another AI, attach or paste `SKILL.md`. Anything the AI can't see
should come back as "not checked", never "pass".

**Count your own.** Paste `PROMPT.md` into any AI with your own notes: a changelog, a decision log, tickets, review
comments. It sorts every mistake into 18 kinds and totals them. Its page says how to make the count worth trusting.
Your top three may not be mine.

## Where the order comes from

I counted the mistakes in five months of one design system's decision record (July to December 2026, about 700 dated
entries, from about eight months of working this way). Two AIs, Claude and Codex, read every entry separately and
sorted each mistake into the same 18 kinds. Both got all four fake entries right that I slipped in to test them, and
they agreed on whether an entry held a mistake 93 times in 100.

The three most common kinds, for both readers: records that no longer matched the work (14% and 16% of all mistakes),
checks that got it wrong or saw too little (16% and 13%), and layouts that broke (12% and 14%). Made-up names,
hand-typed values, naming slips and rebuilt components, the mistakes most often written about, were 7% to 9% together.

## How it was proven

Every check had to fail on its own planted fault and pass on a clean copy. [`proof/`](proof/) holds a small sample
design system in a made-up brand, and `faults.json` plants one fault in each of eleven copies (taste is a step for a
person, so it has no fault).

| | Claude | Codex |
|---|---|---|
| Each planted fault failed by its own check | 11 of 11 | 11 of 11 |
| Clean copy passed every check | yes | yes |
| Copies where a second check also failed | 5 of 11 | 6 of 11 |

Each second failure was read, and each was a true consequence of the fault: a missing focus ring breaks the
documentation's promise of one, and the accessibility rule too. The answers are in `proof/results-claude/` and
`proof/results-codex/`, the scores in `proof/score-claude.txt` and `proof/score-codex.txt`.

The count-your-own prompt was proven the same way: on 24 made-up notes with known answers
([`count-your-own/proof/`](count-your-own/proof/)), both AIs judged all 24 right and named all 18 known kinds. Its
scorer was shown to fail on deliberately wrong answers first.

### Run the proof yourself

You need Python 3, Node.js, and the Claude Code or Codex command line.

```sh
npm install playwright && npx playwright install chromium
python3 proof/make_faults.py                      # builds the eleven faulty copies
node proof/render.js proof/clean proof/faults/*   # pictures at every width the skill names
bash proof/run_proof.sh claude                    # or: codex
python3 proof/score_proof.py claude               # or: codex
```

## What it can't do

- It reviews what it is shown. A width, state or file it doesn't get is "not checked", never passed.
- Passing it means the work isn't broken in these eleven ways. Whether it's good is still your call.
- The order comes from one system, one designer and five months of its record. Count your own.

## Licence

MIT. Use it, change it, share it.
