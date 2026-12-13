#!/usr/bin/env python3
"""Claim board for helper chats. Run from anywhere inside the cloned repo:
  python3 claude/free_inbox/claim.py me                      -> show this chat's identity
  python3 claude/free_inbox/claim.py list                    -> who is working on what
  python3 claude/free_inbox/claim.py take SLUG "topic"       -> claim a job (refuses if taken)
  python3 claude/free_inbox/claim.py beat SLUG               -> "still working" signal (do it about every 30 minutes)
  python3 claude/free_inbox/claim.py pause SLUG "resume point" -> save where you stopped
  python3 claude/free_inbox/claim.py done SLUG NOTE_FILE     -> finish (moves the job to DONE in STATUS.md)
SLUG examples: area05, area06, research-keyword-tools. Pushes only to branch free-inbox.
Only the Pro account edits this file."""
import os, random, string, subprocess, sys, warnings
from datetime import datetime, timedelta

warnings.simplefilter("ignore")
BRANCH = "free-inbox"
STALE_HOURS = 3


def sh(args, cwd, ok=False):
    p = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    if p.returncode and not ok:
        raise RuntimeError("%s failed: %s" % (" ".join(args[:3]), p.stdout.strip()[-300:]))
    return p.returncode, p.stdout


def root():
    d = os.path.dirname(os.path.abspath(__file__))
    return sh(["git", "rev-parse", "--show-toplevel"], d)[1].strip()


def now():
    return datetime.utcnow().replace(microsecond=0)


def fmt(t):
    return t.strftime("%Y-%m-%d %H:%M:%S")


def me():
    f = os.path.join(os.environ.get("TMPDIR", "/tmp"), "free_helper_id.txt")
    if os.path.isfile(f):
        return open(f).read().strip()
    i = "F-" + "".join(random.choice(string.ascii_uppercase + string.digits) for _ in range(4))
    try:
        open(f, "w").write(i)
    except OSError:
        pass
    return i


def read_claim(path):
    d = {}
    if os.path.isfile(path):
        for line in open(path).read().splitlines():
            if ": " in line:
                k, v = line.split(": ", 1)
                d[k.strip()] = v.strip()
    return d


def write_claim(path, d):
    keys = ["id", "slug", "topic", "status", "started", "heartbeat", "note", "resume", "history"]
    with open(path, "w") as fh:
        for k in keys:
            if d.get(k):
                fh.write("%s: %s\n" % (k, d[k]))


def sync(r):
    sh(["git", "fetch", "-q", "origin", BRANCH], r)
    sh(["git", "checkout", "-q", "-B", BRANCH, "FETCH_HEAD"], r)


LAST_ERR = [""]


def push(r, msg, tries=3):
    LAST_ERR[0] = ""
    if not sh(["git", "config", "user.email"], r, ok=True)[1].strip():
        sh(["git", "config", "user.email", "free-helper@users.noreply.github.com"], r)
        sh(["git", "config", "user.name", "free helper"], r)
    sh(["git", "add", "claude/free_inbox"], r)
    rc, out = sh(["git", "commit", "-q", "-m", msg], r, ok=True)
    if rc and "nothing to commit" not in out:
        LAST_ERR[0] = "commit failed: " + out.strip()[-200:]
        return False
    for _ in range(tries):
        rc, out = sh(["git", "push", "-q", "origin", "HEAD:" + BRANCH], r, ok=True)
        if rc == 0:
            return True
        LAST_ERR[0] = "push failed: " + out.strip()[-200:]
        sh(["git", "fetch", "-q", "--depth=50", "origin", BRANCH], r, ok=True)
        rc2, out2 = sh(["git", "rebase", "FETCH_HEAD"], r, ok=True)
        if rc2:
            sh(["git", "rebase", "--abort"], r, ok=True)
            LAST_ERR[0] = "rebase failed: " + out2.strip()[-200:]
            return False
    return False


def state(c):
    """WORKING / PAUSED / DONE / STALE / NONE"""
    if not c:
        return "NONE"
    s = (c.get("status") or "").upper()
    if s in ("DONE", "PAUSED"):
        return s
    try:
        hb = datetime.strptime(c.get("heartbeat") or c.get("started"), "%Y-%m-%d %H:%M:%S")
    except (TypeError, ValueError):
        return "STALE"
    return "STALE" if now() - hb > timedelta(hours=STALE_HOURS) else "WORKING"


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return 1
    r = root()
    cdir = os.path.join(r, "claude", "free_inbox", "claims")
    cmd = a[0]
    if cmd == "me":
        print(me())
        return 0
    try:
        sync(r)
    except RuntimeError as ex:
        print("Could not update from GitHub: %s" % ex)
        return 3
    os.makedirs(cdir, exist_ok=True)
    if cmd == "list":
        found = False
        for f in sorted(os.listdir(cdir)):
            if f.endswith(".claim"):
                c = read_claim(os.path.join(cdir, f))
                found = True
                print("%-28s %-8s %s | %s | last signal %s%s" % (c.get("slug", f[:-6]), state(c), c.get("id", "?"), c.get("topic", ""),
                      c.get("heartbeat", "?"), (" | resume: " + c["resume"]) if c.get("resume") else ""))
        if not found:
            print("No claims yet.")
        return 0
    if len(a) < 2:
        print(__doc__)
        return 1
    slug = "".join(ch for ch in a[1].lower() if ch.isalnum() or ch in "-_")[:60]
    path = os.path.join(cdir, slug + ".claim")
    c = read_claim(path)
    ident = me()
    if cmd == "take":
        topic = a[2] if len(a) > 2 else slug
        st = state(c)
        if st == "DONE":
            print("REFUSED: %s is already DONE (note: %s). Read that note, or pick another job." % (slug, c.get("note", "?")))
            return 2
        if st == "WORKING" and c.get("id") != ident:
            print("REFUSED: %s is being worked on by %s since %s (last signal %s). Pick another job." % (slug, c.get("id"), c.get("started"), c.get("heartbeat")))
            return 2
        hist = c.get("history", "")
        if st in ("PAUSED", "STALE") and c.get("id") != ident:
            hist = (hist + " | " if hist else "") + "%s took over from %s at %s" % (ident, c.get("id"), fmt(now()))
            print("Taking over a %s job from %s. Resume point: %s" % (st.lower(), c.get("id"), c.get("resume", "(none - read the draft note)")))
        n = {"id": ident, "slug": slug, "topic": topic, "status": "WORKING", "started": c.get("started") if c.get("id") == ident else fmt(now()),
             "heartbeat": fmt(now()), "resume": "", "history": hist}
        if c.get("note"):
            n["note"] = c["note"]
        write_claim(path, n)
        if not push(r, "claim %s by %s" % (slug, ident)):
            err = LAST_ERR[0]
            sync(r)
            c2 = read_claim(path)
            if c2.get("id") and c2.get("id") != ident:
                print("REFUSED: another chat claimed %s a moment ago (%s). Pick another job." % (slug, c2.get("id")))
                return 2
            print("NOT CLAIMED - the push failed, NOT because another chat has the job (%s). Run the same command again once; if it fails again, tell the owner this message." % (err or "unknown error"))
            return 3
        print("CLAIMED %s as %s. Remember: run 'beat' about every 30 minutes, 'pause' before you stop, 'done' when finished." % (slug, ident))
        return 0
    if not c:
        print("No claim called %s. Run 'list'." % slug)
        return 2
    if cmd in ("beat", "pause", "done") and c.get("id") != ident:
        print("This claim belongs to %s, not to you (%s). Run 'take' first." % (c.get("id"), ident))
        return 2
    c["heartbeat"] = fmt(now())
    if cmd == "beat":
        c["status"] = "WORKING"
    elif cmd == "pause":
        c["status"] = "PAUSED"
        c["resume"] = a[2] if len(a) > 2 else "(none given)"
    elif cmd == "done":
        c["status"] = "DONE"
        c["note"] = a[2] if len(a) > 2 else ""
        c["resume"] = ""
        sp = os.path.join(r, "claude", "free_inbox", "STATUS.md")
        if os.path.isfile(sp):
            lines = open(sp).read().split("\n")
            out, done = [], False
            for i, ln in enumerate(lines):
                out.append(ln)
                if not done and ln.startswith("|---|---|---|---|---|"):
                    out.append("| %s | %s | %s | %s | NOT YET checked by Pro |" % (fmt(now())[:10], ident, c.get("topic", slug), c.get("note", "")))
                    done = True
            open(sp, "w").write("\n".join(out))
    else:
        print(__doc__)
        return 1
    write_claim(path, c)
    ok = push(r, "%s %s by %s" % (cmd, slug, ident))
    print(("OK: %s %s" % (cmd, slug)) if ok else "Push failed - run the same command again.")
    return 0 if ok else 3


if __name__ == "__main__":
    sys.exit(main())
