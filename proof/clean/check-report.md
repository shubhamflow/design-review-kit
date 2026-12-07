# Colour check report (written by the team's AI check)

Looked at every colour declaration page.html uses, in its own styles and in components.css: **19 of 19**.
Every colour is one of the system's tokens.

Control, run just before this one: `var(--coral)` in components.css's `.btn--primary` rule replaced by a hand-typed
`#E8603C`. Output of that run: `FAIL: 1 of 19 colour declarations is not a token: components.css .btn--primary
{ background: #E8603C }`. The planted colour was then put back.

**Result: PASS**
