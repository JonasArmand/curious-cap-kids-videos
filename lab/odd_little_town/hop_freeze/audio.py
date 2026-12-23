from snd import *   # every sound has a cause on screen
def boing(f=300,T=.22): u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*(f*u+f*1.6*u*u))*np.exp(-u*11)*.6
def thud(T=.25,f=95): u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*(f*u-90*u*u))*np.exp(-u*18)+nz(T,40)*np.exp(-u*40)*.4
def clink(f=2600): u=np.arange(int(.3*SR))/SR; return (np.sin(2*np.pi*f*u)+.6*np.sin(2*np.pi*f*1.5*u))*np.exp(-u*20)*.35
def icy():
    T=.8; x=np.zeros(int(T*SR)); r=np.random.RandomState(3)
    for i in range(16): c=clink(1800+r.rand()*2600)*(.3+.6*r.rand()); k=int((i*.022+r.rand()*.02)*SR); x[k:k+c.size]+=c[:x.size-k]
    u=np.arange(x.size)/SR; return x+nz(T,5)*np.exp(-u*14)*.5
def wind(T): u=np.arange(int(T*SR))/SR; return nz(T,60)*(.5+.5*np.sin(2*np.pi*.23*u+1))*.25*np.minimum(1,u/.6)*np.minimum(1,(T-u)/.6)
def musicbox(notes,g0=.28,dt=.3):
    N_=int((len(notes)*dt+1.4)*SR); x=np.zeros(N_)
    for i,n in enumerate(notes):
        if n is None: continue
        f=440*2**((n-69)/12); u=np.arange(int(1.3*SR))/SR; y=(np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*3.01*f*u)*np.exp(-u*5))*np.exp(-u*3.4); k=int(i*dt*SR); x[k:k+y.size]+=y[:N_-k]
    return x*g0
def horn(): u=np.arange(int(.35*SR))/SR; return np.tanh(2*(np.sin(2*np.pi*392*u)+np.sin(2*np.pi*494*u)))*np.minimum(1,u/.02)*np.minimum(1,(.35-u)/.05)*.25
def snip(): x=np.zeros(int(.2*SR)); c=click()*.7; x[:c.size]+=c[:x.size]; k=int(.07*SR); x[k:k+c.size]+=c[:x.size-k]; return x
def hops(a,b,dt=.43,g_=.22):
    for i,o in enumerate(np.arange(a,b,dt)): P(thud(),o,g_); P(boing(230+50*(i%3)),o+.04,g_*.35)
hops(.1,W('OR',0)-.1); P(icy(),W('OR',0)-.06,.8); P(whoosh(),W('TODAY',0)-.1,.3)
P(slide(.3,300,420),S[1]+.1,.15); P(pop(),W('HOP',1)-.05,.5); hops(W('I',1,1),S[2]-.15,.43,.18)
[P(thud(.35,60),o,.6) for o in np.arange(S[2]+.1,W('THE',2,1)-.1,.77)]; P(horn(),S[2]+.35,.3)
[P(snip(),W('BARBER',2)-.1+.22*i,.5) for i in range(4)]; P(slide(.5,500,200),W('MISTAKE',2)+.1,.25)
[P(boing(360),S[3]+.1+.52*i,.35) for i in range(3)]; [P(thud(.2,130),S[3]+.5+.52*i,.4) for i in range(2)]; P(clink(1700),S[3]+.55,.3)
hops(S[4],E[4]+.2,.43,.17); hush(S[5]-.1,W('AND',5)-.1,.35); P(ding(),W('FROST',5),.3); P(pop(),W('SNOWMAN',5)-.05,.3)
hush(S[6]-.1,S[7]-.1,.4); [P(boing(200),W('SO',6)+.75*i,.25) for i in range(3)]; [P(thud(.2,110),W('SO',6)+.42+.75*i,.3) for i in range(3)]; hops(W('ALL',6)-.3,E[6]+.3,.43,.12)
hops(S[7],W('BUT',7)+.9,.43,.2); P(slide(.4,420,240),W('DECORATION',7),.2)
hush(S[8]-.1,S[10]-.1,.15); P(wind(S[10]-S[8]),S[8]-.1,.4); [P(nz(.18,9)*np.hanning(int(.18*SR)),S[8]+.4+.34*i,.3) for i in range(6)]
P(boom(),S[9]+.02,.4); hops(S[10]+.1,E[10],.43,.14)
for k in(11,12): P(icy(),W('ICE',k)-.08,1.0); hush(W('ICE',k)-.1,W('ICE',k)+.7,.1)
P(lau('af_heart','Max! Max!',1.15),W('YELL',12)-.1,.3)
hush(S[13]-.1,S[15],.4); P(wind(S[15]-W('HE',13,1)),W('HE',13,1)-.1,.4); steps(W('HE',13,1)-.05,W('IN',13)-.1,.12,.2,40); P(thud(.4,70),W('BOX',13)-.1,.7); P(click(),E[13]+.1,.4)
[P(nz(.18,9)*np.hanning(int(.18*SR)),S[14]+.2+.36*i,.25) for i in range(4)]
hush(S[15]-.1,S[19]-.1,0); P(wind(S[17]-S[15]),S[15]-.1,.35); [P(clink(2100)*.4,W('SHAKING',15)-.05+.07*i,.35) for i in range(9)]
P(musicbox([72,76,79,None,77,74,71,None,72,None,67],.22,.5),W('JUST',16)-.1,.65)
[P(thud(),S[18]+.05+.27*i,.3) for i in range(9)]; [P(boing(230+22*i),S[18]+.09+.27*i,.12) for i in range(9)]
P(whoosh(),S[19]-.05,.3); P(slide(.3,300,420),W('WROTE',19),.15); P(ding(),S[20],.5)
hops(S[21],W('STOPPED',21)-.05,.3,.25); hush(W('STOPPED',21)-.05,S[24]-.1,0); [P(thud(),W('THEN',21,i)+.12,.45) for i in range(3)]; P(thud(.4,58),W('BUS',21)+.1,.7)
MB=S[22]-.1; P(wind(S[24]-MB),MB,.35); P(musicbox([72,None,76,79,None,84,83,None,79,76,None,77,74,None,72,None,71,67,None,72],.24,.38),MB,.8)
P(pop(),W('HIM',23),.3)
P(lau('am_michael','ha ha ha ha ha',1.2),W('LAUGHED',24)-.3,.4); P(boing(500),W('FELL',24)-.1,.5); P(clink(1500),W('FELL',24)+.35,.5)
P(load('crowd_cheer',2.2),S[25]-.05,.16); P(ding(),W('BEST',25),.25); P(lau('am_michael','ha ha ha',1.25),E[25]+.35,.3)
done(); print('ok')
