# After bo_voice.sh final. Swaps Anatoly's loose "Huss." lines for the viral three in a row (viral.wav, 0.64 s, kept out of the public repo) and cuts "Then it snowed." t.json follows.
import json,numpy as np,soundfile as sf
x,SR=sf.read('v_anatoly.wav'); d=json.load(open('t_anatoly.json')); h,r=sf.read('viral.wav'); assert r==SR
f=int(.004*SR); h[:f]*=np.linspace(0,1,f); h[-f:]*=np.linspace(1,0,f)
on=[.03,.245,.445]; off=[.235,.435,.63]; HL=len(h)/SR; GAP=.34
rms=lambda y:np.sqrt((y[np.abs(y)>.02]**2).mean())
S,E,W=d['S'],d['E'],d['W']; [w.__setitem__(0,54.91) for w in W if w[2]=='AND' and 54.2<w[0]<54.4]; h=h*min(rms(x)*1.25/rms(h),.95/np.abs(h).max())
PLAN={2:[1,1,1],19:[1,.8],25:[.6],28:[.85,1,1.12]}     # line -> how loud each three is
out=[];NW=[];pos=0;cur=0
def keep(a,b):      # old seconds a-b, old words with them
    global pos
    y=x[int(a*SR):int(b*SR)].copy(); n=int(.006*SR)
    if y.size>2*n: y[:n]*=np.linspace(0,1,n); y[-n:]*=np.linspace(1,0,n)
    for s,e,w in W:
        if a-.02<=s<b-.02: NW.append([s-a+pos,min(e,b)-a+pos,w,li(s)])
    out.append(y); pos+=len(y)/SR
def sil(t):
    global pos; n=int(t*SR); out.append(np.zeros(n)); pos+=n/SR
def li(s): return max(i for i in range(len(S)) if S[i]<=s+.01)
for i,g in sorted(PLAN.items()):
    keep(cur,E[i-1]+.06); sil(.18 if i!=25 else .5)
    for j,k in enumerate(g):
        if j: sil(GAP)
        for a,b in zip(on,off): NW.append([pos+a,pos+b,'HUSS',i])
        y=h*k
        if i==28:                                        # the whole party: more and more people a little after each other
            for m in range(1,2+2*j): n=int(.018*m*SR*(1+.3*(m%2))); q=np.zeros_like(y); q[n:]=h[:-n]; y=y+q*.33*k
        out.append(np.clip(y,-.97,.97)); pos+=HL
    sil(.22)
    if i==19: a=[s for s,e,w in W if w=='AND' and s>S[20]][0]; cur=a-.04
    else: cur=S[i+1]-.07
keep(cur,len(x)/SR)
n=len(S); S2=[min(w[0] for w in NW if w[3]==i) for i in range(n)]; E2=[max(w[1] for w in NW if w[3]==i) for i in range(n)]
y=np.concatenate(out); sf.write('v.wav',y,SR); json.dump(dict(S=S2,E=E2,W=[w[:3] for w in NW],T=len(y)/SR,voice='anatoly'),open('t.json','w'))
print('T',round(len(y)/SR,2),'peak',round(float(np.abs(y).max()),2)); print([(w[2],round(w[0],2),w[3]) for w in NW if w[3] in(1,2,3,19,20,21,24,25,26)])
