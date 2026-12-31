# al.json (align.py on r16.wav, needs faster-whisper) -> real word times in t.json
import json
d=json.load(open('al.json'));t=json.load(open('t.json'));S,E,W=t['S'],t['E'],t['W'];p=-1
for i,(w,(r,s)) in enumerate(zip(W,d['R'])):
    first=i==0 or d['R'][i-1][1]!=s; a=S[s] if first else min(max(d['T'][i][0],p+.06,S[s]),E[s]-.06); w[0]=a; p=a
for i in range(len(W)): W[i][1]=min(max(d['T'][i][1],W[i][0]+.12),W[i+1][0] if i+1<len(W) else 1e9)
json.dump(t,open('t.json','w'))
