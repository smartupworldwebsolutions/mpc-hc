#!/bin/sh
# Free helper pre-flight (run inside the clone, FIRST, before any work):  sh claude/ai/preflight.sh
# Sets your identity, checks out free-inbox, and tests that you are allowed to push. Changes nothing on the server.
git fetch -q origin free-inbox main 2>/tmp/pf.err || { echo "PREFLIGHT FAIL: cannot fetch the repo (token wrong or expired?)"; tail -2 /tmp/pf.err; exit 1; }
git checkout -q -B free-inbox origin/free-inbox || { echo "PREFLIGHT FAIL: cannot check out free-inbox"; exit 1; }
ID=$(python3 claude/free_inbox/claim.py me 2>/dev/null | grep -o 'F-[A-Z0-9]*' | head -1)
[ -z "$ID" ] && ID="F-UNKNOWN"
git config user.name "free helper $ID"; git config user.email "noreply@anthropic.com"
if git push --dry-run origin free-inbox >/tmp/pf.out 2>&1; then
  echo "PREFLIGHT OK: you may push. Your ID: $ID"
else
  echo "PREFLIGHT FAIL: push refused. Your ID: $ID"; tail -3 /tmp/pf.out; exit 2
fi
