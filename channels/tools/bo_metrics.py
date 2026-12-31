"""Offline video measurements from real Studio exports/manual CSV; no API.
Required: story_id,platform,measured_at,format,duration_s,views,avg_watch_s,shares.
Optional: followers,credits,render_minutes. Never fill unavailable figures with 0.
Latest comparable snapshot per story/platform; don't combine TikTok and YouTube.
"""
import argparse, csv, datetime as dt, json, math, statistics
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
        eligible=[x for x in items if x["views"]>=200 and x["watched_pct"] is not None]
        med=lambda k: statistics.median(v) if (v:=[x[k] for x in eligible if x[k] is not None]) else None
        results.append(dict(platform=platform,format=fmt,posts=len(items),eligible_posts=len(eligible),
                            median_watched_pct=med("watched_pct"),median_shares_per_1000=med("shares_per_1000"),
                            interpretation="too early" if len(eligible)<5 else "descriptive only; compare equal snapshot ages"))
    return {"snapshots":[x for _,x in sorted(latest.values(),key=lambda z:(z[1]["platform"],z[1]["story_id"]))],"groups":results}

def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument("csv")
    args=parser.parse_args()
    with open(args.csv,encoding="utf-8-sig",newline="") as f: print(json.dumps(report(csv.DictReader(f)),indent=2))
if __name__=="__main__": main()
