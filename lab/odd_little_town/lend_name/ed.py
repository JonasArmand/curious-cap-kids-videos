"""After bo_voice.sh final: Ed keeps his own small voice (free, af_sky) in the places where Anatoly read his two lines. al_ed.json = heard word times of Ed's lines."""
import sys,os,json; R=os.environ['CCK_REPO']; sys.path[:0]=[R+'/toon',R]; os.environ['CCK_LAND']='1'
import build4,numpy as np,soundfile as sf; from lines import L
x,SR=sf.read('v.wav'); t=json.load(open('t.json')); S,E,W=t['S'],t['E'],t['W']; o=json.load(open('al_ed.json')); rms=lambda y:np.sqrt((y[np.abs(y)>.01]**2).mean()); nar=rms(x)
for i in (39,44):
    build4.speak4([('e',L[i])],{'e':('af_sky',.82,(1,1,1))},'ed_.wav',lead=0,gap=0,tail=.1,extra={}); s,r=sf.read('ed_.wav'); q=np.where(np.abs(s)>.01)[0]; s=s[q[0]:q[-1]]
    y=np.interp(np.arange(0,len(s)-1,1.22*r/SR),np.arange(len(s)),s); y*=.85*nar/rms(y); f=int(.008*SR); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
    a=int(S[i]*SR); lim=int((S[i+1]-.12)*SR); room=(lim-a)/SR; need=len(y)/SR; print(i,'room',round(room,2),'need',round(need,2)); assert need<=room,'more pause after this line in keep.json'
    x[a-int(.03*SR):lim]=0; x[a:a+len(y)]=y; T=[tt for tt,(w,s_) in zip(o['T'],o['R']) if s_==i]; k=[w for w in W if S[i]-.01<=w[0]<S[i+1]-.01]; assert len(T)==len(k)
    c=need/(T[-1][1]-T[0][0])
    for w,(p,q_) in zip(k,T): w[0]=S[i]+(p-T[0][0])*c; w[1]=S[i]+(q_-T[0][0])*c
    E[i]=S[i]+need
sf.write('v.wav',np.clip(x,-.98,.98),SR); json.dump(t,open('t.json','w'))
