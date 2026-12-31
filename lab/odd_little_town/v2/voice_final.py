# ElevenLabs voice (raw.wav, 48 kHz) + al.json (align.py) -> v.wav + t.json. Long pauses are shortened; KEEP = sentences with a real pause BEFORE them.
import json,numpy as np,soundfile as sf
d=json.load(open('al.json')); R,T=d['R'],[list(x) for x in d['T']]; x,SR=sf.read('raw.wav'); x=x/np.abs(x).max()*.95
import os; KEEP=json.load(open('keep.json')) if os.path.exists('keep.json') else {}; LEAD=.12; TAIL=1.8
hh=int(.02*SR); on=np.array([np.abs(x[k:k+hh]).mean()>.008 for k in range(0,len(x)-hh,hh)])
for i in range(len(T)):   # snap: a word starts and ends where there is sound
    a,b=int(T[i][0]/.02),int(T[i][1]/.02); k=[j for j in range(a,min(b+1,len(on))) if on[j]]
    if k:
        g=[j for n_,j in enumerate(k) if n_ and j-k[n_-1]>14]   # a hole of 0.3 s inside a word: the word is after it
        T[i]=[(g[-1] if g and i and R[i][1]!=R[i-1][1] else k[0])*.02,(k[-1]+1)*.02]
for i in range(1,len(T)): T[i][0]=max(T[i][0],T[i-1][0]+.04); T[i-1][1]=min(max(T[i-1][1],T[i-1][0]+.06),T[i][0])
e=np.convolve(np.abs(x),np.ones(int(.02*SR))/(.02*SR),'same')
out=[np.zeros(int(LEAD*SR))]; pos=LEAD; W=[]; f=int(.006*SR); ramp=np.linspace(0,1,f); a=max(0,T[0][0]-.06); shift=pos-a; start=a; cuts=0
def push(a,b):
    s=x[int(a*SR):int(b*SR)].copy()
    if s.size>2*f: s[:f]*=ramp; s[-f:]*=ramp[::-1]
    out.append(s)
S,E={},{}
for i,(w,s) in enumerate(R):
    W.append([T[i][0]+shift,T[i][1]+shift,w]); S.setdefault(s,W[-1][0]); E[s]=W[-1][1]
    if i+1<len(R):
        g0,g1=T[i][1],T[i+1][0]; new=R[i+1][1]!=s; lim=KEEP.get(str(R[i+1][1]),.34) if new else .30
        # real silence inside the gap
        lo,hi=int(g0*SR),int(g1*SR); q=np.where(e[lo:hi]>.012)[0]; aa=g0+(q[q<(hi-lo)*.6].max()/SR if (q<(hi-lo)*.6).any() else 0)+.03; bb=g1-.05
        gap=bb-aa; want=max(.05,lim-.08)
        if new and gap>.05 and (gap>want+.04 or (str(R[i+1][1]) in KEEP and gap<want)):
            keep=min(gap,want)/2; push(start,aa+keep); pad=max(0,want-gap); out.append(np.zeros(int(pad*SR))); start=bb-keep; shift+=-(gap-min(gap,want))+pad; cuts+=1
push(start,T[-1][1]+.25); y=np.concatenate(out+[np.zeros(int(TAIL*SR))]); sf.write('v.wav',y,SR); n=max(S)+1
json.dump(dict(S=[S[i] for i in range(n)],E=[E[i] for i in range(n)],W=W,T=len(y)/SR),open('t.json','w')); print('T',round(len(y)/SR,2),'cuts',cuts,'wpm',round(len(R)/(len(y)/SR)*60))
# very short words (Boom, Pop) stay on screen a little longer
d=json.load(open('t.json'))
for i,w in enumerate(d['W']):
    if w[2] in('BOOM','POP') : w[1]=min(max(w[1],w[0]+.4),d['W'][i+1][0]-.02)
for i in range(len(d['S'])): d['E'][i]=max(w[1] for w in d['W'] if d['S'][i]-.01<=w[0]<(d['S'][i+1]-.01 if i+1<len(d['S']) else 1e9))
d['voice']='anatoly'; json.dump(d,open('t.json','w'))
