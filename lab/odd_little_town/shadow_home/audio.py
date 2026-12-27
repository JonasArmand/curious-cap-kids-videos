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
def buzz_(): return nz(.12,5)*.5
def wind(T): u=np.arange(int(T*SR))/SR; return nz(T,60)*(.5+.5*np.sin(2*np.pi*.23*u+1))*.25*np.minimum(1,u/.4)*np.minimum(1,(T-u)/.4)
def slam(): return np.pad(thud(.5,75)*1.1,(0,int(.1*SR)))+np.pad(nz(.12,3)*np.exp(-np.arange(int(.12*SR))/SR*45)*.6,(0,int(.6*SR)-int(.12*SR)))
def lock(): x=np.zeros(int(.22*SR)); a=tok(1500); b=thud(.12,240); x[:a.size]+=a; k=int(.05*SR); x[k:k+b.size]+=b*.8; return x
def sob(p=1.): return slide(.28,520*p,360*p)
P(slide(.9,300,520),.2,.14); steps(W('WITH',0),E[0]+.2,.1,.3); P(whoosh(),W('WITH',0),.3)
[P(tok(300+40*(i%2)),S[1]+.14*i,.35) for i in range(13)]; P(rumble(1.5),S[2],.35); P(ding(),W('BUS',2)-.1,.25); steps(S[3],E[3],.36,.25); P(ding(),W('COOL',3)-.1,.3)
steps(S[5],E[5],.1,.3); P(slam(),W('FIRST',6)+.1,.8); P(lock(),W('LOCKS',6),.6); [P(thud(.2,140),W('DOOR',6)-.1+.2*i,.45) for i in range(3)]
hush(S[7]-.1,E[9]+.2,.35); [P(lock(),W('LOCKS',8)+.05+.24*i,.55) for i in range(3)]; P(whoosh(),W('HIDES',8)-.05,.35); P(boing(220),W('BED',8),.25)
P(slide(.7,240,130),S[12]+.6,.2); P(boing(420),W('SNAILS',13),.18); P(snorepuff(),W('ASLEEP',13),.4); P(snorepuff(),W('STAIRS',13)+.1,.35); steps(W('LEFT',14),W('AND',14),.3,.18); P(ding(),W('THURSDAY',14),.25)
P(lau('am_michael','Haha!',1.15),W('SNAIL',15)+.05,.25); P(lau('af_heart','Snail!',1.15),W('SNAIL',16)+.15,.22)
P(musicbox([72,None,76,None,79,None,76,None,74,None,72],.2,.42),S[17],.55); P(click(),W('LAMP',18)+.05,.3); hush(S[17]-.1,S[20]-.1,.2)
P(wind(4),S[20]-.05,.3); P(boom(),S[20]-.05,.35); P(load('crowd_cheer',2.6),S[21]+.3,.12); [P(tok(1000),S[22]+.1+.5*i,.3) for i in range(5)]; [P(buzz_(),W('POWER',22)+.18*i,.25) for i in range(3)] if 'buzz_' in globals() else None
P(slide(.7,420,60),W('OUT',22)-.05,.4); P(thud(.5,60),S[23],.9); hush(S[23]-.05,S[25]-.05,0); P(wind(2.6),S[23]+.1,.35)
steps(S[25]-.05,S[27]-.05,.035,.45); P(rumble(4),S[25]-.05,.8); [P(slam(),S[i]-.02,1.0) for i in(27,28,29)]; hush(S[27]-.05,S[30]-.1,.05); [P(thud(.18,130+10*(i%3)),S[30]+.13*i,.35) for i in range(11)]
[P(tok(620+60*(i%3)),S[31]+.2*i,.3) for i in range(6)]; P(whoosh(),W('CLOSED',32),.4); P(boing(200),W('CARE',33),.3); steps(S[34],W('LOST',34),.085,.4); P(boing(340),W('LOST',34)+.1,.3); [P(thud(.2,120),W('SHOES',34)+.18*i,.35) for i in range(2)]; steps(S[35],W('BEAT',35),.08,.35); P(slam(),W('BEAT',35)+.15,.8)
hush(S[36]-.1,S[39]-.1,.2); P(slide(.5,200,320),S[36],.2); P(snorepuff(),S[38]+.05,.45); steps(S[39],E[39],.07,.4); P(load('crowd_panic',2.6),S[40],.14); P(load('splash',.8),W('SOUP',41)-.05,.45); P(boing(180),W('SOUP',41)+.1,.3)
hush(S[42]-.1,S[63]-.2,.05); P(wind(5),S[42],.2); [P(sob(1-.05*i),W('SOMETHING',42)+.3+.55*i,.14) for i in range(2)]; [P(sob(1-.04*(i%3)),S[43]+.5+.62*i,.22) for i in range(6)]
P(musicbox([67,None,72,None,71,None,67,None,64,None,None,67,None,None,65],.22,.46),S[44],.75); P(slide(.9,500,120),S[46]-.05,.2)
P(musicbox([64,None,67,None,72,None,None,71,None,67,None,None,69,None,72],.24,.44),S[47],.8); P(click(),S[50]+.1,.3); P(wind(4),S[50],.35); steps(W('AND',50),E[50],.33,.28)
[P(thud(.2,170),W('KNOCKED',51)-.05+.2*i,.8) for i in range(3)]; [P(thud(.2,170),W('KNOCKED',53)-.05+.2*i,.8) for i in range(3)]; P(ding(),W('LIGHT',54),.25)
[P(lock(),S[i]-.02,.9) for i in(55,56,57)]; P(slide(.8,160,240),S[58]-.3,.22); P(musicbox([72,None,76,None,79,None,84,None,None,83,None,79,None,None,76,None,79,None,84],.26,.42),S[58],.85); P(tok(1200),W('HAND',61)-.05,.3)
steps(S[62],E[62],.3,.25); [P(lock(),S[62]+.5+.42*i,.3) for i in range(7)]; [P(ding(),S[63]+.2+.3*i,.16) for i in range(6)]; P(musicbox([72,76,79,None,84,None,83,79,None,76,None,79,84],.22,.36),S[63],.6)
P(lau('am_michael','Haha!',1.15),W('DOOR',64),.25); steps(S[65],E[65],.33,.2); hush(S[66]-.1,S[67]-.1,.1); steps(S[67],E[67],.42,.16); P(boing(300),S[68]+.1,.18); hush(E[68],E[68]+2,.4)
done(); print('ok')
