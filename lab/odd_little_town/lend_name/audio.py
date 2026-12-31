from snd import *   # every sound has a cause on screen
def thud(T=.25,f=95): u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*(f*u-90*u*u))*np.exp(-u*18)+nz(T,40)*np.exp(-u*40)*.4
def boing(f=300,T=.22): u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*(f*u+f*1.6*u*u))*np.exp(-u*11)*.6
def tok(f=700): u=np.arange(int(.09*SR))/SR; return np.sin(2*np.pi*f*u)*np.exp(-u*55)*.6
def beat(T,b=.42):   # our own little drum loop from the radio
    x=np.zeros(int((T+.4)*SR)); i=0
    while i*b/2<T:
        k=int(i*b/2*SR); y=thud(.22,70) if i%4==0 else (nz(.08,3)*np.exp(-np.arange(int(.08*SR))/SR*60)*.5 if i%2 else nz(.14,8)*np.exp(-np.arange(int(.14*SR))/SR*30)*.6); x[k:k+y.size]+=y; i+=1
    for j,n in enumerate([60,63,65,63,67,65,63,58]*int(T/(b*4)+1)):
        k=int(j*b/2*SR); 
        if k>T*SR: break
        u=np.arange(int(.16*SR))/SR; f=440*2**((n-69)/12); y=np.sign(np.sin(2*np.pi*f*u))*np.exp(-u*16)*.16; x[k:k+y.size]+=y
    return x*.7
def musicbox(notes,g0=.28,dt=.3):
    N_=int((len(notes)*dt+1.4)*SR); x=np.zeros(N_)
    for i,n in enumerate(notes):
        if n is None: continue
        f=440*2**((n-69)/12); u=np.arange(int(1.3*SR))/SR; y=(np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*3.01*f*u)*np.exp(-u*5))*np.exp(-u*3.4); k=int(i*dt*SR); x[k:k+y.size]+=y[:N_-k]
    return x*g0
def wind(T): u=np.arange(int(T*SR))/SR; return nz(T,60)*(.5+.5*np.sin(2*np.pi*.23*u+1))*.25*np.minimum(1,u/.4)*np.minimum(1,(T-u)/.4)
def crunch(f=1.): u=np.arange(int(.16*SR))/SR; return (nz(.16,6)*np.exp(-u*30)+nz(.16,22)*np.exp(-u*22)*.8)*np.minimum(1,u/.008)*.7*f
def glint(f=1500): u=np.arange(int(.35*SR))/SR; return (np.sin(2*np.pi*f*u)+.4*np.sin(2*np.pi*2.01*f*u))*np.exp(-u*14)*.3
def ring(T): u=np.arange(int(T*SR))/SR; return (np.sin(2*np.pi*1180*u)+np.sin(2*np.pi*1480*u))*(np.sin(2*np.pi*21*u)>0)*np.minimum(1,u/.01)*np.minimum(1,(T-u)/.03)*.3
def drag_(): u=np.arange(int(.34*SR))/SR; return nz(.34,30)*np.sin(np.pi*u/.34)*.5
def walk_(a,b,g=.35,gap=.3): [P(crunch(1-.2*(i%2)),t,g) for i,t in enumerate(np.arange(a,b,gap))]
def limp(a,b,g=.35,gap=.62):
    for t in np.arange(a,b,gap): P(crunch(),t,g); P(drag_(),t+gap*.42,g)
def prints(a,b,n=6,g=.3): [P(glint(1100+90*(i%5)),t,g) for i,t in enumerate(np.linspace(a,b,n))]
def bark(): return np.concatenate([slide(.09,700,420),np.zeros(int(.06*SR)),slide(.1,720,400)])*1.2
def blub(f=300,T=.13): u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*(f*u+f*3.2*u*u))*np.exp(-u*16)*np.minimum(1,u/.006)*.6
def wash(T,g=1.): u=np.arange(int(T*SR))/SR; return nz(T,26)*(np.sin(np.pi*u/T)**1.4)*(.7+.3*np.sin(2*np.pi*.6*u))*.5*g
def snip(): return np.concatenate([tok(2100)*.7,np.zeros(int(.05*SR)),tok(2600)*.7])
def bell(T=.9): u=np.arange(int(T*SR))/SR; return (np.sin(2*np.pi*1320*u)+.6*np.sin(2*np.pi*2210*u))*(.6+.4*np.sign(np.sin(2*np.pi*17*u)))*np.exp(-u*1.6)*.35
def piano(ns,dt=.16):
    x=np.zeros(int((len(ns)*dt+.8)*SR))
    for i,n in enumerate(ns):
        if n is None: continue
        f=440*2**((n-69)/12); u=np.arange(int(.7*SR))/SR; y=(np.sin(2*np.pi*f*u)+.5*np.sin(4*np.pi*f*u)+.2*np.sin(6*np.pi*f*u))*np.exp(-u*6)*np.minimum(1,u/.004)*.3; k=int(i*dt*SR); x[k:k+y.size]+=y[:x.size-k]
    return x
def blubs(a,b,n,g=.3): [P(blub(240+70*((i*5)%7)),t,g) for i,t in enumerate(np.linspace(a,b,n))]
def pluck(n,T=.9): f=440*2**((n-69)/12); u=np.arange(int(T*SR))/SR; return (np.sin(2*np.pi*f*u)+.4*np.sin(4*np.pi*f*u)*np.exp(-u*6))*np.exp(-u*6)*np.minimum(1,u/.004)*.4
def grow(T=.4,a=260,b=760): return slide(T,a,b)
def rustle(T=.5): u=np.arange(int(T*SR))/SR; return nz(T,4)*np.sin(np.pi*u/T)*(.6+.4*np.sin(2*np.pi*13*u))*.3
def bang(t,g=.6): P(pop(),t,g); P(glint(1700),t+.03,g*.4); P(rustle(.35),t+.05,g*.5)
def knock(t,g=.6): [P(thud(.13,170),t+d,g) for d in(0,.2,.4)]
def clack(t,g=.4): P(tok(1500),t,g); P(tok(900),t+.03,g*.7)          # a name plate
def creak(T=.8): u=np.arange(int(T*SR))/SR; return np.sign(np.sin(2*np.pi*np.cumsum(70+50*np.sin(2*np.pi*.9*u/T))/SR))*nz(T,12)*np.sin(np.pi*u/T)*.5
CL=[[72,76,79,76],[74,77,81,79]]
# 0-5
P(whoosh(),W('LEND',0)-.1,.5); clack(W('LEND',0)+.6,.6); clack(W('LEND',0)+.68,.5); P(tok(300),S[1]+.1,.3); walk_(S[1]+.1,E[1]+.2,.2,.24)
clack(S[2]+.8,.6); P(pop(),S[2]+.8,.4); P(lau('am_michael','Haha!',1.1),W('YOU',2,1),.14)
[P(tok(700+60*(i%3)),S[3]+.2+.14*i,.16) for i in range(6)]; P(boing(240),W('MATHS',3)-.1,.25); P(load('drip',.4),W('TEST',3),.4)
P(ding(),S[4]+.05,.4); clack(S[4]+.7,.3); P(slide(.35,500,820),S[5]+.7,.2); clack(S[5]+.95,.5)
P(load('crowd_cheer',1.),W('AND',5),.12); [ (P(boing(420+110*i),W('THREE',5)-.13+.24*i,.35),P(pop(),W('THREE',5)-.05+.24*i,.5)) for i in range(3)]
# 6-12
P(ding(),S[6],.2); walk_(S[7],S[7]+.9,.4,.15); clack(E[7]-.3,.5); P(snorepuff(),S[8]+.3,.35); P(snorepuff(),S[8]+1.3,.35)
P(alarm(.5),W('NOBODY',8)+.2,.5); P(alarm(.5),W('NOBODY',8)+.9,.5); P(snorepuff(),E[8]-.1,.4)
P(glint(900),S[9],.25); hush(S[9],E[12]+.2,.45); P(wind(2.0),S[10],.4); knock(S[11]-.05,.55); P(creak(.6),S[12]+.05,.35); walk_(W("THERE'S",12)+.15,E[12]+.2,.25,.11); P(tok(260),E[12]+.1,.2)
# 13-21
clack(S[13]+.05,.45); P(slide(.35,400,700),S[14]+.35,.12); P(slide(.35,700,400),S[14]+1.0,.12); P(boom(),S[15]-.05,.5); P(boing(200),S[15]+.05,.35)
walk_(S[16],E[16],.2,.26); P(tok(330),E[16],.2); walk_(S[17],W('FOR',17),.25,.22); P(slide(.3,420,260),E[17]-.45,.2); clack(E[17]-.05,.5)
P(lau('am_michael','Haha!',1.15),W('HALF',18)+.2,.18); P(lau('af_heart','Hahaha!',1.15),S[19]+.7,.18)
P(musicbox([67,71,74,72,71,67],.2,.4),S[20],.5); walk_(S[21],S[21]+1.,.3,.14); P(tok(300),S[22]+.4,.3)
# 22-33
P(slide(.35,600,240),S[23]+.5,.3); P(boing(200),S[23]+.55,.35); [P(tok(250+40*i),S[24]+.05*i,.25) for i in range(7)]; P(load('crowd_panic',.8),S[24]+.05,.1)
P(thud(.25,80),W('OPENED',25)+.05,.7); P(rustle(.4),W('OPENED',25),.5); P(slide(.5,500,200),W('EMPTY',25)-.2,.25)
P(whoosh(),S[26]+.1,.35); [P(tok(200+30*(i%7)),S[27]+.02+.045*i,.35) for i in range(26)]
P(rumble(1.4),S[28],.3); P(tok(880),W('CALL',28)-.05,.2); P(boing(250),W('STOPS',28),.2)
[P(tok(1150),S[29]+.3+.35*i,.12) for i in range(3)]; P(whoosh(),W('DINNER',29)+.1,.4); P(rumble(1.8),S[30]-.05,.7); walk_(S[30],E[30]+.1,.4,.07)
P(boom(),W('AND',31)+.25,.5); P(rumble(.7),W('AND',31)-.05,.8); walk_(W('AND',31)-.1,W('AND',31)+.6,.4,.05)
[P(tok(500+80*(i%2)),S[32]+.2+.35*i,.16) for i in range(4)]; P(thud(.2,120),W('HE',32,1)+.65,.6); P(boing(170),W('HE',32,1)+.7,.2)
[P(crunch(.4),S[33]+.4+.18*i,.25) for i in range(6)]; P(slide(.4,480,300),W('BUT',33)+.1,.25)
# 34-47
P(ding(),S[34]+.6,.5); P(glint(1700),S[34]+.65,.4); P(tok(300),S[35]+.4,.25)
hush(S[36]-.1,S[38],.3); [P(tok(900 if i%2 else 700),S[36]+.1+.5*i,.18) for i in range(int((S[38]-S[36]-.5)/.5))]; knock(W('HEARD',37)-.05,.7); walk_(S[38],S[38]+.6,.2,.14)
hush(S[38],E[44]+.5,.0); P(load('drip',.4),E[42]+.5,.25); [P(tok(700),E[42]+.25+.5*i,.12) for i in range(3)]
hush(E[44]+.5,S[54],.5); P(musicbox([76,None,72,None,69,72,None,76],.22,.42),S[45]-.2,.55); P(musicbox([72,74,76,79,76,74,72],.2,.42),W('SOMEBODY',47)-.9,.5)
# 48-54
P(creak(1.1),S[48]+.3,.45); P(musicbox([64,67,71,72],.24,.32),S[49]-.05,.5); [clack(S[50]+.25+.33*i,.22) for i in range(8)]
P(slide(.4,300,420),S[51]+.2,.15); [clack(S[51]+.1+.12*i,.35) for i in range(9)]; clack(S[53]+.85,.7); P(glint(1500),S[53]+.95,.35)
walk_(S[54]+.05,W('AND',54)-.1,.35,.26); hush(W('AND',54),E[55]+.7,.0)
# 55-63
P(boom(),E[55]+.2,.35); P(glint(1800),E[55]+.25,.5); walk_(S[56],W('NAMES',57)+.4,.45,.12); [clack(S[56]+.2+.13*i,.35) for i in range(int((W('NAMES',57)-S[56])/.13)-1)]
P(pop(),W('NAMES',57)-.3,1.); P(whoosh(),W('NAMES',57)-.32,.7); P(load('crowd_cheer',1.2),W('NAMES',57),.14); [clack(W('NAMES',57)+.05+.05*i,.35) for i in range(22)]; P(musicbox([60,64,67,72,76,79,84],.26,.12),W('NAMES',57)-.2,.6)
[clack(S[58]+.55+.16*i,.6) for i in range(4)]; P(lau('af_heart','Hahaha!',1.1),S[58]+1.,.1); [P(thud(.1,240),W('NOBODY',58)+.1+.06*i,.35) for i in range(4)]
P(ding(),S[59]+.1,.3); P(thud(.12,320),S[60]+.42,.7); clack(S[61]+.05,.5); hush(S[62],E[62]+.6,.1); P(slide(.35,520,240),W('LOSE',62)+.0,.3)
P(boing(300),E[62]+.45,.45); P(lau('af_heart','Hahaha!',1.3),E[62]+.55,.22); clack(E[62]+1.15,.8); P(pop(),E[62]+1.15,.6)
done(); print('ok')
