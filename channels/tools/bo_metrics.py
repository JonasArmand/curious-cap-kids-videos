"""Offline video measurements from real Studio exports/manual CSV; no API.
Required: story_id,platform,measured_at,format,duration_s,views,avg_watch_s,shares.
Optional: followers,credits,render_minutes. Never fill unavailable figures with 0.
Latest comparable snapshot per story/platform; don't combine TikTok and YouTube.

  bo_metrics.py [stats.csv]           the report (default: channels/bo-bolt/stats.csv)
  bo_metrics.py add <posts.json>      adds what Buffer list_posts (includeMetrics) answered; same reading twice = once
  bo_metrics.py learn                 the tests in tests.json: too early, keep or drop, with the numbers
"""
import argparse, csv, datetime as dt, json, math, os, statistics, sys
from collections import defaultdict

def number(row, field, integer=False, optional=False):
    v = row.get(field, "").strip()
    if not v:
        if optional: return None
        raise ValueError(f"{field} missing")
    x = float(v)
    if not math.isfinite(x) or x < 0 or (integer and not x.is_integer()):
        raise ValueError(f"invalid {field}")
    return int(x) if integer else x

def report(rows):
    latest = {}
    for row in rows:
        story, platform, fmt = (row[k].strip() for k in ("story_id","platform","format"))
        if not story or platform not in ("TikTok","YouTube Shorts") or not fmt:
            raise ValueError("invalid story/platform/format")
        t = dt.datetime.fromisoformat(row["measured_at"].replace("Z","+00:00"))
        if t.tzinfo is None: raise ValueError("measured_at must include timezone")
        duration = number(row,"duration_s")
        if duration == 0: raise ValueError("duration must be positive")
        views = number(row,"views",True)
        watch = number(row,"avg_watch_s",optional=True)
        shares = number(row,"shares",True,True)
        item=dict(story_id=story,platform=platform,format=fmt,measured_at=t.isoformat(),
                  duration_s=duration,views=views,avg_watch_s=watch,shares=shares,
                  watched_pct=round(100*watch/duration,2) if watch is not None else None,
                  shares_per_1000=round(1000*shares/views,2) if views and shares is not None else None,
                  followers=number(row,"followers",True,True),credits=number(row,"credits",optional=True),
                  render_minutes=number(row,"render_minutes",optional=True))
        key=(story,platform)
        if key in latest and t == latest[key][0] and item != latest[key][1]:
            raise ValueError("conflicting snapshot at same timestamp")
        if key not in latest or t>latest[key][0]: latest[key]=(t,item)
    groups=defaultdict(list)
    for _,x in latest.values(): groups[(x["platform"],x["format"])].append(x)
    results=[]
    for (platform,fmt),items in sorted(groups.items()):
        eligible=[x for x in items if x["views"]>=MIN_VIEWS and x["watched_pct"] is not None]
        med=lambda k: statistics.median(v) if (v:=[x[k] for x in eligible if x[k] is not None]) else None
        results.append(dict(platform=platform,format=fmt,posts=len(items),eligible_posts=len(eligible),
                            median_watched_pct=med("watched_pct"),median_shares_per_1000=med("shares_per_1000"),
                            interpretation="too early" if len(eligible)<MIN_POSTS else "descriptive only; compare equal snapshot ages"))
    return {"snapshots":[x for _,x in sorted(latest.values(),key=lambda z:(z[1]["platform"],z[1]["story_id"]))],"groups":results}

HOME = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bo-bolt")
FIELDS = "story_id,platform,measured_at,format,duration_s,views,avg_watch_s,shares,followers,credits,render_minutes,post_id,posted_at,likes,comments".split(",")
MIN_POSTS, MIN_VIEWS = 5, 200

def read(path):
    if not os.path.exists(path): return []
    with open(path, encoding="utf-8-sig", newline="") as f: return list(csv.DictReader(f))

def write(path, rows):
    with open(path + ".part", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n"); w.writeheader(); w.writerows({k: r.get(k) or "" for k in FIELDS} for r in rows)
    os.replace(path + ".part", path)

def from_buffer(answer, known):
    """Rows from Buffer's answer. known: {post_id: {story, format, seconds}} (posts.json), because Buffer does not know our story names.
    Returns (rows, posts we do not know). A figure Buffer does not give stays empty; it never becomes 0."""
    text = answer.strip(); answer = json.JSONDecoder().raw_decode(text[text.index("{"):])[0]
    rows, unknown = [], []
    for post in (e["node"] for e in answer["edges"]):
        if post["status"] != "sent": continue
        info = known.get(post["id"])
        if info is None: unknown.append(post); continue
        if not info.get("story") or not post.get("metrics") or not post.get("metricsUpdatedAt"): continue      # "story": null = not a Bo video
        m = {x["type"]: x["value"] for x in post["metrics"]}
        if "views" not in m: continue
        rows.append({"story_id": info["story"], "platform": {"tiktok": "TikTok", "youtube": "YouTube Shorts"}[post["channelService"]], "measured_at": post["metricsUpdatedAt"],
                     "format": info["format"], "duration_s": str(info["seconds"]), "post_id": post["id"], "posted_at": post["sentAt"],
                     **{k: "" if m.get(n) is None else str(m[n]) for k, n in dict(views="views", avg_watch_s="averageTimeWatched", shares="shares", likes="reactions", comments="comments").items()}})
    return rows, unknown

def merge(old, new):
    key = lambda r: (r["story_id"], r["platform"], dt.datetime.fromisoformat(r["measured_at"].replace("Z", "+00:00")))
    have = {key(r) for r in old}; fresh = [r for r in new if key(r) not in have]
    return sorted(old + fresh, key=lambda r: (key(r)[2], r["story_id"])), len(fresh)

def judge(test, rows):
    """One change, one number: the plain average of the new stories against the fixed baseline. Never a verdict on few posts."""
    snaps = {x["story_id"]: x for x in report(rows)["snapshots"] if x["platform"] == test["platform"]}
    good = [snaps[s] for s in test["stories"] if s in snaps and snaps[s]["views"] >= MIN_VIEWS and snaps[s][test["measure"]] is not None]
    if len(good) < MIN_POSTS: return "too early", None, len(good)
    mean = statistics.mean(x[test["measure"]] for x in good); better = mean / test["baseline"] - 1
    return ("keep" if better >= .2 else "drop" if better <= 0 else "unclear: keep testing"), round(mean, 2), len(good)

def main(a=None):
    a = sys.argv[1:] if a is None else a; stats = os.path.join(HOME, "stats.csv")
    if a[:1] == ["add"]:
        known = json.load(open(os.path.join(HOME, "posts.json"), encoding="utf-8"))
        rows, unknown = from_buffer(open(a[1], encoding="utf-8").read(), known); rows, n = merge(read(stats), rows); report(rows); write(stats, rows)
        print(f"{n} new reading(s), {len(rows)} in all")
        for p in unknown: print(f"UNKNOWN {p['id']} {p['channelService']} {p['sentAt'][:10]} {p['assets'][0]['video']['durationMs'] / 1000:.0f} s: {p['text'][:60]!r} -> add it to posts.json (\"story\": null if it is not Bo)")
    elif a[:1] == ["learn"]:
        for t in json.load(open(os.path.join(HOME, "tests.json"), encoding="utf-8")):
            v, mean, n = judge(t, read(stats)); print(f"{t['name']}: {v} ({n} of {MIN_POSTS} posts with {MIN_VIEWS}+ views; {t['measure']} {mean if mean is not None else '-'} against {t['baseline']})")
    else:
        p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("csv", nargs="?", default=stats)
        print(json.dumps(report(read(p.parse_args(a).csv)), indent=2))
if __name__ == "__main__": main()
