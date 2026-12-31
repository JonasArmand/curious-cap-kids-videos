"""bo_script_check.py <voice.py> [story.js t.json] : is the script shaped like the ones that hold viewers? CHECK = look again, not a law.
Numbers from the skill blocky-3d-story-video (10 story videos with 3.5-26 M views; theirs run 2 min, so only rhythm and shape are used)."""
import ast, re, sys, os, glob, statistics as st, json, math
def lines(p):
    # Read a literal list, never execute a screenplay or its Python.
    try:
        tree = ast.parse(open(p, encoding="utf-8").read())
        for node in tree.body:
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "L" for t in node.targets):
                result = ast.literal_eval(node.value)
                return result if isinstance(result, list) and all(isinstance(x, str) for x in result) else []
    except (OSError, ValueError, SyntaxError):
        return []
    return []
P = sys.argv[1]; L = lines(P);
if not L or not any(x.strip() for x in L): sys.exit('CHECK no literal non-empty L screenplay')
T = ' '.join(L); W = lambda s: re.findall(r"[A-Za-z0-9'-]+", s.lower()); S = [s for s in re.split(r'(?<=[.!?])\s+', T) if W(s)]; n = [len(W(s)) for s in S]; tot = sum(n); bad = 0
if not n: sys.exit('CHECK no spoken words')
def row(ok, name, val, tip=''):
    global bad; bad += not ok; print(('ok    ' if ok else 'CHECK ') + f'{name}: {val}' + (f'   <- {tip}' if tip and not ok else ''))
sec = json.load(open(sys.argv[3]))['T'] if len(sys.argv) > 3 else tot / 3.0
if not math.isfinite(sec) or sec <= 0: sys.exit('CHECK invalid duration')
row(55 <= sec <= 165, 'length', f'{tot} words, {sec:.0f} s', '55–165 s; compare short and world-recipe tests'); row(2.4 <= tot / sec <= 3.75, 'pace', f'{tot/sec:.1f} words a second', 'about 3')
row(n[0] <= 12, 'first line', f'{n[0]} words: {S[0]}', 'max 12 words, the strange thing itself'); row('my' in W(' '.join(S[:2])) or 'i' in W(S[0]), 'Bo tells it himself from the start', S[0][:50], '"my town", "my school", "I"')
row(4 <= st.median(n) <= 8, 'typical sentence', f'{st.median(n):g} words', '5-7'); row(max(n) <= 20, 'longest sentence', f'{max(n)} words', 'split it')
k = 100 * sum(x <= 4 for x in n) / len(n); row(18 <= k <= 55, 'very short sentences', f'{k:.0f} %', 'a quarter to a half: they are the punches'); j = 100 * sum(W(s)[0] in ('and', 'but', 'then', 'so', 'now') for s in S) / len(S); row(j >= 15, 'sentences that push on (And/But/Then/So)', f'{j:.0f} %', 'link the beats')
row(n[-1] <= 9, 'last line', S[-1], 'short callback joke')
stop = set("the and but then that this with have has had was were they them there their what when your you for not are his her him she all out just very into from every now one two never ever still even been about would could don't it's that's i'm so well it in my is to of he we me be do at on up if or as by an nobody everybody".split())
stem = lambda w: re.sub(r"('s|s|ed|ing)$", '', w); a = {stem(w) for s in S[:max(3, len(S) // 3)] for w in W(s) if len(w) > 2 and w not in stop}; b = {stem(w) for s in S[-max(4, len(S) // 4):] for w in W(s)}
row(bool(a & b), 'something from the start comes back at the end', ', '.join(sorted(a & b)) or 'nothing by name', 'plant early, pay off late; a picture that comes back also counts')
here = os.path.dirname(os.path.abspath(__file__)) + '/../../lab/odd_little_town/'; me = os.path.abspath(P); G = lambda x, k=5: {' '.join(W(x)[i:i + k]) for i in range(len(W(x)) - k + 1)}; seen = []
for q in glob.glob(here + '*/voice.py'):
    l = lines(q)
    if not l or l == L or os.path.abspath(q) == me: continue
    seen += [f'{os.path.basename(os.path.dirname(q))}: "{g}"' for g in G(T) & G(' '.join(l))]
    if W(l[0])[:5] == W(L[0])[:5]: seen.append(f'{os.path.basename(os.path.dirname(q))}: same opening')
row(not seen, 'new wording', 'ok' if not seen else '; '.join(seen[:4]), 'reads like an old story'); x = re.findall(r'\b(roblox|minecraft|fortnite|disney|pixar|lego|mario|pokemon|brainrot|robux)\b', T.lower()); row(not x, 'no brands', x or 'ok')
if len(sys.argv) > 3:
    c = re.search(r'CT=\[(.*?),1e9\]', open(sys.argv[2]).read(), re.S)[1]; d = 0; m = 1
    for ch in c: d += ch in '([{'; d -= ch in ')]}'; m += ch == ',' and d == 0
    row(m / sec * 60 >= 35, 'cuts', f'{m} shots, {m/sec*60:.0f} a minute', 'at least 35 a minute')
print('RESULT:', 'good shape' if not bad else f'{bad} to look at'); 
