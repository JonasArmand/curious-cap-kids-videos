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
# 0-6
for i in range(7): P(grow(.3,220+40*i,560+60*i),W('GROWS',0)-.5+.09*i,.22)
[P(pop(),W('GROWS',0)-.35+.11*i,.3) for i in range(6)]; P(rustle(.8),W('GROWS',0)-.4,.5); P(tok(300),S[1]+.1,.35); P(tok(220),S[1]+.4,.3)
P(slide(.9,330,200),S[2]+.4,.18); P(grow(.35),W('GETS',2)-.1,.5); P(pop(),W('GETS',2)+.05,.6)
P(ring(.5),S[3]-.05,.12); P(load('drip',.4),S[3]+.8,.5); [ (P(grow(.25,300+80*i,700+90*i),W('THREE',3)-.1+.2*i,.4),P(pop(),W('THREE',3)+.02+.2*i,.5)) for i in range(3)]
P(rustle(.9),S[4],.7); P(boing(240),S[4]+.25,.25); P(ding(),S[5],.2)
# 7-19
P(slide(E[6]-S[6]-.4,240,640),S[6],.3); P(boing(420),E[6]-.32,.5); P(thud(),E[6]-.05,.5)
[P(snip(),W('CUT',7)-.05+.13*i,.6) for i in range(3)]; P(rumble(1.1),W('MOW',7)-.35,.8); P(rustle(1.),W('MOW',7)-.3,.8)
[P(pop(),W('BACK',7)-.05+.06*i,.4) for i in range(7)]; P(boing(300),W('BACK',7)+.1,.2)
P(glint(900),S[8],.25); [P(glint(1100+200*i),S[9]+.35+.2*i,.4) for i in range(3)]; P(musicbox([76,72,69,64],.22,.42),S[10],.55); P(snorepuff(),S[10]+.9,.3)
P(tok(500),S[11]+.1,.3); P(boing(200),W('UGLY',12),.3); P(slide(.35,520,260),W('TELL',12),.25)
P(musicbox([67,69,71,72,71,69,67,64],.18,.2),S[13],.5); walk_(W('LEAVE',13)-.25,E[13]+.1,.35,.2)
P(load('hiss',.8),S[14]+.2,.12); P(thud(.15,200),S[15]+.15,.4); P(lau('am_michael','Haha!',1.15),W('DIRT',15)+.25,.18); P(lau('af_heart','Hahaha!',1.15),S[16]+.7,.18)
walk_(S[17]+.1,S[17]+1.7,.25,.28); P(glint(1300),W('BEHIND',17),.4); P(musicbox([72,76,79,76,74,72],.24,.42),S[18],.6); walk_(S[18]+.8,W('AND',18)-.1,.2,.32)
P(grow(.4),W('OKAY',18)-.15,.4); P(pop(),W('OKAY',18)+.02,.35); P(glint(1000),S[19]+.2,.4); hush(S[18]-.1,E[19]+.3,.35)
# 20-34
P(bell(),S[20]-.1,.5); walk_(S[20]+.1,E[20],.25,.18); [P(tok(260+30*(i%4)),S[21]+.1+.17*i,.18) for i in range(12)]; P(tok(150),S[22]+.1,.6); P(tok(150),S[22]+.32,.6)
hush(S[23]-.05,S[25],.12); P(tok(900),S[23]-.25,.2); P(slide(.3,300,340),W('YES',24)-.1,.1); P(rumble(.75),S[25]-.75,.35)
P(boom(),S[25]-.05,1.); P(rumble(1.3),S[25],.9); [P(pop(),S[25]+.05+.07*i,.45) for i in range(12)]; P(load('crowd_cheer',.8),S[25]+.25,.12)
[P(grow(.3,200+30*(i%6),500+70*(i%7)),S[26]+.06*i,.2) for i in range(22)]; P(thud(.3,70),S[27]+.1,.9); P(crunch(1.),S[27]+.12,.8); P(slide(1.1,120,420),S[27]+.2,.3)
P(boom(),W('OUT',27)-.05,.7); [P(tok(420+90*(i%4)),W('OUT',27)+.4+.09*i,.4) for i in range(9)]; P(slide(1.4,140,360),S[28],.3); P(rustle(1.4),S[28],.5)
P(slide(1.1,200,700),S[29]+.1,.3); P(boing(260),E[29]-1.25,.2); P(alarm(.25),W('BUS',29,1),.12); P(slide(.8,300,250),W('BUS',29,1),.15)
P(whoosh(),W('AXE',30)-.25,.6); P(thud(.3,110),W('AXE',30)+.08,1.); [P(pop(),W('GREW',30)-.1+.09*i,.5) for i in range(5)]; P(slide(.6,200,620),W('GREW',30)-.2,.35)
P(ding(),S[31]+.4,.15); P(whoosh(),W('ATE',31)-.3,.5); P(click(),W('ATE',31)-.02,1.); [P(crunch(.7),W('ATE',31)+.2+.2*i,.6) for i in range(5)]
walk_(S[32],E[32],.45,.13); P(rumble(1.2),S[33],.35); P(slide(1.,330,290),S[33]+.1,.15); P(wind(1.9),S[34],.7); hush(S[34]-.1,S[36],.35)
# 35-49 the turn
[P(slide(.12,900,1300),S[35]+.1+.22*i,.12) for i in range(2)]; P(musicbox([76,None,72,None,69,None,64],.22,.5),S[36],.55); [P(load('drip',.4),S[37]+.1+.17*i,.6) for i in range(4)]; P(musicbox([72,76,79],.24,.3),S[38],.5)
P(musicbox([64,67,72,71,67,64,62,60],.2,.45),S[39],.5); walk_(S[41]+.2,S[41]+1.,.3,.26); P(thud(.2,130),S[41]+1.3,.6)
[P(tok(170 if i%2 else 210),S[42]+.05+.085*i,.28) for i in range(12)]; hush(S[42]-.1,S[47],.0); hush(S[47],S[50],.15)
P(slide(.6,520,260),W('CLOSED',47)-.35,.25); bang(S[48]+.0,.9); [P(glint(1500-150*i),S[48]+.35+.22*i,.22) for i in range(5)]; P(load('drip',.4),S[49]+.7,.35)
# 50-60 everybody
P(rustle(.25),W('PUT',50),.4); P(click(),W('LIGHT',51)-.1,.4); bang(S[52]-.0,.9); P(slide(.8,500,140),S[53]+.05,.4); P(boom(),S[53]+(CTD:=(S[54]-.1-(S[53]-.1))*.75)-.1,.7)
[P(tok(620),S[54]+.3+.3*i,.18) for i in range(6)]; [bang(S[55]+.1+.13*i,.75) for i in range(3)]; P(crunch(.5),S[56]+.5,.35); P(tok(330),W('LOOK',56),.3)
P(lau('af_heart','Hahaha!',1.1),S[57]+.6,.12); P(ding(),S[58],.6); P(glint(1900),S[58]+.15,.5); P(load('crowd_cheer',1.),S[58]+.2,.14)
[P(pop(),S[59]+.05+i*(E[59]-S[59]+.2)/16,.45) for i in range(16)]; P(musicbox([60,64,67,72,76,79,84],.24,.14),S[60]-.05,.6); P(slide(.5,1900,2500),S[60]+.6,.06); P(slide(.4,2100,2700),S[60]+1.1,.06)
# 61-66
[P(pop(),S[61]+.2+.25*i,.3) for i in range(4)]; [P(load('drip',.4),W('GARDENS',61)-.05+.2*i,.6) for i in range(6)]; hush(S[62],E[62]+.2,.3); [P(tok(900 if i%2 else 700),W('WE',62,1)+.35*i,.3) for i in range(4)]
P(thud(.12,320),S[63]+.42,.7); P(lau('am_michael','Haha!',1.1),S[63]+.8,.14); P(ring(.45),S[64]-.05,.14); P(lau('am_michael','Hahaha!',.8),W('CALL',64)+.5,.16)
P(grow(.4),W('FLOWER',65)-.3,.45); P(pop(),W('FLOWER',65)-.1,.55); P(tok(420),S[66]+.4,.25)
P(boing(240),E[66]+.35,.5); P(pop(),E[66]+.45,.7); P(pop(),E[66]+.8,.7); P(lau('af_heart','Hahaha!',.9),E[66]+1.,.14)
done(); print('ok')
