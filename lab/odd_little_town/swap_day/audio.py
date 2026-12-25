from snd import *   # every sound has a cause on screen
def thud(T=.25,f=95): u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*(f*u-90*u*u))*np.exp(-u*18)+nz(T,40)*np.exp(-u*40)*.4
def boing(f=300,T=.22): u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*(f*u+f*1.6*u*u))*np.exp(-u*11)*.6
def tok(f=700): u=np.arange(int(.09*SR))/SR; return np.sin(2*np.pi*f*u)*np.exp(-u*55)*.6
def scratch(n=6,dt=.095):   # soft fingertips behind an ear
    x=np.zeros(int((n*dt+.1)*SR))
    for i in range(n):
        T=.07; u=np.arange(int(T*SR))/SR; y=nz(T,9 if i%2 else 13)*np.sin(np.pi*u/T)**2; k=int(i*dt*SR); x[k:k+y.size]+=y
    return x*.7
def crick(T): 
    u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*4200*u)*(np.sin(2*np.pi*24*u)>.2)*(np.sin(2*np.pi*.8*u)>.35)*.06
def musicbox(notes,g0=.28,dt=.3):
    N_=int((len(notes)*dt+1.4)*SR); x=np.zeros(N_)
    for i,n in enumerate(notes):
        if n is None: continue
        f=440*2**((n-69)/12); u=np.arange(int(1.3*SR))/SR; y=(np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*3.01*f*u)*np.exp(-u*5))*np.exp(-u*3.4); k=int(i*dt*SR); x[k:k+y.size]+=y[:N_-k]
    return x*g0
hush(W('COW',0)-.12,E[0]+.1,.1); P(moo(1.25),W('COW',0)+.12,.4); P(boing(330),W('COW',0),.3)
P(whoosh(),S[2]+.08,.35); P(ding(),W('SWAP',2)-.02,.35)
P(cluck(3),W('EVERYBODY',2),.35); P(tok(900),W('MAX',3),.4); P(lau('am_michael','Haha!',1.0),W('TEACHER',3,1)-.05,.3); steps(W('THE',3,1),E[3],.12,.25)
P(rumble(1.7),S[4]-.05,.35); P(slide(.3,500,420),W('BUS',4)-.1,.2)
P(slide(.3,700,1000),W('EAR',5),.2); P(scratch(4),W('BADLY',5),.25)
steps(S[6],W('I',6,0)-.1,.13,.2); P(thud(.4,70),W('HOOF',6)+.25,.7); P(boing(200),W('HOOF',6)+.28,.3)
[P(tok(480+50*(i%2)),W('LAMP',6)-.1+.21*i,.35) for i in range(4)]; P(slide(.6,260,180),W('LEO',6)-.1,.3)
hush(W('WITH',7)-.1,E[7]+.1,.15); P(boing(260),W('WITH',7),.3); [P(click(),W('CHEWING',7)+.3*i,.25) for i in range(2)]
P(scratch(8),S[9]+.35,.7); P(pop(),S[9]+.35,.3); P(scratch(6),W('BEHIND',9),.6); [P(tok(180),W('BEHIND',9)+.21*i,.3) for i in range(4)]
P(load('crowd_cheer',2.0),W('ALL',9),.12); P(scratch(8),S[10],.5)
hush(S[11]-.15,E[11]+.3,.05); P(boing(420),S[11]-.08,.25)
steps(S[12],W('BUT',12)-.1,.11,.4); P(moo(1.0),W('MOO',12),.7); hush(S[13]-.1,S[22]-.1,.05)
P(lau('af_heart','Hahaha!',1.05),W('LAUGHING',14)-.1,.3); P(scratch(6),W('THROUGH',13),.35)
P(musicbox([72,None,71,None,67,None,None,69,None,72,None,None,71],.24,.44),S[15],.75)
P(crick(S[22]-S[16]),S[16]-.05,.6); P(thud(.3,85),W('SAT',17)+.15,.5); P(musicbox([67,None,72,None,None,76],.2,.4),W('IT',17),.6)
P(scratch(9),W('LEFT',18)+.1,.7); P(scratch(10),W('THE',18)+.1,.5); P(musicbox([72,76,79,None,77,76,None,74],.2,.36),W('LEFT',18),.6)
P(scratch(5),S[20],.4); P(slide(.25,700,950),W('ITCHED',20),.15); steps(W('AND',20),E[20],.24,.2)
P(musicbox([72,76,79,None,83,84,None,79,76,None,79],.22,.36),S[21],.7); P(load('crowd_cheer',2.0),W('USED',21),.12); P(scratch(6),W('USED',21),.4)
[P(thud(.5,60),S[22]+a,.35) for a in(0,.4,.85,1.15)]; P(zap(),W('SWAPPED',22)-.02,.4); P(boing(300),W('SWAPPED',22),.3)
P(scratch(8),S[23]+.2,.45); P(scratch(8),W('LEFT',23)+.05,.6); P(moo(1.35),W('EAR',23)+.25,.22)
P(lau('af_heart','Hahaha!',1.05),W('LAUGH',24)-.15,.4)
hush(W('I',25)-.1,E[25]+.2,.3); [P(click(),E[25]+.12+.42*i,.35) for i in range(3)]
done(); print('ok')
