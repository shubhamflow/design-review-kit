# Design review kit

A review for a design system, or a page built with one, with the most common mistake first, from a count of the
mistakes in one real design system's record. Twelve checks, each with a real example and a pass rule a person can apply
without writing code.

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
entries, from about eight months of working this way). Two AIs, Claude and Codex, each read every entry separately, up
to its first 4,000 characters, and sorted each mistake into the same 18 kinds. Both got all four fake entries right
that I slipped in to test them. They agreed on whether an entry held a mistake 93 times in 100; since most entries
held one, the stricter measure that allows for chance (Cohen's kappa) is 0.72.

The checks are in order of how often each kind came up, with both readers' counts added together. The figures are
shares of the mistakes the AI made (1,530 by Claude's count, 1,790 by Codex's):

| Check | Claude | Codex |
|---|---|---|
| 1. Records | 13.7% | 16.4% |
| 2. Checks | 15.9% | 13.4% |
| 3. Sizes | 12.3% | 14.1% |
| 4. States | 6.6% | 6.2% |
| 5. Roles | 4.9% | 6.8% |
| 6. Taste | 3.4% | 7.0% |
| 7. Access | 4.8% | 5.3% |
| 8. Names (wrong and made-up names) | 4.4% | 3.8% |
| 9. Drift | 3.6% | 3.3% |
| 10. Typed values | 3.5% | 2.4% |
| 11. Artwork | 1.7% | 3.0% |
| 12. Parts | 1.2% | 0.9% |

The rest, 24% by Claude's count and 17% by Codex's, were kinds no check here looks for: misreading how a tool
behaves, a skipped step, a bug in a script, copy changed from its source, and a few others. Most of those happen in
the tools and the process, not in the design you'd review.

Made-up names, hand-typed values, naming slips and rebuilt components, the mistakes most often written about, were
7% to 9% together. Most of the record (83% of entries) falls in August and September.

## How it was proven

Every check had to fail on its own planted fault and pass on a clean copy. [`proof/`](proof/) holds a small sample
design system in a made-up brand, and `faults.json` plants one fault in each of eleven copies (taste is a step for a
person, so it has no fault). Each AI reviewed each copy once, from a fresh folder, given only `SKILL.md`, a list of the
sample's files and the answer format. Claude ran as Sonnet in Claude Code; Codex ran as gpt-6-astra at high
reasoning effort. Both ran with their usual setup on my machine.

| | Claude | Codex |
|---|---|---|
| Each planted fault failed by its own check | 11 of 11 | 11 of 11 |
| Clean copy passed every check | yes | yes |
| Copies where a second check also failed | 5 of 11 | 6 of 11 |

I read every second failure (8 checks for Claude, 9 for Codex). Each one is a true consequence of its fault, for the
right reason: a missing focus ring breaks the documentation's promise of one, and the accessibility rule too. One gap
in the clean answers: Claude's States answer judged how the states look and didn't mention switching a variant. The
answers are in `proof/results-claude/` and `proof/results-codex/`, the scores in `proof/score-claude.txt` and
`proof/score-codex.txt`.

These are the final runs (8 December 2026). Earlier runs of the same proof found flaws in the sample and in the
skill's wording, which I fixed before running it again.

The count-your-own prompt was proven the same way, on 24 made-up notes with 19 known mistakes across 17 of the 18
kinds ([`count-your-own/proof/`](count-your-own/proof/)):

| | Claude | Codex |
|---|---|---|
| Notes judged right (a mistake, or none) | 24 of 24 | 24 of 24 |
| Known mistakes found, with the right kind | 18 of 19 | 19 of 19 |
| Who made or caught it, where the notes say | 3 of 3 | 3 of 3 |

Claude's one miss: it filed twelve gaps off the spacing scale as hand-typed values; the key says a wrong gap. Both
readings are fair. The scorer's own check, `python3 -I count-your-own/proof/score.py --control`, shows it fails an
answer with the kinds shifted, with every note marked "none", or with two notes missing.

### Run the proof yourself

You need Python 3, Node.js, and the Claude Code or Codex command line. Run everything from the repo root. Running a
proof replaces the published answers in `proof/results-<ai>/` with your own, and scoring rewrites the score file.

```sh
npm install playwright && npx playwright install chromium
python3 proof/make_faults.py                      # builds the eleven faulty copies
node proof/render.js proof/clean proof/faults/*   # pictures at every width the skill names
bash proof/run_proof.sh claude                    # or: codex
python3 -I proof/score_proof.py claude            # or: codex
bash count-your-own/proof/run.sh claude           # or: codex (it scores itself when done)
```

## What it can't do

- It reviews what it is shown. A width, state or file it doesn't get is "not checked", never passed.
- Several checks sample (five facts, five values), and each check was proven on one planted fault. Passing means a
  reviewer looked for these eleven kinds of breakage and didn't find them, not that none is there. Whether the work
  is good is still your call.
- The order comes from one system, one designer and five months of its record, read by two AIs. Count your own.

## Licence

MIT. Use it, change it, share it.
