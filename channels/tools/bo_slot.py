"""Branch-independent production slot guard. No external API or paid calls.

check = read only; claim = explicit atomic remote Git reservation. Claims are
never automatically deleted/replaced. Run from a checkout with an authorized
origin. Date is the intended Europe/Copenhagen publication date, not render day.
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import uuid
from pathlib import Path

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

def taken_rows(log, date):
    result = []
    for line in log.splitlines():
        if not line.startswith("|"):
            continue
        row = [x.strip() for x in line.strip("|").split("|")]
        match = re.match(r"^(\d{1,2}) ([A-Z][a-z]{2}) (\d{4})(?:\s|$)", row[0])
        if not match or match[2] not in MONTHS:
            continue
        try:
            actual = dt.date(int(match[3]), MONTHS[match[2]], int(match[1]))
        except ValueError:
            raise Blocked("Invalid dated row in production log")
        if actual == date:
            # Even failed or skipped entries reserve the date until Jonas
            # explicitly resolves them: don't regenerate and waste credits.
            result.append(row[1] if len(row)>1 else "(unknown)")
    return result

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

def check(repo, date):
    refs = remote_heads(repo)
    key = PREFIX + date.isoformat()
    if key in refs:
        return ["remote production claim exists"]
    local = repo / LOG
    if not local.is_file():
        raise Blocked("Local production log missing")
    result = [f"working tree: {x}" for x in taken_rows(local.read_text(encoding="utf-8"), date)]
    if result:
        return result
    seen = set()
    for ref, sha in refs.items():
        if ref.startswith("refs/heads/production-claims/") or sha in seen:
            continue
        seen.add(sha)
        # Fetch shallow, with no checkout or modification of tracked files.
        git("fetch", "--quiet", "--no-tags", "--depth=1", "--filter=blob:none", "origin", sha, cwd=repo)
        log = git("show", f"{sha}:{LOG}", cwd=repo)
        if not log.startswith("# Bo Bolt: log of posts"):
            raise Blocked(f"Unknown log format on {ref}")
        result.extend(f"{ref}: {x}" for x in taken_rows(log, date))
    return result

def claim(repo, date, slug):
    conflicts = check(repo, date)
    if conflicts:
        return conflicts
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
    parser.add_argument("action", choices=["check","claim"])
    parser.add_argument("date", type=dt.date.fromisoformat)
    parser.add_argument("--story")
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    if args.action == "claim" and not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,80}", args.story or ""):
        parser.error("claim requires a safe --story slug")
    try:
        conflict = (claim(args.repo, args.date, args.story) if args.action=="claim"
                    else check(args.repo, args.date))
        if conflict:
            print("TAKEN: " + "; ".join(conflict)); return 3
        if args.action=="check":
            print(f"FREE AT CHECK TIME {args.date.isoformat()} (not reserved)")
        return 0
    except (Blocked, OSError, UnicodeError, subprocess.TimeoutExpired) as exc:
        print(f"BLOCKED: {exc}", file=sys.stderr); return 2

if __name__ == "__main__":
    sys.exit(main())
