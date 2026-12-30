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
spl=lambda T=.8: load('splash',T)
P(wash(2.6),.05,.7); blubs(.5,E[0],4,.25); P(boing(220),S[1]+.15,.2)
P(slide(.3,240,180),S[2]+.05,.25); [P(spl(.5),t,.3) for t in np.arange(S[2]+.45,W('WAIST',2)-.3,.55)]; P(wash(1.6),S[2]+.2,.5); P(spl(.7),W('SITS',2)+.25,.6); P(thud(.3,70),W('SITS',2)+.25,.6)
[P(blub(330+60*i),S[3]+.15+.16*i,.5) for i in range(5)]; P(ding(),W('FINS',3),.2)
[P(snip(),t,.45) for t in np.arange(S[4]+.1,E[4],.42)]; P(slide(.5,400,800),S[4]+.35,.15)
P(tok(420),S[5]-.05,.3); hush(S[6]-.05,E[6]+.3,.2); P(slide(.8,420,240),W('HOME',6),.2)
P(ding(),S[7],.2); P(thud(.2,170),W('LEAVES',8)+.1,.4); P(click(),W('LEAVES',8)+.12,.5); P(blub(500),W('NOTE',8),.3); [P(load('drip',.4),t,.6) for t in np.arange(S[9]+.4,E[9],.6)]
P(ding(),S[10],.2); P(lau('af_heart','Hahaha!',1.2),S[11]+.4,.2); P(spl(.8),S[11]+.1,.4); blubs(S[12],E[12],3,.2)
P(boing(300),W('RAINCOAT',13),.2); P(slide(.18,500,900),W('FLOATIES',13)-.3,.2); P(pop(),W('FLOATIES',13)-.1,.4)
P(spl(1.),S[14]+.05,.6); P(whoosh(),S[14]+.15,.3); [P(tok(300+40*i),S[15]+.1+.15*i,.4) for i in range(7)]
P(lau('am_michael','Haha!',1.15),W('TOAST',16)+.2,.25); P(pop(),S[17]-.02,.6); P(boing(420),S[17],.35); P(lau('af_heart','Hahaha!',1.15),S[17]+.7,.2)
P(musicbox([72,None,76,None,79,None,76,None,74,None,72],.2,.42),S[18],.55); hush(S[18]-.1,S[20]-.1,.2)
P(rumble(.9),S[20],.3); P(bell(),S[21]-.05,.6); walk_(S[21]+.1,W('SEA',21)-.2,.2,.13)
hush(W('SEA',21)-.2,E[22]+.4,.1); P(boing(200),W('LEAVE',21),.15); [P(tok(900 if i%2 else 700),S[22]+.05+.32*i,.4) for i in range(3)]
P(wash(2.2),S[23]-.1,.7); blubs(S[23],E[23],6,.35); P(wash(2.),S[24],.5); [P(thud(.18,190),S[24]+.3+.4*i,.35) for i in range(4)]; blubs(S[24],E[24],5,.3)
P(piano([60,64,67,72,71,67,64,62,65,69,74,72,69,65,64,60]),S[25]+.1,.6)
P(alarm(1.),S[26],.12); P(load('hiss',1.6),S[26]+.2,.4); P(slide(1.2,240,900),W('PUMPED',26),.25); P(pop(),E[26]-.05,.6)
P(thud(.2,170),S[27]+.1,.5); P(whoosh(),S[27]+.25,.3); P(spl(1.2),W('BACK',27),.7); P(ding(),W('DOOR',27),.2)
P(wash(2.),S[28],.9); P(whoosh(),S[28]+.3,.4); P(ding(),W('AMAZING',29),.35); P(load('crowd_cheer',1.),W('AMAZING',29),.1); P(slide(.5,500,260),W('STAYED',29)-.1,.2)
P(boing(300),S[30]+.1,.2); P(tok(500),S[30]+.5,.3); P(spl(1.),S[31]-.05,.8); blubs(S[31]+.3,E[31],10,.4)
P(pop(),W('PULLED',31)+.35,1.); P(slide(1.,420,120),W('PULLED',31)+.45,.35)
hush(S[32]-.1,E[32]+.2,.05); blubs(S[32]+.2,E[32]+.2,5,.35); P(rumble(1.2),S[33]-.1,.6); P(spl(1.2),S[33]+.15,.9); P(boing(260),W('RIVER',33),.3)
hush(S[34]-.1,S[40]-.1,.25); P(wash(3.),S[34],.4); P(glint(1300),W('BOTTLE',34),.4); P(tok(600),W('BOTTLE',34)+.4,.3); P(blub(520),S[35]+.1,.6); [P(load('drip',.4),t,.6) for t in np.arange(W('SOAKING',35),E[35]+.3,.4)]
P(whoosh(),S[36]-.05,.35); P(ding(),W('TOWEL',36),.4); P(musicbox([72,76,79,84],.22,.22),S[37],.5)
[P(crunch(.5),t,.3) for t in np.arange(S[38]+.1,E[38],.42)]; prints(S[39]+.2,E[39]+.1,9,.35); P(ding(),S[40]+.1,.25)
hush(S[41]-.1,S[51]-.1,.1); P(musicbox([64,None,67,None,72,None,None,71,None,67,None,None,69,None,72,None,76,None,None,74],.24,.46),S[41],.8)
[P(tok(520+50*i),S[43]+.04+.44*i,.4) for i in range(5)]; blubs(S[44]+.6,E[44],3,.2)
P(tok(260),S[45]+.3,.35); P(tok(230),S[45]+.7,.35); P(spl(.9),S[46]-.05,.6); P(boing(240),W('CHIN',46),.15)
[P(blub(380+80*i),W('THREE',48)-.2+.14*i,.6) for i in range(3)]; [P(blub(620+80*i),W('TWO',48)+.15+.2*i,.6) for i in range(2)]
[P(pop(),S[50]-.1+i*(S[51]-S[50]-.2)/5,.45) for i in range(5)]
P(ding(),S[51],.7); P(load('crowd_cheer',2.2),S[51]+.35,.3); P(thud(.4,70),S[51],.5); [P(spl(.6),S[52]+.1+.45*i,.35) for i in range(4)]; P(musicbox([72,76,79,84,79,84,88],.24,.16),S[51]+.1,.6)
P(rumble(1.6),S[53]-.1,.9); P(spl(1.5),S[53],1.); P(whoosh(),S[53]+.1,.6); P(moo(1.),W('NEXT',54),.4)
P(bell(.5),S[55],.25); [P(crunch(.4),t,.3) for t in np.arange(S[55]+.3,E[55],.24)]; [P(spl(.35),t,.3) for t in np.arange(S[56]+.1,E[56],.4)]
P(musicbox([72,None,76,None,79,None,84],.22,.4),S[57],.5); blubs(S[58],E[58]+.2,9,.45); P(slide(1.1,260,620),W('PUT',59),.3); P(tok(260),W('CUPBOARD',59),.4)
P(ding(),W('HERSELF',60),.3); P(pop(),S[61]+.08,.6); P(boing(260),S[61]+.12,.3); hush(E[61],E[61]+2,.5)
done(); print('ok')
