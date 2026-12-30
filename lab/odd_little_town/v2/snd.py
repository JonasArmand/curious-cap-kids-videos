"""Sounds and clock for a Bo story. audio.py: from snd import *; cues with P(sound(), time, gain); done(). SR, W(word,line,nth), S, E from the voice."""
import sys,json,os,numpy as np,soundfile as sf; R=os.environ.get('CCK_REPO','/home/claude/curious-cap-kids-videos'); sys.path[:0]=[R,R+'/channels/tools']; os.environ['CCK_LAND']='1'
from finish_mix import finish
from build4 import music,ding,pop,place,SR
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
v,VR=sf.read('v.wav'); V_=v; v=resample_poly(v,SR,VR) if VR!=SR else v;  d=json.load(open('t.json')); S,E=d['S'],d['E']; W=lambda x,l,n=0:[a for a,b,q in d['W'] if S[l]-.01<=a<E[l] and q==x][n]
N=v.size; tt=np.arange(N)/SR; mu=music(int(d['T'])+1); m=np.zeros(N); k=min(N,mu.size); m[:k]=mu[:k]; m*=np.clip((d['T']-tt)/.6,0,1)
env=np.convolve(np.abs(v),np.ones(int(.3*SR))/(.3*SR),'same'); mix=np.zeros(N);  # effects only; voice and music join in finish()
g=np.random.default_rng(3)
D=os.environ['KOKORO_DIR']; K=Kokoro(D+'/kokoro-v1.0.onnx',D+'/voices-v1.0.bin')
def lau(voice,txt,pitch,speed=1.15):
    a,sr=K.create(txt,voice=voice,speed=speed,lang='en-us'); a=np.trim_zeros(np.asarray(a,float)); a=resample_poly(a,int(100*SR/sr),int(100*pitch)); return a/np.abs(a).max()
P=lambda x,t,g_: place(mix,x,max(0,t),g_)
def load(n,sec=None,at=0):
    a,sr=sf.read(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sfx',n+'.wav'),always_2d=True); a=a.mean(1); a=resample_poly(a,SR,sr) if sr!=SR else a; a=a[int(at*SR):]; a=a[:int(sec*SR)] if sec else a; a=a.copy(); f=min(a.size//3,int(.25*SR)); a[-f:]*=np.linspace(1,0,f); return a/max(1e-6,np.abs(a).max())
def nz(T,w): n=int(T*SR); return np.convolve(g.normal(0,1,n),np.ones(w)/w,'same')*w**.5
def whoosh(): u=np.arange(int(.6*SR))/SR; return nz(.6,9)*np.sin(np.pi*u/.6)**2*.35
def slide(T,a,b): u=np.arange(int(T*SR))/SR; f=a+(b-a)*u/T; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/T)**.4*.3
def rumble(T): u=np.arange(int(T*SR))/SR; return (nz(T,240)*.55+.25*np.sin(2*np.pi*46*u))*np.sin(np.pi*u/T)**.6
def boom(): u=np.arange(int(1.4*SR))/SR; return np.sin(2*np.pi*(62*u-16*u*u))*np.exp(-u*3.2)*.9+nz(1.4,120)*np.exp(-u*5)*.6

def click(): u=np.arange(int(.22*SR))/SR; return (np.sin(2*np.pi*150*u)*np.exp(-u*26)+nz(.22,4)*np.exp(-u*70)*.5)*.9
def zap(): u=np.arange(int(.5*SR))/SR; return np.sin(2*np.pi*np.cumsum(300+1500*u+220*np.sin(2*np.pi*22*u))/SR)*np.sin(np.pi*u/.5)*.22
def moo(p=1.): u=np.arange(int(.95*SR))/SR; f=p*(150+30*np.sin(np.pi*u/.95)-20*u); ph=2*np.pi*np.cumsum(f)/SR; x=sum(np.sin(k*ph)*np.exp(-((k*f-420)/260)**2) for k in range(1,9)); x=x+.6*np.sin(ph); return x/np.abs(x).max()*np.minimum(1,u/.12)*np.minimum(1,(.95-u)/.25)*.5
def cluck(n=3):
    o=[]
    for i in range(n): d_=.09 if i<n-1 else .26; u=np.arange(int(d_*SR))/SR; f=520+380*np.sin(np.pi*u/d_)+(120 if i==n-1 else 0); ph=2*np.pi*np.cumsum(f)/SR; o+= [np.tanh(2.2*np.sin(ph)+.8*np.sin(2*ph))*np.sin(np.pi*u/d_)**.6*.32,np.zeros(int(.05*SR))]
    return np.concatenate(o)
def steps(t0,t1,r,g_=.3,lo=14):
    for t in np.arange(t0,t1,r): u=np.arange(int(.08*SR))/SR; P(nz(.08,lo)*np.exp(-u*50),t,g_)
def alarm(T): u=np.arange(int(T*SR))/SR; return np.sign(np.sin(2*np.pi*np.where((u*5)%1<.5,880,660)*u))*.07*np.minimum(1,(T-u)/.1)
def snorepuff(): return slide(.5,260,140)
def hush(a,b,k): m[(tt>a)&(tt<b)]*=k          # music down (or 0 = off) between two times
def done():   # a 48 kHz voice (ElevenLabs) keeps its full sound: music and effects are lifted to its rate
    up=(lambda a: resample_poly(a,VR,SR)) if VR!=SR else (lambda a: a); finish(V_,up(m),up(mix),VR,'mix.wav')
