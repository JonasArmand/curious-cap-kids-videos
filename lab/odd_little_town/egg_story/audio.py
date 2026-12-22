import sys,json,os,numpy as np,soundfile as sf; R=os.environ.get('CCK_REPO','/home/claude/curious-cap-kids-videos'); sys.path[:0]=[R]; os.environ['CCK_LAND']='1'
from build4 import music,ding,pop,place,SR
v,_=sf.read('v.wav'); d=json.load(open('t.json')); S,E=d['S'],d['E']; W=lambda x,l:[a for a,b,q in d['W'] if S[l]-.01<=a<E[l] and q==x][0]
N=v.size; m=np.zeros(N); mu=music(int(d['T'])+1); k=min(N,mu.size); m[:k]=mu[:k]; tt=np.arange(N)/SR; m*=np.clip((d['T']-tt)/1.5,0,1); st=(tt>S[7]-.1)&(tt<W('RUN',8)); m[st]*=.3; st=(tt>W('BUT',10)-.1)&(tt<S[15]); m[st]*=.35
env=np.convolve(np.abs(v),np.ones(int(.3*SR))/(.3*SR),'same'); mix=v.astype(float)+.2*m*(1-.6*np.clip(env/.06,0,1)); g=np.random.default_rng(2)
def nz(T,w,f=None): n=int(T*SR); x=np.convolve(g.normal(0,1,n),np.ones(w)/w,'same')*w**.5; return x
def rain(T): n=int(T*SR); u=np.arange(n)/SR; return nz(T,3)*np.minimum(1,u/.2)*np.minimum(1,(T-u)/.3)*.09
def thunder(): u=np.arange(int(2.2*SR))/SR; return nz(2.2,160)*np.exp(-u*1.7)*np.minimum(1,u/.03)*(1+.5*np.sin(u*23))*.5
def rumble(T): u=np.arange(int(T*SR))/SR; return (nz(T,240)*.55+.25*np.sin(2*np.pi*46*u))*np.sin(np.pi*u/T)**.6
def whoosh(): u=np.arange(int(.6*SR))/SR; return nz(.6,9)*np.sin(np.pi*u/.6)**2*.35
def slide(T,a,b): u=np.arange(int(T*SR))/SR; f=a+(b-a)*u/T; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/T)**.4*.3
def water(T): 
    o=np.zeros(int(T*SR)+3000)
    for t in np.arange(0,T,.055): w=np.arange(int(.05*SR))/SR; i=int((t+g.uniform(0,.03))*SR); o[i:i+w.size]+=np.sin(2*np.pi*(g.uniform(700,1500)+3000*w)*w)*np.exp(-w*70)*.14
    return o
P=lambda x,t,g_: place(mix,x,max(0,t),g_)

def steps(t0,t1,r,g_=.3):
    for t in np.arange(t0,t1,r): u=np.arange(int(.07*SR))/SR; P(nz(.07,14)*np.exp(-u*55),t,g_)
def snore(T): u=np.arange(int(T*SR))/SR; return nz(T,200)*np.sin(np.pi*u/T)**2*(1+.8*np.sign(np.sin(2*np.pi*24*u)))*.35
def roar(T): u=np.arange(int(T*SR))/SR; f=95-35*u/T+6*np.sin(2*np.pi*17*u); p=2*np.pi*np.cumsum(f)/SR; return (np.tanh(3*np.sin(p)+1.5*np.sin(2.02*p))*.3+nz(T,40)*.25)*np.minimum(1,u/.08)*np.minimum(1,(T-u)/.4)
def sob(T): u=np.arange(int(T*SR))/SR; f=300-90*u/T+12*np.sin(2*np.pi*6*u); p=2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p))*np.sin(np.pi*u/T)*.16
def crack(): u=np.arange(int(.12*SR))/SR; return nz(.12,3)*np.exp(-u*60)*.5
def flap(): u=np.arange(int(.3*SR))/SR; return nz(.3,40)*np.sin(np.pi*u/.3)**2*.45
P(rumble(2.8),0,.35); steps(0,2.7,.17); P(whoosh(),W('GRAB',1)-.1,.6); steps(W('RUN',1),W('SEE',1),.17)
def hatch(t):
    [P(crack(),t+x,.7) for x in(-.55,-.3,-.12)]; P(pop(),t,.6); P(ding(),t+.05,.35)
hatch(W('HATCHES',1)-.1); hatch(W('TINY',2)-.12); hatch(W('BABY',3)-.12); hatch(W('HATCHED',15)-.2)
steps(S[2],W('AND',2),.17); steps(S[3],W('AND',3),.14); steps(S[4],W('HE',4),.5,.35)
D=[a for a,b,q in d['W'] if q=='DAY' and S[5]-.01<=a<E[5]]
for t in D[:2]: P(slide(.5,700,180),t+.45,.5); P(rumble(.35),t+.95,1.2)
steps(D[2],E[5],.09,.45); P(ding(),W('LIGHTNING',5),.35)
P(rumble(4),S[6],.6); P(ding(),W('GOLDEN',6)-.1,.45); P(snore(1.6),S[7]-.1,.9); P(snore(1.3),S[7]+1.7,.7)
P(whoosh(),S[8]+.1,.5); P(slide(.35,150,420),W('OPENED',8)-.1,.6); P(roar(1.1),W('RUN',8)-.1,.9)
steps(S[9],E[10]-1.5,.13,.35); [P(flap(),t,.7) for t in np.arange(S[9],W('EVERYBODY',10)-.3,.55)]; P(roar(.9),W('FASTER',9)-.1,.4); P(rumble(E[9]-S[9]),S[9],.7)
[P(ding(),W('EVERYBODY',10)+.18*i-.1,.25) for i in range(3)]; [P(pop(),W('EVERYBODY',10)+.11*i,.35) for i in range(5)]
P(sob(.8),W('STRANGE',10)+.1,.9); P(sob(.9),W('SOUND',10)+.3,.8); P(sob(1.0),S[11]+.2,.5); P(sob(.9),W('CRYING',11)+.2,.8)
P(whoosh(),W('FLIES',16)-.45,1); [P(flap(),t,.8) for t in np.arange(W('FLIES',16)-.2,d['T']-.4,.48)]; P(ding(),W('FLIES',16),.35)
sf.write('mix.wav',mix/max(1,np.abs(mix).max()),SR)
