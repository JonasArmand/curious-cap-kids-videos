"""bo_look.py: the picture check, before the render. Run it in the working folder.
  (nothing)              three moments of every shot: faces covered, cut off or behind the word, too dark, burnt out, empty, same picture twice
  approve "<answer>"     after you have LOOKED at the contact sheet and answered the ten questions in QUALITY.md. Any change after that needs a new look.
A CHECK is "look here", not a law: a face may be hidden on purpose. The machine cannot see if a picture is good."""
import sys, os, json, glob, hashlib, subprocess as sp, datetime as dt
def key(folder):
    h = hashlib.sha256(); s = open(f'{folder}/story.js').read(); names = s.split('\n')[0].replace('// sets:', '').split() if s.startswith('// sets:') else []
    for f in ['story.js', 't.json', 'engine.js', 'stage.js', 'post.js', 'sets.js'] + [f'sets_{n}.js' for n in names]:
        p = f'{folder}/{f}'; h.update(f.encode() + (open(p, 'rb').read() if os.path.exists(p) else b'-'))
    return h.hexdigest()[:16]
def approved(folder):
    """None = fine, otherwise the reason."""
    try: d = json.load(open(f'{folder}/look.json'))
    except (OSError, ValueError): return 'nobody has looked at it: bo_stills.sh, then python3 "$CCK_REPO"/channels/tools/bo_look.py'
    if d['key'] != key(folder): return 'the story changed after the last look: run bo_look.py again and look'
    return None if d.get('answer') else 'the check has run but nobody has approved: bo_look.py approve "<worst place, and why it is good enough>"'
def pictures(files):
    """[(name, problem)] from the pixels alone. files: one middle picture per shot, in order."""
    import cv2, numpy as np
    out = []; last = None
    for f in files:
        g = cv2.imread(f); n = os.path.basename(f)
        if g is None: out.append((n, 'cannot be read')); continue
        s = cv2.resize(g, (108, 192), interpolation=cv2.INTER_AREA); y = cv2.cvtColor(s, cv2.COLOR_BGR2GRAY)
        if y.mean() < 28: out.append((n, f'very dark (mean {y.mean():.0f} of 255)'))
        b = (s.min(2) > 250).mean()
        if b > .12: out.append((n, f'burnt out: {b*100:.0f} % pure white'))
        if y.std() < 12: out.append((n, 'almost empty: hardly any contrast'))
        if last is not None and np.abs(s.astype(int) - last.astype(int)).mean() < 2.5: out.append((n, 'same picture as the shot before'))
        last = s
    return out
def main(a):
    if a[:1] == ['approve']:
        if len(' '.join(a[1:]).split()) < 5: print('STOP  say which place is the worst and why it is good enough (at least 5 words)'); return 1
        no = approved('.')
        if no and 'approved' not in no: print('STOP  ' + no); return 1
        d = json.load(open('look.json')); d['answer'] = ' '.join(a[1:]); d['at'] = dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'); json.dump(d, open('look.json', 'w'), indent=1); print('ok    approved'); return 0
    for f in glob.glob('lk_*'): os.remove(f)
    if sp.run(['sh', 'build.sh']).returncode: print('STOP  build.sh failed'); return 1
    n = max(1, min(4, os.cpu_count() or 1)); P = [sp.Popen(['node', 'shoot.mjs', 'look', 'lk', str(i), str(n)], stdout=sp.PIPE, stderr=sp.STDOUT, text=True) for i in range(n)]
    said = [p.communicate()[0].strip() for p in P]      # one part of the shots per core
    if any(p.returncode for p in P) or len(glob.glob('lk_*.json')) != n: print('STOP  ' + '\n'.join(said)[-800:]); return 1
    parts = [json.load(open(f'lk_{i}.json')) for i in range(n)]; F = dict(shots=parts[0]['shots'], faces=sorted((q for p in parts for q in p['faces']), key=lambda q: q['t']))
    bad = [(f"shot {q['shot']} at {q['t']:.1f} s", q['what']) for q in F['faces']]
    bad += [(f"shot {int(n[3:6])}", w) for n, w in pictures(sorted(glob.glob('lk_*.jpg')))]
    bad += [('page', x[:300]) for x in dict.fromkeys(said) if x]
    json.dump(dict(key=key('.'), shots=F['shots'], checks=[' '.join((a_, b_)) for a_, b_ in bad]), open('look.json', 'w'), indent=1)
    for p, w in bad: print(f'CHECK {p}: {w}')
    print(f"{F['shots']} shots, {len(bad)} to look at. Now look at the contact sheet yourself, then: bo_look.py approve \"...\""); return 0
if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
