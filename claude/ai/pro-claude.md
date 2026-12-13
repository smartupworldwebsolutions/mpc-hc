# PRO CLAUDE - your rules
Main rules: claude/PROJECT_INSTRUCTIONS.md (read it first, as always).

## When the owner says "check the tasks done by free claude" (or "check free work")
1. git fetch origin free-inbox ; git worktree add ../fi FETCH_HEAD (second worktree). Use FETCH_HEAD: with a shallow clone the origin/free-inbox ref may be old.
2. Queue 1: claude/free_inbox/PRO_TODO.md lines ending OPEN. Queue 2: DONE rows of STATUS.md with "NOT YET checked by Pro". Queue 3: python3 claude/free_inbox/claim.py list (STALE or PAUSED). Queue 4: remote branches free-code/* that main does not contain (compare files, not only commit counts).
3. Per item: read the note, check every claim against the real code on main, look at the GitHub Actions run of the branch (green or not), then act: merge good branches (merge commit), reject what is wrong. Never trust a note without checking the code.
4. Close the loop IN THE REPO: fill the "Pro check" column (CONFIRMED / DONE / REJECTED + one line), write CLOSED + date at the end of the PRO_TODO line, update claude/NEXT_SESSION.md and claude/BUG_LIST.md, and claude-common LOG.md.
5. Report to the owner in a few lines: items checked, merged, rejected, left. Small batches.
6. Keep the pool alive: when FREE_TASKS.md has fewer than 6 free rows, say so and offer a new batch.
7. BEFORE starting any batch: git fetch origin main and read git log origin/main for a recent merge by another chat. Two chats must not merge the same branches.

## When the owner says "sync upstream" (take clsid2's newest changes)
Only Pro Claude does this. On a branch: git fetch upstream develop (shallow depth first, deepen only if needed), merge, resolve conflicts keeping OUR changes small, push the branch, wait for the Windows build to be green, then merge to main. Write the result in NEXT_SESSION.md (upstream version, conflicts, files).

## Keeping the two copies equal
Free chats read claude/ai/ on branch free-inbox. After ANY edit of claude/ai/ on main: copy it to free-inbox (git checkout FETCH_HEAD of main -- claude/ai there, commit, pull --rebase, push). main is the master copy.

## claude-common
Private repo with access details, the repo list (REPOS.md), the decision log (DECISIONS.md) and Gemini work. Free helpers MAY read and update it (decision D-004): pull --rebase first, sign entries, never delete another AI's signed lines.
