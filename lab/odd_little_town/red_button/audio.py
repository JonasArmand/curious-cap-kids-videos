import sys,json,os,numpy as np,soundfile as sf; R=os.environ.get('CCK_REPO','/home/claude/curious-cap-kids-videos'); sys.path[:0]=[R,R+'/channels/tools']; os.environ['CCK_LAND']='1'
from finish_mix import finish
from build4 import music,ding,pop,place,SR
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
v,_=sf.read('v.wav'); d=json.load(open('t.json')); S,E=d['S'],d['E']; W=lambda x,l,n=0:[a for a,b,q in d['W'] if S[l]-.01<=a<E[l] and q==x][n]
N=v.size; tt=np.arange(N)/SR; mu=music(int(d['T'])+1); m=np.zeros(N); k=min(N,mu.size); m[:k]=mu[:k]; m*=np.clip((d['T']-tt)/.6,0,1)
for a,b,g in[(S[7]-.1,E[7]+.1,.45),(S[8]-.1,E[8],.3),(S[10]-.1,E[10]+.1,.12),(S[13]-.1,W('ALMOST',13)-.05,0)]: m[(tt>a)&(tt<b)]*=g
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
P(whoosh(),.05,.5); P(ding(),W('BUTTON',0),.25); P(pop(),S[1],.3); [P(pop(),W(x,1),.35) for x in('DO','NOT','PRESS')]
steps(S[2],W('PRESSED',2)-.1,.11,.35)
for l,o in((2,.12),(4,.12),(5,.12),(6,.1)): P(click(),W('PRESSED',l)+o,1.1); P(zap(),W('PRESSED',l)+o+.06,.7)
P(click(),W('TWICE',6)+.12,1.2); P(zap(),W('TWICE',6)+.18,.9)
P(slide(1.0,1100,300),S[3]-.1,.45); [P(moo(p),S[3]+x,g_) for p,x,g_ in((1.25,.05,.22),(1.0,.3,.25),(1.4,.55,.18))]; P(boom(),W('COWS',3)+.14,.5); P(moo(.95),W('COWS',3)+.25,.5)
steps(W('AND',4),S[5]-.15,.11,.6,40); P(rumble(1.5),W('ALL',4),.7)
P(cluck(3),W('TEACHER',5)-.1,.45); P(cluck(5),W('CHICKEN',5)+.12,.9)
P(rumble(1.1),W('SO',6)-.25,1.0); P(boom(),W('SO',6)-.1,.8); P(whoosh(),W("THAT'S",6)-.1,.6)
steps(S[7],W('STOP',7)+.2,.36,.35); P(slide(.35,300,620),W('TINY',7)-.05,.5); P(ding(),W('TINY',7)+.12,.35)
for t in np.arange(S[8],S[9]-.1,.16): u=np.arange(int(.03*SR))/SR; P(np.sin(2*np.pi*1900*u)*np.exp(-u*160)*.3,t,.4)
P(slide(.7,300,130),W('TIRED',8)-.05,.35)
P(alarm(1.5),S[9]-.05,.8); P(pop(),W('GETS',9),.6); P(whoosh(),W('GETS',9)-.1,.6); P(ding(),W('SURPRISE',9)-.1,.35)
P(slide(1.0,330,170),W('YEARS',10)+.05,.25); P(pop(),S[11]-.02,.5); P(ding(),W('DID',11),.35)
P(load('crowd_cheer',1.9),W('DAY',11)-.1,.18); P(load('crowd_cheer',1.6),S[12],.14)
steps(W('ALMOST',13)-.05,W('ALMOST',13)+.7,.09,.3); P(cluck(2),W('ALMOST',13)+.3,.5); P(cluck(6),W('ALMOST',13)+.85,.95)
finish(v,m,mix,SR,'mix.wav'); print('ok')
