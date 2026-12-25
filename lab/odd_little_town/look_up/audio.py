# ct.json = shot starts (CT of story.js as a list); write it before running this file
from snd import *   # every sound has a cause on screen
def thud(T=.25,f=95): u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*(f*u-90*u*u))*np.exp(-u*18)+nz(T,40)*np.exp(-u*40)*.4
def boing(f=300,T=.22): u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*(f*u+f*1.6*u*u))*np.exp(-u*11)*.6
def wind(T): u=np.arange(int(T*SR))/SR; return nz(T,60)*(.5+.5*np.sin(2*np.pi*.23*u+1))*.25*np.minimum(1,u/.4)*np.minimum(1,(T-u)/.4)
def gust(T=1.7): u=np.arange(int(T*SR))/SR; return (nz(T,14)*.5+nz(T,50)*.6)*np.sin(np.pi*np.minimum(1,(u/T)**.6))**1.5*.6
def tok(f=700): u=np.arange(int(.09*SR))/SR; return np.sin(2*np.pi*f*u)*np.exp(-u*55)*.6
def tweet():
    T=.3; u=np.arange(int(T*SR))/SR; f=2500+900*np.sin(2*np.pi*9*u); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/T)*.3
def musicbox(notes,g0=.28,dt=.3):
    N_=int((len(notes)*dt+1.4)*SR); x=np.zeros(N_)
    for i,n in enumerate(notes):
        if n is None: continue
        f=440*2**((n-69)/12); u=np.arange(int(1.3*SR))/SR; y=(np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*3.01*f*u)*np.exp(-u*5))*np.exp(-u*3.4); k=int(i*dt*SR); x[k:k+y.size]+=y[:N_-k]
    return x*g0
P(rumble(1.2),0,.35); P(slide(.8,220,420),.15,.12)
P(boom(),S[1]+.06,1.0); P(thud(.4,60),S[1]+.06,.6)
P(lau('af_heart','Hi!',1.15),S[2]+.55,.25); hush(W('NOTHING',2)-.1,E[2]+.2,.1)
P(lau('am_michael','Hiii!',1.15),W('LOUDER',3)-.05,.4); hush(W('STILL',3)-.1,E[3]+.2,.1)
steps(S[4],W('NOT',4),.24,.18)
P(load('rain_light',3.0),S[5]-.05,.4)
P(ding(),W('LOOK',7),.4); P(whoosh(),S[7]+.2,.3)
P(slide(.6,300,700),W('WE',8,1)-.05,.2); P(whoosh(),W('THEN',8)-.05,.3)
[P(tok(620+60*(i%3)),W('AND',9)-.05+.21*i,.4) for i in range(int((W('PAST',10,1)-W('AND',9))/.21))]
[P(tok(620+60*(i%3)),W('PAST',10,1)+.21*i,.28) for i in range(8)]; P(tweet(),W('SURPRISED',10),.5); P(tweet(),W('BIRD',10)+.1,.5)
hush(S[11]-.1,S[15]-.1,.12); P(wind(S[15]-S[11]),S[11]-.1,.35); P(pop(),W('TOP',11)+.1,.3); P(boom(),W('THERE',11)-.08,.45)
[P(load('drip',.5),S[12]+1.0+.45*i,.35) for i in range(3)]; P(load('rain_light',1.6),S[13]-.1,.4)
P(musicbox([72,None,76,79,None,77,76,None,74],.2,.42),S[14],.55)
P(slide(.4,420,240),W('SHOES',15)+.1,.2)
hush(S[16]-.1,S[22]-.1,.05); P(wind(S[20]-S[16]),S[16]-.1,.35)
P(musicbox([72,None,71,None,67,None,None,69,None,72,None,None,71,67,None,64,None,None,67,None,72],.24,.44),S[17],.8)
steps(S[19]+.05,W('FOR',19,1),.24,.12)
P(rumble(S[22]-S[21]+.3),S[21]-.1,.5); P(thud(.5,55),S[22]-.2,.6)
[P(boing(240+40*i),W('SO',22)+.1+.2*i,.25) for i in range(3)]; P(ding(),W('DID',22)+.15,.3)
P(rumble(1.4),S[23],.35); P(load('crowd_cheer',2.4),S[23]+.1,.16)
P(musicbox([76,79,84,None,83,79,None,76,77,81,84],.22,.3),W('SAT',23)-.1,.6)
P(lau('af_heart','Hi! Hi!',1.15),W('HI',25)+.05,.3); P(lau('am_michael','Hi!',1.3),W('HI',25)+.3,.3)
P(gust(2.0),W('WAVES',26)-.1,1.0); hush(W('WAVES',26)-.1,E[26]+.3,.3)
X0=json.load(open('ct.json'))[51]; [P(pop(),X0+.32+.05*i,.25) for i in range(4)]; P(load('crowd_cheer',1.0),X0+.5,.14); P(thud(.2,120),X0+2.05,.6); P(boing(380),X0+2.07,.35)
done(); print('ok')
