"""The list L of voice.py, read without running the file. lines.py save = L.json and script.txt; lines.py cost = what Anatoly would cost, about."""
import ast,json,sys
def lines(p='voice.py'):
    for n in ast.parse(open(p,encoding='utf-8').read()).body:
        if isinstance(n,ast.Assign) and any(getattr(t,'id','')=='L' for t in n.targets): return ast.literal_eval(n.value)
    sys.exit('voice.py has no list L')
L=lines()
if __name__=='__main__':
    s=' '.join(L)
    if sys.argv[1:]==['save']: json.dump(L,open('L.json','w')); open('script.txt','w').write(s)
    else: print(f'{len(s)} characters: about {len(s)} credits of the 40,000 a month (1 a character since 1 Jan 2027, worry_bags: 2,217; it was half before). Ask ElevenLabs first with estimate_only true. Over 1,500 = STOP, no credits: a shorter script, or Jonas says yes'+('   <- OVER 1,500' if len(s)>1500 else ''))
