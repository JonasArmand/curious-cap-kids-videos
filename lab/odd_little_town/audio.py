import sys,json,os,numpy as np,soundfile as sf; R=os.environ.get('CCK_REPO','/home/claude/curious-cap-kids-videos'); sys.path[:0]=[R]; os.environ['CCK_LAND']='1'
from build4 import music,ding,pop,place,SR
v,_=sf.read('v.wav'); d=json.load(open('t.json')); S,E=d['S'],d['E']; W=lambda x,l:[a for a,b,q in d['W'] if S[l]-.01<=a<E[l] and q==x][0]
N=v.size; m=np.zeros(N); mu=music(int(d['T'])+1); k=min(N,mu.size); m[:k]=mu[:k]; tt=np.arange(N)/SR; m*=np.clip((d['T']-tt)/1.5,0,1); st=(tt>S[5])&(tt<S[6]-.1); m[st]*=.25; st=(tt>S[7]-.1)&(tt<W('AND',8)); m[st]*=.45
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
for i in range(5): P(pop(),W('HATS',0)-.08+.13*i,.45)
P(water(E[1]-S[1]),S[1],.8); P(pop(),S[2]-.1,.45); P(slide(1.1,260,1150),W('MAX',2)+.15,.5); P(ding(),W('TINY',3)-.1,.2); P(water(E[4]-S[4]),S[4],.7)
for w in('TEN','FIFTY','ONE'): P(pop(),W(w,4)-.3,.5)
P(rumble(1.9),W('GROUND',5)-.2,1.0); P(slide(.7,180,900),W('GIANT',6)-.5,.5); P(whoosh(),W('GIANT',6)-.5,.9); P(ding(),W('GIANT',6)+.1,.35)
P(rain(W('AND',8)-S[7]+.1),S[7]-.14,1); P(thunder(),S[7]-.1,.9); [P(whoosh(),W('EVERY',7)-.1+.14*i,.7) for i in range(4)]; P(ding(),W('EXCEPT',7)-.1,.3)
[P(pop(),S[9]-.25+.07*i,.45) for i in range(4)]; P(water(1.5),S[9],.8); P(ding(),S[9]+.1,.35)
sf.write('mix.wav',mix/max(1,np.abs(mix).max()),SR)
