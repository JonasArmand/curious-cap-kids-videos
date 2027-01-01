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
def coo(p=1.): u=np.arange(int(.55*SR))/SR; f=p*(330+45*np.sin(2*np.pi*2.2*u)); return np.sin(2*np.pi*np.cumsum(f)/SR)*(.6+.4*np.sin(2*np.pi*24*u))*np.sin(np.pi*u/.55)**.7*.4
def flap(t,n=6,g=.3): [P(rustle(.07),t+.085*i,g) for i in range(n)]
def zipp(T=.7): u=np.arange(int(T*SR))/SR; f=60+90*u/T; return np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*nz(T,3)*np.sin(np.pi*u/T)**.4*.35
def bagd(t,g=.5): P(thud(.14,130),t,g); P(rustle(.2),t,g*.6)          # a bag lands or is taken
def gust(a,b,g=.5): P(wind(b-a),a,g); P(rumble(b-a),a,g*.35)
# 0-5 the rule
w_=W('TURNS',0)+.2; bagd(w_,.6); P(pop(),w_,.6); [P(creak(.45),S[1]+.15+1.2*i,.35) for i in range(2)]; P(tok(260),E[1]+.05,.2)
P(slide(.5,300,520),S[2]+.1,.14); bagd(W('NEXT',2)-.18,.8); P(pop(),W('NEXT',2)-.2,.6)
P(glint(1900),S[3]+.9,.4); P(glint(1700),S[4]+.2,.4); P(glint(2100),S[4]+.65,.35); [bagd(S[5]+.15+.22*i,.25) for i in range(4)]
[(P(pop(),W('FOUR',5)-.03+.16*i,.35),bagd(W('FOUR',5)+.02+.16*i,.35)) for i in range(4)]
[P(tok(1900+150*(i%3)),S[6]+.1+.17*i,.1) for i in range(10)]; P(creak(1.2),S[6]+.3,.15)
P(ding(),S[7]+.05,.3); bagd(S[8]+.9,.3); [P(tok(1100 if i%2 else 900),S[9]+.25*i,.22) for i in range(5)]; P(boing(210),W("IT'S",9)+.08,.5); P(pop(),W("IT'S",9)+.08,.6)
# 10-20
P(glint(900),S[10],.25); hush(S[10],S[11],.5); P(boom(),S[11],.55); P(slide(.3,420,300),S[12]+.3,.15); P(tok(330),S[13]+.3,.2)
P(snorepuff(),S[15]+.15,.35); P(blub(300),W('SOUP',15)+.1,.3)
[(P(grow(.2,180+40*i,320+60*i),S[16]-.1+.45*i,.35),P(thud(.16,90),S[16]-.05+.45*i,.6)) for i in range(4)]
P(tok(1700),S[17]+.5,.15); steps(S[17],E[17],.24,.15); [P(tok(1400),S[18]+.2+.16*i,.15) for i in range(6)]
flap(S[19]-.05,11,.45); P(thud(.1,200),S[19]+.9,.35); P(thud(.1,220),S[19]+1.05,.35); P(coo(),S[20]+.1,.5); P(coo(1.25),S[20]+.6,.45)
# 21-25
walk_(S[21]-.05,W('AND',21)-.15,.45,.13); P(thud(.3,70),W('AND',21)-.02,.9); P(boing(170),W('AND',21)+.02,.5); P(thud(.2,110),W('AND',21)+.65,.5); P(coo(1.1),E[21]-.3,.25)
bagd(S[22]+.6,.5); walk_(W('AND',22)-.05,E[22]+.2,.35,.13); P(musicbox([67,71,74,72],.2,.4),S[23],.45); P(zipp(.3),W('WHEN',23)-.05,.3); [P(glint(1300+150*i),W('WHEN',23)+.1+.14*i,.25) for i in range(5)]
[P(zipp(.09),S[24]+.1+.21*i,.3) for i in range(7)]; hush(S[25],E[25]+.4,.15)
# 26-39 the wind
gust(S[26]-.1,W('WIND',26),.35); gust(W('WIND',26)-.1,S[29],.75); [P(pop(),S[27]+.05+.13*i,.45) for i in range(5)]; P(whoosh(),S[27]+.1,.5)
P(slide(.9,300,760),S[28]+.15,.35); P(whoosh(),S[28]+.15,.6); gust(S[29]-.1,S[31],.5); P(slide(1.2,700,520),S[30],.15); P(lau('af_heart','Hahaha!',1.15),S[30]+.9,.12)
gust(S[31]-.1,S[33],.8); [P(creak(.4),S[31]+.2+.8*i,.35) for i in range(3)]; P(tok(300),W('NINE',31),.25); P(slide(.8,280,800),S[32]+.1,.35); P(whoosh(),S[32]+.05,.6)
P(alarm(1.3),S[33]-.05,.6); gust(S[33]-.1,S[35],.7); P(slide(1.1,200,620),W('AND',33)+.15,.45); P(rumble(1.2),W('AND',33)+.1,.5)
[P(rustle(.25),W('STILL',34)+.15*i,.5) for i in range(8)]; [P(tok(1900),S[34]+.2+.2*i,.1) for i in range(5)]
gust(S[35]-.1,S[36],.5); P(boom(),S[36]-.02,.6); hush(S[36]-.1,S[37],.2); gust(S[36],S[39]+.4,.55); [P(rustle(.12),S[37]+.1+.16*i,.35) for i in range(6)]
P(whoosh(),W('THREW',37)-.1,.9); P(slide(.5,300,800),W('THREW',37)-.05,.25); [(P(thud(.12,190),t_,.7),P(pop(),t_,.45)) for t_ in(S[38]+.2,W('AND',38,1)+.15,W('AND',38,2)+.15)]
[P(creak(.5),S[39]+.3+.9*i,.3) for i in range(3)]; P(load('crowd_panic',1.0),S[39]+.1,.08)
# 40-52 night
hush(S[39]+1.5,S[45],.35); gust(S[40]-.2,S[44],.22); P(musicbox([64,67,71,72,71,67],.22,.45),S[40]+.1,.5); P(creak(.7),S[42]+.2,.2); hush(S[44]-.1,S[45],.0)
P(zipp(.9),W('OPENED',45)+.0,.9); P(musicbox([60,64,67,72,76],.24,.13),W('OPENED',45)+.3,.5); [bagd(S[46]+.9+.2*i,.35) for i in range(4)]
[P(pop(),S[47]-.05+.13*i,.3) for i in range(5)]; P(rustle(.25),S[48]+.02,.7); P(tok(1500),W("ZOE'S",48)+.05,.35); P(thud(.15,240),W('THE',48)+.1,.7)
bagd(S[49]+.4,.5); [bagd(W('HOLD',49)+.1+.33*i,.55) for i in range(3)]; hush(S[50]-.1,S[53],.35); P(musicbox([72,71,67,None,64],.2,.42),S[50],.5); hush(S[51]-.1,S[53],.0); P(slide(1.0,300,150),S[52],.12)
# 53-63
P(musicbox([64,67,71,72,76],.24,.36),S[53],.5); P(thud(.14,120),E[53]-.9,.3); bagd(W('AND',53)+.45,.5); steps(S[55],W('ONE',55),.13,.2); [bagd(W('ONE',55)+.05+.3*i,.45) for i in range(4)]
[(P(slide(.16,520-70*i,360-50*i),S[56]+.1+.32*i,.35),P(pop(),S[56]+.24+.32*i,.35)) for i in range(4)]; bagd(W('UNTIL',56)+.2,.5)
P(ding(),S[57]+.05,.4); P(boing(240),S[58]+.45,.3); bagd(S[59]+.45,.4); walk_(W('ONE',59),E[59]+.2,.25,.17); P(creak(.5),S[60]-.05,.35); walk_(S[60]+.4,E[60]+.1,.3,.2)
bagd(S[61]+.2,.3); flap(S[62]-.05,8,.4); P(thud(.1,230),S[62]+.6,.35); P(thud(.1,250),S[62]+.8,.35); P(coo(),S[63]+.15,.35); hush(S[63],E[63]+.9,.2)
P(slide(.45,700,420),E[63]+.35,.2); P(pop(),E[63]+1.1,.7); P(coo(1.3),E[63]+1.2,.45)
done(); print('ok')
