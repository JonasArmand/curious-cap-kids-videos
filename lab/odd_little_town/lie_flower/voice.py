L=["In my town, every lie grows a flower in your garden.", "Mine is just dirt.", "You see, when Max says he isn't tired, he gets a tulip.", "When Zoe says she's five minutes away, she gets three roses.", "The mayor has a forest.", "And there's only one rule.", "You can't pull them up.", "You can cut them, you can mow them, and they're back before breakfast.", "But here's the weird part.", "Every flower smells like something.", "Max's tulip smells like bedtime.", "And me? I'm Bo.", "If your hat is ugly, I tell you.", "If your song is long, I leave.", "So nobody asks me anything.", "Max calls me Dirt.", "Now everyone calls me Dirt.", "But I do have one small blue flower, behind the shed.", "I got it the day my grandpa moved far away, and somebody asked if I was okay.", "It smells like his jacket.", "Then came the big town meeting.", "Everybody was there, all four hundred of us.", "And the mayor asked one simple question.", "Is everybody fine?", "And everybody said, yes, we're fine.", "Boom.", "Four hundred flowers, all at once.", "They came up through the floor and out through the roof.", "Sunflowers as tall as the school.", "The bus stop was gone, and so was the bus.", "The fire chief brought his axe, and they grew back double.", "Leo tried to look cool next to them, and a daisy ate his shades.", "Max ran for the lawnmower.", "The lawnmower is still up there.", "By dinner, you couldn't see the sky.", "And then I noticed it.", "The whole town smelled like bedtime.", "And rain.", "And old jackets.", "The flowers weren't a punishment.", "They were everything we didn't say.", "So I climbed up on the mayor's table.", "My knees were shaking.", "And I said it.", "I'm not fine.", "I miss my grandpa.", "Nobody laughed.", "And behind my shed, one small blue flower closed.", "Pop. Gone.", "It was very quiet.", "Then Max put up his hand.", "He said, I can't sleep without the light on.", "Pop.", "A sunflower fell over.", "Zoe said, I'm never five minutes away.", "Pop.", "Leo said, I need my shades back, I look weird.", "And everybody told him the truth.", "He looks great.", "It took all night.", "By morning, we could see the sky.", "Now my town has the smallest gardens in the world.", "And when we ask if you're okay, we wait for the real answer.", "Nobody calls me Dirt anymore.", "And on Sundays, I call my grandpa.", "But I got a new flower yesterday.", "My grandma asked if I like her soup."]
# ElevenLabs voice (raw.wav, 48 kHz) + al.json (align.py) -> v.wav + t.json. Long pauses are shortened; KEEP = sentences with a real pause BEFORE them.
import json,numpy as np,soundfile as sf
d=json.load(open('al.json')); R,T=d['R'],[list(x) for x in d['T']]; x,SR=sf.read('raw.wav'); x=x/np.abs(x).max()*.95
import sys; KEEP=json.load(open('keep.json')); LEAD=.12; TAIL=1.8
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
json.dump(d,open('t.json','w'))
