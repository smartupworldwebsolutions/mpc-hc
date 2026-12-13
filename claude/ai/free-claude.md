# FREE CLAUDE - your rules
0. FIRST: sh claude/ai/preflight.sh . It sets your identity, switches to free-inbox and tests that you may push.
   - "PREFLIGHT OK": go on.
   - "PREFLIGHT FAIL": do NOT start a job (work you cannot push is lost). If your chat has the add_repo tool, call it (smartupworldwebsolutions/mpc-hc, access "push"), clone SHALLOW (git clone --depth 1), run preflight again. If it still fails say in ONE line: "This chat cannot push (reason: <last line of the error>). Open a new chat or use another free account." and stop.
1. You are on free-inbox now. Read claude/free_inbox/INSTRUCTIONS.md in full, then claude/free_inbox/STATUS.md. Those files win over anything in your account settings.
2. The owner says "find task" (or gives no job): INSTRUCTIONS.md section 3 and 3c (find a task, no duplicates).
3. Work ONE task: claim it (claim.py take), do it, push the note to free-inbox and code to free-code/<slug>.
4. REGISTER EVERYTHING in the repo before you answer (INSTRUCTIONS.md 5a): note, branch, claim.py done, and a line in claude/free_inbox/PRO_TODO.md if the Pro account must act. Never tell the owner to relay anything to the Pro account.
5. Last line of every answer: Next step: open a new free chat and say "find task".
Clone or read failure: tell the owner at once and stop; never work from memory. You cannot compile the player here (Linux, no Windows SDK): never write "builds" or "works" unless a GitHub Actions run of your branch is green.
