import sys,json,re,difflib
from faster_whisper import WhisperModel
import soundfile as sf
m=WhisperModel('small.en',device='cpu',compute_type='int8')
txt=open(sys.argv[1]).read()
seg,_=m.transcribe(sf.read('r16.wav',dtype='float32')[0],word_timestamps=True,beam_size=5,condition_on_previous_text=False)
H=[(w.start,w.end,re.sub(r"[^A-Z0-9']","",w.word.upper())) for s in seg for w in s.words]; H=[h for h in H if h[2]]
sents=json.load(open("L.json"))
R=[(re.sub(r"[^A-Z0-9']","",w.upper()),i) for i,s in enumerate(sents) for w in s.split()]; R=[r for r in R if r[0]]
sm=difflib.SequenceMatcher(None,[r[0] for r in R],[h[2] for h in H],autojunk=False); T=[None]*len(R); bad=[]
for op,a,b,c,d in sm.get_opcodes():
    if op=='equal':
        for k in range(b-a): T[a+k]=H[c+k][:2]
    elif op!='insert':
        bad.append((' '.join(r[0] for r in R[a:b]),' '.join(h[2] for h in H[c:d])))
        if d>c:
            t0,t1=H[c][0],H[d-1][1]; n=b-a
            for k in range(n): T[a+k]=(t0+(t1-t0)*k/n,t0+(t1-t0)*(k+1)/n)
miss=[(i,R[i][0]) for i,x in enumerate(T) if x is None]
# a word that was not heard is usually said: it gets the room between its neighbours. Listen to that place.
for i,x in enumerate(T):
    if x is None:
        j=next((k for k in range(i,len(T)) if T[k]),None); a0=T[i-1][1] if i else 0.; b0=T[j][0] if j is not None else a0+.3; n=(j if j is not None else len(T))-i
        if b0-a0<.08*n: a0=max(T[i-1][0]+.06 if i else 0.,b0-.12*n); 
        if i: T[i-1]=(T[i-1][0],min(T[i-1][1],a0))
        for k in range(n): T[i+k]=(a0+(b0-a0)*k/n,a0+(b0-a0)*(k+1)/n)
        print(f'CHECK listen at {a0:.1f} s: "'+' '.join(r[0] for r in R[i:i+n])+'" was not heard, its time is a guess')
json.dump(dict(R=R,T=T,sents=sents),open('al.json','w')); print(len(R),len(H),'diff',bad,'missing',miss)
