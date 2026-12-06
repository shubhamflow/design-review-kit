#!/bin/bash
# Proves the review skill: one AI reviews the clean sample and each one-fault copy, cold, under a neutral folder name.
#   bash proof/run_proof.sh claude|codex [one fault name, to re-run only that copy]
# Each fault copy must FAIL its own check; the clean sample must PASS every check. Score: python3 -I proof/score_proof.py
set -u
here="$(cd "$(dirname "$0")" && pwd)"; ai=$1; only=${2:-}; out="$here/results-$ai"   # optional: one fault name, to re-run just that copy
[ -z "$only" ] && rm -rf "$out"; mkdir -p "$out"
T=$(command -v timeout || true)   # optional: stop a run that hangs after 15 minutes
export T
KEYS="sizes, records, checks, taste, roles, states, access, drift, artwork, typed, names, parts"
ASK="Review the design work in this folder using the review skill below. The folder holds: tokens.css (the code's tokens),
design-tokens.json (the same tokens exported from the design file), components.css (the library's component code),
components.md (component documentation), docs.md (the design system's written record), page.html and states.html
(built with the system), check-report.md (a report from an automated check), logo.png and photo.svg (artwork; the
logo's master is 160 by 40), and screens/ (pictures of exactly what a window shows: page-320.png, page-390.png,
page-768.png, page-1280.png, page-1440.png and page-1920.png are page.html at those widths scrolled top to bottom,
page-1280x520.png is the first screen of a 1280 by 520 window, states-1280.png is states.html). This folder is the whole subject. Open the files and the pictures; you may compute
contrast ratios. Where the skill asks for an action you cannot take here (pressing Tab, switching a variant), judge it
from the code that drives it. Apply every check in the skill. Change nothing.
Answer with ONE JSON object and nothing else, no code fences, with exactly these keys, in this order: $KEYS.
Each value is a string starting with PASS, FAIL: <what and where>, NOT CHECKED: <what was missing>, DONE: or NOT DONE.

THE SKILL:
$(cat "$here/../skill/design-review/SKILL.md")"
run_one() {   # $1 = source folder, $2 = label for the results
  local w; w=$(mktemp -d)/sample; cp -R "$1" "$w"
  if [ "$ai" = claude ]; then
    (cd "$w" && ${T:+$T 900} claude -p "$ASK" --model sonnet --setting-sources local --strict-mcp-config \
       --allowedTools Read Glob Grep > "$out/$2.raw" 2> "$out/$2.err")
  else
    imgs=(); for f in "$w"/screens/*.png; do imgs+=(-i "$f"); done
    ${T:+$T 900} "${CODEX:-codex}" exec --skip-git-repo-check --ephemeral \
       --sandbox read-only -C "$w" "${imgs[@]}" -o "$out/$2.raw" -- "$ASK" < /dev/null > "$out/$2.log" 2>&1
  fi
  echo "exit=$? $2 $(date +%H:%M:%S)" >> "$out/runs.txt"; rm -rf "$(dirname "$w")"
}
export -f run_one; export ai out ASK
{ [ -z "$only" ] && printf '%s\0%s\0' clean "$here/clean"
  for d in "$here"/faults/*/; do n=$(basename "$d"); [ -z "$only" ] || [ "$n" = "$only" ] && printf '%s\0%s\0' "$n" "${d%/}"; done; } |
  xargs -0 -n 2 -P 4 bash -c 'run_one "$1" "$0"'   # NUL-separated: the folder path has spaces
echo "done $(date +%H:%M:%S)"
