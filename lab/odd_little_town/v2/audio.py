import sys,json,os,numpy as np,soundfile as sf; R=os.environ.get('CCK_REPO','/home/claude/curious-cap-kids-videos'); sys.path[:0]=[R]; os.environ['CCK_LAND']='1'
from build4 import music,ding,pop,place,SR
from kokoro_onnx import Kokoro
from scipy.signal import resample_poly
v,_=sf.read('v.wav'); d=json.load(open('t.json')); S,E=d['S'],d['E']; W=lambda x,l,n=0:[a for a,b,q in d['W'] if S[l]-.01<=a<E[l] and q==x][n]
N=v.size; tt=np.arange(N)/SR; mu=music(int(d['T'])+1); m=np.zeros(N); k=min(N,mu.size); m[:k]=mu[:k]; m*=np.clip((d['T']-tt)/.6,0,1)
for a,b,g in[(S[5]-.1,E[6],.4),(W('GROUND',7)-.1,E[7]+.2,.15),(S[10]-.1,W('SMILES',13)-.1,.22),(W('STOP',17),d['T'],.0)]: m[(tt>a)&(tt<b)]*=g
env=np.convolve(np.abs(v),np.ones(int(.3*SR))/(.3*SR),'same'); mix=v.astype(float)+.2*m*(1-.6*np.clip(env/.06,0,1)); g=np.random.default_rng(3)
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
kid=[lau('af_bella','Ha ha ha ha ha!',1.28),lau('am_puck','Ha ha ha ha ha ha!',1.3),lau('af_heart','Hee hee hee, ha ha ha!',1.22),lau('am_michael','Ha ha ha! Ha ha!',1.25)]
def kids(t,n,g_=.2,sp=.13): [P(kid[(i+int(t*3))%4],t+i*sp,g_) for i in range(n)]
kids(W('LAUGH',0),3,.2); P(slide(.7,280,900),W('FLOAT',0)-.1,.4); kids(S[1]+.2,2,.12); P(pop(),W('HOLD',1)-.05,.4)
P(load('drip'),S[2]+.3,.3); P(slide(.5,200,760),W('JOKE',2)-.2,.5); P(load('splash',1.2),W('JOKE',2)+.05,.3); kids(W('JOKE',2),1,.16)
kids(W('REALLY',3),4,.15); 
for i in range(6): P(pop(),W('BECAUSE',3)+.26*i,.18)
P(kid[2],S[4]+.2,.1); [P(pop(),W('HEAVY',4)+.2*i,.35) for i in range(3)]
kids(S[5]+.1,2,.09); kids(S[6]+.2,3,.13)
P(rumble(1.7),W('GROUND',7)-.2,1.1); P(slide(.55,900,160),W('SITS',7)-.55,.5); P(boom(),W('SITS',7),1.3); P(load('crowd_panic',2.2,1),W('SITS',7)-.2,.14)
P(rumble(1.1),W('PULLS',8)-.2,.7); u=np.arange(int(1.0*SR))/SR; P(np.sign(np.sin(2*np.pi*np.cumsum(620+130*np.sign(np.sin(2*np.pi*2.2*u)))/SR))*np.sin(np.pi*u)*.1,S[8],.45); P(rumble(1.2),W('PUSH',8)-.2,.6)
kids(W('LAUGHS',9),4,.18,.1); kids(W('FLOATS',9),4,.16,.12); P(slide(1.0,240,1100),W('FLOATS',9),.4); P(pop(),W('BO',10)-.05,.5)
for t in np.arange(S[11],W('AND',11)-.1,.38): u=np.arange(int(.08*SR))/SR; P(nz(.08,14)*np.exp(-u*50),t,.35)
P(whoosh(),W('RAN',12)-.1,.7); P(ding(),W('SMILES',13)-.05,.5)
M_=[lau('am_fenrir','Ho ho ho ho!',.62,1.0),lau('am_fenrir','Ha ha ha ha ha ha!',.6,1.0),lau('bm_george','Ha ha ha ha ha!',.6,1.0)]
P(lau('am_fenrir','Hm hm hm.',.66,1.0),W('GIGGLES',14)-.05,.35); P(M_[1],W('LAUGHS',14)-.05,.42); P(slide(1.2,120,620),W('UP',14)-.1,.7); P(load('crowd_cheer',2.6),W('UP',14)+.1,.2)
P(kid[1],W('LAUGHS',15)-.1,.32); kids(W('LAUGHS',15)+.1,3,.16); P(slide(.7,260,900),W('LAUGHS',15)-.1,.4); P(ding(),W('LAUGHS',15),.3)
P(M_[2],S[16],.26); P(M_[0],S[16]+1.2,.24); kids(S[16]+.3,3,.1); P(whoosh(),S[16]-.05,.7); P(M_[1][:int(.75*SR)],S[17],.24)
P(slide(.9,520,150),W('STOP',17)+.1,.5); P(pop(),W('LAUGHING',17)+.35,.4)
sf.write('mix.wav',mix/max(1,np.abs(mix).max()),SR); print('ok')
