"""bo_gate.py <story> [folder] : asked by bo_render.sh before a full render. Exit 0 = render, 1 = stop and see why.
1 the story holds a claimed day (bo_slot.py)   2 trends were checked for it (LEARNINGS.md)   3 the pictures were looked at after the last change (bo_look.py)
BO_TEST=1 = a try-out without a day, not for upload. BO_REWORK=1 = a finished video that Jonas asked to have changed."""
import sys, os, re, json; from pathlib import Path
import bo_slot, bo_look
def voice(folder):
    """anatoly = the final voice. Everything else is a draft."""
    t = json.load(open(f'{folder}/t.json')); return t.get('voice') or ('anatoly' if os.path.exists(f'{folder}/raw.mp3') else 'draft')
def trends(repo, story):
    s = (Path(repo) / 'channels/bo-bolt/LEARNINGS.md').read_text(encoding='utf-8')
    return any(re.search(rf'(?<![a-z0-9_-]){re.escape(story)}(?![a-z0-9_-])', l) for l in s.splitlines() if l.startswith('## Trends seen'))
def problems(repo, story, folder, rework=False):
    out = []
    if not rework and not bo_slot.held(repo, story): out.append(f'{story} has no claimed day: bash channels/tools/bo_new.sh {story} --date $(python3 channels/tools/bo_slot.py next)')
    if not trends(repo, story): out.append(f'no trend check: add "## Trends seen <date>, used for {story}" to LEARNINGS.md')
    no = bo_look.approved(folder); return out + ([no] if no else [])
def main(a):
    if not a: print(__doc__); return 1
    folder = a[1] if len(a) > 1 else '.'
    if os.environ.get('BO_TEST'): print('ok    try-out: no day, not for upload'); return 0
    try: bad = problems(Path(__file__).resolve().parents[2], a[0], folder, bool(os.environ.get('BO_REWORK')))
    except (bo_slot.Blocked, OSError, ValueError, KeyError) as e: bad = [f'could not be checked: {e}']
    for b in bad: print('STOP  ' + b)
    if not bad: print('ok    day, trends and look')
    return int(bool(bad))
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
