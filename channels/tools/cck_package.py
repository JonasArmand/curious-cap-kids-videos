"""cck_package.py <meta.json> : writes scripts/<name>.md for each video (loop table, facts, dialogue, title, description with real chapter times) and prints the descriptions.
meta = {name: {file, title, intro, learn, note, tags, chapters: [[line, text], ...]}}. Needs toon/work/<video>.json (made by ep.load)."""
import sys, json, ast, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); M = json.load(open(sys.argv[1])); out = {}
for name, m in M.items():
    src = open(f"{R}/toon/{m['file']}").read(); doc = ast.get_docstring(ast.parse(src)); L = eval(re.search(r'^L=(\[.*?\])\nS,E', src, re.S | re.M)[1], {'c_': 'cap', 'p_': 'pip'}); st = json.load(open(f"{R}/toon/work/{m['video']}.json"))['starts']
    ch = [(0 if k == 0 else int(st[k] - .3), s) for k, s in m.get('chapters', [])]; assert all(b[0] - a[0] >= 10 for a, b in zip(ch, ch[1:])), ch
    d = m['intro'] + ('\n\n' + '\n'.join(f'{t//60}:{t%60:02d} {s}' for t, s in ch) if ch else '') + ''.join('\n\n' + m[k] for k in ('learn', 'note') if m.get(k)) + ('\n\nMade with AI.' if 'Made with AI' not in m['intro'] else '') + ('\n\n' + m['hash'] if m.get('hash') else ''); out[name] = d
    open(f'{R}/scripts/{name}.md', 'w').write(f"# {m['title']}\n\nVideo: `videos/{m['video']}.mp4`, made with `toon/{m['file']}`.\n\n## Loops and facts\n\n{doc}\n\n## Script\n\n" + '\n'.join(f'{k}. {a.upper()}: {b}' for k, (a, b) in enumerate(L)) + f"\n\n## Description\n\n{d}\n\nTags: {', '.join(m['tags'])}\n")
json.dump(out, open('/tmp/desc.json', 'w'), ensure_ascii=False); print('\n=====\n'.join(out.values()))
