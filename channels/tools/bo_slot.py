"""Branch-independent production slot guard. No external API or paid calls.

check = read only; claim = explicit atomic remote Git reservation; next = first
free weekday (read only); held = does this story hold a claim? Claims are never
automatically deleted/replaced. Run from a checkout with an authorized origin.
Date is the intended Europe/Copenhagen publication date, not render day.
Exit 0 = ok, 3 = taken/refused, 2 = blocked (could not be checked): 2 and 3 mean stop.
"""
import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
import uuid
from contextlib import contextmanager
from pathlib import Path
from zoneinfo import ZoneInfo

LOG = "channels/bo-bolt/LOG.md"
PREFIX = "refs/heads/production-claims/bo-bolt/"
MONTHS = dict(zip("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), range(1,13)))

class Blocked(Exception):
    pass

def git(*args, cwd=None, input=None):
    r = subprocess.run(["git", *args], cwd=cwd, input=input, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=120)
    if r.returncode:
        raise Blocked(f"git {args[0]} failed: {r.stderr.strip()[:500]}")
    return r.stdout.strip()

def now():
    """Danish time. BO_NOW is only for the tests."""
    fake = os.environ.get("BO_NOW")
    return dt.datetime.fromisoformat(fake) if fake else dt.datetime.now(ZoneInfo("Europe/Copenhagen"))

def table(log):
    """(date or None, title cell) of every row in the log. Rows like "extra, ..." have no date of their own."""
    for line in log.splitlines():
        if not line.startswith("|"):
            continue
        row = [x.strip() for x in line.strip("|").split("|")]
        title = row[1] if len(row) > 1 else "(unknown)"
        match = re.match(r"^(\d{1,2}) ([A-Z][a-z]{2}) (\d{4})(?:\s|$)", row[0])
        if not match or match[2] not in MONTHS:
            yield None, title
            continue
        try:
            yield dt.date(int(match[3]), MONTHS[match[2]], int(match[1])), title
        except ValueError:
            raise Blocked("Invalid dated row in production log")

def taken_rows(log, date):
    # Even failed or skipped entries reserve the date until Jonas explicitly
    # resolves them: don't regenerate and waste credits.
    return [title for actual, title in table(log) if actual == date]

def story_rows(log, slug):
    """Rows of this story: "Title (slug)" or the bare slug."""
    return [title for _, title in table(log) if title == slug or title.endswith(f"({slug})")]

def refused(date):
    """Weekends need Jonas' yes, and a day that is over cannot be produced for."""
    n = now()
    if date.weekday() > 4:
        return f"{date.isoformat()} is a weekend (needs Jonas' yes)"
    if date < n.date() or (date == n.date() and n.hour >= 15):
        return f"{date.isoformat()} is over"

def remote_heads(repo):
    raw = git("ls-remote", "--heads", "origin", cwd=repo)
    refs = {}
    for line in raw.splitlines():
        sha, sep, ref = line.partition("\t")
        if not sep or not re.fullmatch(r"[a-f0-9]{40,64}", sha):
            raise Blocked("Unexpected remote ref response")
        refs[ref] = sha
    if "refs/heads/main" not in refs:
        raise Blocked("Remote main unavailable; no production")
    return refs

@contextmanager
def snapshot(repo):
    """All branches in a small throw-away clone. Fetching with --depth inside the real
    checkout would cut the history of a full clone, so that one is never touched."""
    url = git("remote", "get-url", "origin", cwd=repo)
    if Path(url).exists():
        url = Path(url).resolve().as_uri()
    with tempfile.TemporaryDirectory() as tmp:
        git("clone", "--quiet", "--bare", "--depth=1", "--no-single-branch", "--no-tags", "--filter=blob:none", url, tmp + "/r")
        yield Path(tmp) / "r"

def survey(repo):
    """(logs, claims): {where: text of LOG.md} and {ISO date: story} for this checkout and every remote branch."""
    local = Path(repo) / LOG
    if not local.is_file():
        raise Blocked("Local production log missing")
    logs, claims, seen = {"working tree": local.read_text(encoding="utf-8")}, {}, set()
    with snapshot(repo) as snap:
        heads = dict(x.split(" ")[::-1] for x in git("for-each-ref", "--format=%(objectname) %(refname)", "refs/heads", cwd=snap).splitlines())
        if "refs/heads/main" not in heads:
            raise Blocked("Remote main unavailable; no production")
        for ref, sha in heads.items():
            if ref.startswith(PREFIX):
                record = json.loads(git("show", f"{sha}:claim.json", cwd=snap))
                claims[ref[len(PREFIX):]] = record["story"]
                continue
            if sha in seen:
                continue
            seen.add(sha)
            if not git("ls-tree", sha, "--", LOG, cwd=snap):
                if ref == "refs/heads/main":
                    raise Blocked("main has no production log")
                continue        # a branch from before Bo, or about something else
            log = git("show", f"{sha}:{LOG}", cwd=snap)
            if not log.startswith("# Bo Bolt: log of posts"):
                raise Blocked(f"Unknown log format on {ref}")
            logs[ref] = log
    return logs, claims

def conflicts(logs, claims, date):
    if date.isoformat() in claims:
        return [f"remote production claim exists ({claims[date.isoformat()]})"]
    return [f"{where}: {title}" for where, log in logs.items() for title in taken_rows(log, date)]

def check(repo, date):
    return conflicts(*survey(repo), date)

def next_free(repo):
    logs, claims = survey(repo)
    date = now().date()
    while refused(date) or conflicts(logs, claims, date):
        date += dt.timedelta(1)
    return date

def held(repo, slug):
    """The ISO date this story has claimed, or None."""
    return next((d for d, story in survey(repo)[1].items() if story == slug), None)

def claim(repo, date, slug):
    if refused(date):
        return [refused(date)]
    logs, claims = survey(repo)
    found = conflicts(logs, claims, date)
    found += [f"{slug} already has a claim for {d}" for d, story in claims.items() if story == slug and d != date.isoformat()]
    found += [f"{slug} is already made, {where}: {title}" for where, log in logs.items() for title in story_rows(log, slug)][:1]
    if (Path(repo) / "lab/odd_little_town" / slug).is_dir():
        found.append(f"{slug} is already made: lab/odd_little_town/{slug}")
    if found:
        return found
    # A unique parentless commit makes concurrent pushes non-fast-forward.
    # No force, no changes to main, and never retry a rejected claim.
    record = json.dumps({"brand":"bo-bolt","date":date.isoformat(),"story":slug,
                         "nonce":uuid.uuid4().hex}, sort_keys=True) + "\n"
    blob = git("hash-object", "-w", "--stdin", cwd=repo, input=record)
    tree = git("mktree", cwd=repo, input=f"100644 blob {blob}\tclaim.json\n")
    sha = git("-c", "user.name=Bo Bolt production guard",
              "-c", "user.email=production-guard@users.noreply.github.com",
              "commit-tree", tree, "-m", f"Reserve Bo Bolt {date.isoformat()}",
              cwd=repo)
    ref = PREFIX + date.isoformat()
    git("push", "origin", f"{sha}:{ref}", cwd=repo)
    if remote_heads(repo).get(ref) != sha:
        raise Blocked("Cannot confirm remote reservation; stop")
    print(f"CLAIMED {date.isoformat()} {slug} {sha}")
    return []

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["check","claim","next","held"])
    parser.add_argument("date", type=dt.date.fromisoformat, nargs="?")
    parser.add_argument("--story")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    if args.action in ("check", "claim") and not args.date:
        parser.error(f"{args.action} needs a date")
    if args.action in ("claim", "held") and not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,80}", args.story or ""):
        parser.error(f"{args.action} requires a safe --story slug")
    try:
        if args.action == "next":
            print(next_free(args.repo).isoformat()); return 0
        if args.action == "held":
            day = held(args.repo, args.story)
            print(day or "TAKEN: no claim for this story"); return 0 if day else 3
        conflict = (claim(args.repo, args.date, args.story) if args.action=="claim"
                    else check(args.repo, args.date))
        if conflict:
            print("TAKEN: " + "; ".join(conflict)); return 3
        if args.action=="check":
            print(f"FREE AT CHECK TIME {args.date.isoformat()} (not reserved)")
        return 0
    except (Blocked, OSError, UnicodeError, ValueError, KeyError, subprocess.TimeoutExpired) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr); return 2

if __name__ == "__main__":
    sys.exit(main())
