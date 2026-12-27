import sys,json,re,difflib
from faster_whisper import WhisperModel
import soundfile as sf
m=WhisperModel('small.en',device='cpu',compute_type='int8')
txt=open(sys.argv[1]).read()
seg,_=m.transcribe(sf.read('r16.wav',dtype='float32')[0],word_timestamps=True,beam_size=5,condition_on_previous_text=False)
H=[(w.start,w.end,re.sub(r"[^A-Z0-9']","",w.word.upper())) for s in seg for w in s.words]; H=[h for h in H if h[2]]
sents=[s for s in re.split(r'(?<=[.?!])\s+',re.sub(r'\[[^\]]*\]','',txt).strip()) if s.strip()]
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
json.dump(dict(R=R,T=T,sents=sents),open('al.json','w')); print(len(R),len(H),'diff',bad,'missing',miss)
