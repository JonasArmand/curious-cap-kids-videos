import sys,os; sys.path[:0]=[os.getcwd(),'toon']
import numpy as np,soundfile as sf,json
from build4 import music,ding,pop as popS,place,SR
import day_night as D
v,_=sf.read(D.P+'voice.wav'); mix=v.astype(np.float64).copy(); N=mix.size; tt=np.arange(N)/SR; S=D.S; W=D.W_
mu=music(int(D.TOTAL)+1); m=np.zeros(N); k=min(N,mu.size); m[:k]=mu[:k]; m*=np.clip((D.TOTAL-tt)/2.5,0,1)
e=np.convolve(np.abs(v),np.ones(int(.3*SR))/(.3*SR),'same'); mix+=.16*m*(1-.6*np.clip(e/.06,0,1)); rng=np.random.default_rng(0)
def click():
    n=int(.05*SR); return rng.normal(0,1,n)*np.exp(-np.arange(n)/SR*220)+.6*np.sin(2*np.pi*1900*np.arange(n)/SR)*np.exp(-np.arange(n)/SR*160)
def shimmer():
    o=np.zeros(int(1.6*SR)); 
    for j,f in enumerate((1047,1319,1568,2093,2637)): n=np.arange(o.size-int(j*.08*SR))/SR; o[int(j*.08*SR):]+=np.sin(2*np.pi*f*n)*np.exp(-n*4)*.4
    return o
# crickets under the night scene, soft fade in
c=np.sin(2*np.pi*4300*tt)*(np.sin(2*np.pi*27*tt)>0)*np.clip(np.sin(2*np.pi*1.1*tt)-.2,0,1); mix+=c*.022*np.clip((tt-S[15])/.8,0,1)*np.clip((D.TOTAL-tt)/1,0,1)
for x,t,g in [(popS(),W(1,'EARTH')-.1,.3),(click(),W(5,'TORCH'),.22),(popS(),W(5,'SUN'),.2),(popS(),W(5,'EARTH'),.2),(popS(),W(6,'ON')+.42,.38),(popS(),W(7,'DAY')-.1,.3),(popS(),W(8,'NIGHT')-.1,.3),(popS(),W(9,'OTHER')-.1,.3),(shimmer(),W(11,'GET')-.1,.16),(popS(),W(12,'SUN')-.25,.25),(popS(),W(12,'EARTH')-.45,.25),(ding(),S[13]+.12,.25),(ding(1568),S[13]+.27,.25),(popS(),W(14,'ROTATE')-.1,.25),(popS(),W(14,'SUNRISE')-.1,.25),(popS(),W(14,'SUNSET')-.1,.25)]: place(mix,x,t,g)
sf.write('/tmp/mix_v5.wav',mix/max(1,np.abs(mix).max()),SR)
