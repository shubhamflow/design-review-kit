#!/bin/bash
# Runs the count-your-own prompt on the sample notes, exactly as a reader would paste it.
# From the repo root: bash count-your-own/proof/run.sh claude|codex
here="$(cd "$(dirname "$0")" && pwd)"; ai=$1; empty=$(mktemp -d)
T=$(command -v timeout || true)   # optional: stop a run that hangs after 15 minutes
prompt="$(python3 -I -c "import re,sys; t=open(sys.argv[1]).read(); print(re.search(r'\`\`\`text\n(.*?)\`\`\`', t, re.S).group(1))" "$here/../PROMPT.md")
$(cat "$here/sample-notes.md")"
if [ "$ai" = claude ]; then
  (cd "$empty" && ${T:+$T 900} claude -p "$prompt" --model sonnet --setting-sources local --strict-mcp-config \
     --disallowedTools Bash Edit Write Read Glob Grep WebFetch WebSearch Task < /dev/null > "$here/answer-$ai.md" 2> "$here/log-$ai.txt")
else
  ${T:+$T 900} "${CODEX:-codex}" exec --skip-git-repo-check --ephemeral \
    --sandbox read-only -C "$empty" -o "$here/answer-$ai.md" "$prompt" < /dev/null > "$here/log-$ai.txt" 2>&1
fi
rm -rf "$empty"; python3 -I "$here/score.py" "$ai"
