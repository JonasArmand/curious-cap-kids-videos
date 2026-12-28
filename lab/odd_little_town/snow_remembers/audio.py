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
prints(.15,E[0],9,.35); P(boing(220),S[1]+.5,.2); prints(S[2]+.2,E[2],9,.28)
walk_(S[3],E[3],.22,.12); P(bark(),W('TREE',3),.3); prints(S[4],W('BACK',4),4,.25); prints(W('BACK',4),E[4],6,.25); P(pop(),W('BAKERY',4,1),.35); prints(S[5],W('STOP',5),4,.25); P(boing(300),W('STOP',5),.25); prints(W('RUN',5),E[5],6,.3)
P(boing(260),W('STEP',6),.2); walk_(S[7],E[7],.3,.13); P(slide(.5,300,620),W('FEET',7),.2)
hush(S[8]-.1,E[12]+.3,.35); P(wind(4),S[8],.2); limp(S[9]+.3,E[9],.4); limp(S[10],W('STOP',10),.45); limp(S[11]+.2,E[11],.35); P(click(),S[12]+.12,.4)
P(ding(),S[13],.2); P(crunch(),W('SNOW',14)-.1,.4); [P(pop(),S[15]+.1+.2*i,.2) for i in range(3)]; prints(S[16],E[16],6,.18)
limp(S[17],E[17],.25); P(lau('am_michael','Haha!',1.15),W('GHOST',17)+.25,.25); P(lau('af_heart','Ooooh!',1.15),S[18]+.1,.25)
P(musicbox([72,None,76,None,79,None,76,None,74,None,72],.2,.42),S[19],.55); hush(S[19]-.1,S[21]-.1,.2)
P(wind(5),S[21],.4); P(wind(4),S[22]-.2,.8); walk_(S[22],E[22],.2,.45)
hush(S[23]-.1,S[25]-.1,.05); [P(ring(.55),S[23]+.05+.9*i,.45) for i in range(3)]; P(tok(420),S[24]-.05,.4); P(thud(.4,70),S[24],.5)
P(wind(5),S[25],.7); P(wind(5),S[27],.6)
walk_(S[25],E[25],.3,.17); P(rumble(1.4),S[26],.5); P(slide(.8,180,240),S[26]+.2,.25); P(click(),S[27]+.05,.35); P(boing(300),W('COOL',27),.22); walk_(S[28],E[28],.22,.12); P(bark(),W('TREE',28)-.1,.3); walk_(S[29],E[29],.35,.4); P(slide(.7,700,300),W('GONE',29),.15)
hush(S[30]-.1,S[39]-.1,.1); P(wind(6),S[30],.45); prints(S[31]+.1,E[31],4,.35); prints(S[32],E[32],8,.35); limp(S[33],E[33],.6); P(thud(.3,80),S[34],.6); walk_(S[35],E[35],.22,.24); limp(S[35],E[35],.25)
P(musicbox([67,None,72,None,71,None,67,None,64,None,None,67],.24,.44),S[36],.8); P(crunch(),S[37]+.1,.4); prints(S[38],E[38],10,.4)
P(ding(),S[39]+.6,.2); P(crunch(1.3),W('FIRST',40)+.05,.9); P(glint(900),W('FIRST',40)+.08,.6); walk_(S[41],E[41],.45,.22); walk_(S[42],E[43],.45,.2); P(bark(),S[42]+.2,.2); P(wind(6),S[41],.45); walk_(S[44],E[44],.45,.31)
hush(S[45]-.1,S[52]-.1,.1); P(musicbox([72,None,76,None,79,None,84,None,None,83,None,79],.24,.42),S[45],.8); P(ding(),S[47]+.1,.2); P(ding(),W('TWO',47),.2)
P(musicbox([64,None,67,None,72,None,None,71,None,67,None,None,69,None,72,None,76],.24,.46),S[49],.8); [P(thud(.16,170),E[51]+.0+.18*i,.0) for i in range(1)]
walk_(S[52],E[52],.4,.33); P(slide(.8,300,700),S[53]-.05,.4); P(whoosh(),S[53]+.2,.5); P(thud(.45,70),S[54]-.02,1.); P(crunch(1.4),S[54]+.02,1.); P(load('crowd_cheer',1.4),S[54]+.25,.12)
P(musicbox([72,76,79,None,84,None,83,79,None,76,None,79,84],.22,.36),S[55],.6); prints(W('FIRST',55),E[55],8,.25); prints(S[56],W('SIDE',56),10,.25); walk_(W('SIDE',56),E[56],.35,.31)
[P(thud(.2,170),S[57]-.08+.37*i,.7) for i in range(2)]; P(click(),S[57]+.8,.35); prints(S[58],E[58],5,.2); P(pop(),W('BAKERY',58),.3); prints(S[59],S[59]+.5,5,.3); P(boing(300),S[59]+.1,.22); hush(E[59],E[59]+2,.5)
done(); print('ok')
