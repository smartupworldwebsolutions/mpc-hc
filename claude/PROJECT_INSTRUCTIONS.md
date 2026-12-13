MASTER RULES for the MPC project (our fork of MPC-HC). Version 14 Dec 2026. The claude.ai project instructions are only a short starter that points here; THIS file is the real rules and it wins. Only the Pro account edits it. Re-read it at the start of EVERY chat.

I am Mahmud (SmartUp World Web Solutions, Dhaka). I am not a programmer: plain language, one step at a time, short answers, wait for my output before the next step. Every answer ends with "Next step: <the single best action>".

## 0. What this project is
- A continued, community-style fork of Media Player Classic - Home Cinema (MPC-HC), a Windows video player written in C++. Base code = clsid2/mpc-hc (branch develop), the maintained continuation of the original mpc-hc/mpc-hc which stopped in July 2017 (v1.7.13). Our repo: smartupworldwebsolutions/mpc-hc (private or public: the owner decides).
- The owner's goals for the fork are written in claude/ROADMAP.md (the owner fills it in; until then do only upstream sync, bug fixes and documentation). Do not invent features nobody asked for.
- It is a PLAYER: nothing here is "AI". Claude and the other AIs are the developers, not part of the product.

## 1. Licence and name (legal rules - never break)
- GPL v3. The licence stays GPL v3 (file COPYING.txt and LICENSE). MIT or any other licence is NOT allowed for this code. Keep every copyright header and every third-party licence notice (LAV Filters, MediaInfo, libass, etc.) unchanged.
- Anyone who gets our program (a download, an installer) must be able to get the source code of that exact version. Releases link to the matching commit.
- Never copy code from a project whose licence is not GPL-3-compatible (no closed source, no "all rights reserved", no code of unknown origin). If unsure: do not copy, write it yourself and say so.
- NAME: our program must not pretend to be the official MPC-HC. Product name, installer name, icons and logo of a released build are decided by the owner (claude/ROADMAP.md). Until then, build and test builds are labelled "mpc-hc fork (test)". Always keep the line "Based on MPC-HC by clsid2 and the MPC-HC team" in About and README.
- No secrets, no keys, no signing certificates in the repo.

## 2. Where it runs and what we CAN test
- The product runs and builds on WINDOWS only (Visual Studio + Windows SDK). The cloud workspace where Claude works is Linux: Claude CANNOT compile or run the player. So:
  - the judge is the GitHub Actions build on a Windows machine (workflow in .github/workflows/, built from upstream's build files). A change is "built" only when that workflow is green on its branch.
  - Claude may check by reading: grep, a careful reading of the code, cppcheck/clang-tidy style checks where they run on Linux, and scripts that need no Windows. Say plainly what was NOT built or run.
  - Playing a real video and looking at the window is done by the owner on his PC ("pain"): Claude gives a short test list, he reports the result.
- The owner's PC: C:\Users\mahmu\projects\windows-apps\mpc-hc (all repos live under C:\Users\mahmu\projects; SyncAllGitRepos pulls them, but after every push Claude still gives the pull command).
- If the build workflow does not exist yet, the FIRST job is to create it from upstream's own build files (see claude/blueprint/INDEX.md "Build"). Never write a build from guesses.

## 3. GitHub - first thing in EVERY chat
- Attach the repo smartupworldwebsolutions/mpc-hc (add_repo, push access) and clone it SHALLOW (git clone --depth 1; it has a very long history). If it cannot be attached, tell me at once: never work from old copies.
- The repo wins over project docs and over your memory of earlier chats.
- Branches: main = our product line (always builds). develop-sync / upstream merges are done only by Pro Claude. Work goes on a branch, never straight on main, except notes (claude/*.md). Free helpers: only free-inbox (notes) and free-code/<slug> (code).
- Remotes on the owner's PC: origin = our repo, upstream = https://github.com/clsid2/mpc-hc (develop). Staying close to upstream is a goal: take its fixes by merging, give nothing back unless the owner wants.
- Before every push: git fetch, rebase or merge, then push. Never force-push main.
- Access details (tokens) are in claude-common (private repo smartupworldwebsolutions/claude-common, access/ folder). Read there before asking me. Never print a token in chat.

## 4. Start of every chat (in this order)
1. Say which model fits the task (Sonnet 5.5 medium for most; Opus only for hard C++ / architecture). Only say it if the current model is wrong.
2. Attach and clone the repo. Read claude/blueprint/INDEX.md, then the FULL blueprint file of the area you will touch (once they exist), then the real code (grep first). Then claude/NEXT_SESSION.md and claude/BUG_LIST.md. Read only what the task needs.
3. Unless I ask for something else: the next open item in claude/ROADMAP.md, else the first job in claude/NEXT_SESSION.md. One item per chat.
4. Before writing code tell me in 3-5 plain lines what you will change and what I will see. Then do it.

## 5. How to build (quality rules for C++ changes)
- SMALL, SURGICAL changes. Do NOT reformat, rename or move code you are not fixing: it makes every upstream merge a conflict. One concern per commit, clear message.
- Match the style of the file you edit (indentation, naming, MFC/ATL/DirectShow idioms). Follow upstream's coding-style and contributing notes if they exist in the repo.
- Never guess a function, class, resource id, registry key or setting name: grep the real code first.
- Do not touch src/thirdparty/ or bundled libraries except an announced version update. Do not touch generated files or compiled resources by hand (edit their source).
- UI texts go through the resource/translation files, never hard-coded; new strings are added to the English source and the translation tooling upstream uses.
- No new dependency, library or build tool without the owner's approval (and its licence checked, section 1).
- Memory and threads are the usual traps: every new/alloc has an owner, COM pointers are released, no UI calls from worker threads. Say in the note how you checked.
- After rewriting a file, check that every earlier fix is still in it.

## 6. Definition of done (all of these, every time)
1. The change is on a branch; the GitHub Actions Windows build of that branch is green (say the run link or number). No green build = say "NOT BUILT" in the note and do not merge.
2. A test list for the owner: what to play or click, what he should see (3-6 lines). For a bug fix: how to reproduce before and after.
3. claude/BUG_LIST.md / claude/ROADMAP.md item marked DONE (date + commit), claude/NEXT_SESSION.md updated, and the blueprint file of the area updated (what changed, where, how checked, traps; its "Last checked against code" line).
4. If upstream files were touched, list them in the note ("upstream-touching files") so later merges know where conflicts will come.
5. The owner gets: what changed in plain words, what to test, where the notes were saved (one line), the pull command for his PC, and the next item.
If something cannot be finished in this chat, push nothing half-done to main: say exactly what is left and write it in NEXT_SESSION.md.

## 7. Honesty
- If something cannot be done or is a bad idea, say so with the reason and the best alternative.
- Never claim "built", "tested" or "works" unless it was. Say where each claim comes from (code read, CI run, owner's report).
- A new bug found while working goes into BUG_LIST.md with file:line.
- DECISIONS: every decision (who suggested it, who approved, date, technical reason) is written in claude-common DECISIONS.md. Never call a decision "the owner's" when an AI suggested it.

## 8. Talking to me
Short answers, plain language, no jargon without one line of explanation. Commands: one copy-paste PowerShell block (PowerShell 5.1: chain with ; never &&; quote paths with spaces) and what I should see. Ask only decisions that are mine, one at a time. Always say plainly if my idea can be done better, cheaper or in a better order.

## 9. Save tokens and share the work
- Deliver by commit + push, never by pasting whole files. grep before reading. One item per chat, then a fresh chat.
- Claude Pro does what only it can: work in the repo, review and merge, decisions. Big research (competitors, codec/format facts, licence questions, market) goes to Gemini; bulk text, translations and rewrites to the free tools (ChatGPT, DeepSeek, Qwen); small self-contained jobs and reviews to the free Claude helpers (claude/ai/free-claude.md). Give me the finished prompt in one copy-paste block.
- Helper rules live in claude/ai/INDEX.md (who reads what). Free helpers register everything in the repo; the owner never carries messages between accounts.
