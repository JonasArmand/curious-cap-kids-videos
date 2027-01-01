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
_h,_r=sf.read('viral.wav'); _h=resample_poly(_h,SR,_r) if _r!=SR else _h; _h=_h/np.abs(_h).max()
_U=[_h[int(a*SR):int(b*SR)]*np.minimum(1,np.minimum(np.arange(int(b*SR)-int(a*SR)),np.arange(int(b*SR)-int(a*SR))[::-1])/(.004*SR)) for a,b in((.0,.235),(.235,.43),(.43,.635))]; _n=[0]
def huss_(f=1.,T=.34): _n[0]+=1; return _U[_n[0]%3]*.8     # one viral huss, the next of the three every time
def crunch(f=1.): u=np.arange(int(.1*SR))/SR; return (np.sin(2*np.pi*130*u)*np.exp(-u*55)*.9+nz(.1,7)*np.exp(-u*75)*.5)*f      # a shoe on cobbles
def lon(t,g=.35): P(tok(1900),t,g*.5); P(glint(1320),t+.02,g); P(glint(1980),t+.07,g*.6)   # a lamp goes on
def loff(t,g=.4): P(tok(700),t,g); P(slide(.28,420,160),t+.02,g*.35)                      # and off
def jog(a,b,g=.3,gap=.27,br=.22):
    walk_(a,b,g,gap)
    for t in np.arange(a+.1,b-.15,gap*2): P(huss_(),t,br)
# 0-4 the rule
w_=W('LAMPS',0); [lon(w_-.35+.11*i,.28) for i in range(2,6)]; jog(0,E[0],.22,.24,.12); lon(W('HUSS',0),.3)
jog(S[1],E[1],.35,.42,.28); [(P(crunch(),W('HUSS',2,i)+.02,.5),lon(W('HUSS',2,i),.12) if i%3==0 else 0) for i in range(9)]
jog(S[3],E[3],.25,.21,.14); P(bark(),W('WHEN',3)+.25,.25); lon(W('WHEN',3)+.35,.35)
walk_(S[4],E[4],.25,.24); P(huss_(),W('ONE',4,1)-.3,.4); lon(W('ONE',4,1)-.1,.6); P(pop(),W('ONE',4,1)-.1,.4)
# 5-8 the promise
P(load('crowd_cheer',2.0),S[5],.12); [P(boom(),S[5]+.3+.55*i,.3) for i in range(4)]; P(ding(),W('PROMISED',5),.3)
jog(S[6],W('NINE',6),.35,.18,.25); [P(huss_(.6,.5),W('NINE',6)+.3*i,.3) for i in range(3)]; P(musicbox([67,71,74,79,83],.24,.12),W('THEN',6),.6)
P(thud(.3,80),W('SOFA',6)-.05,.8); P(boing(200),W('SOFA',6),.45); loff(W('SOFA',6)+.5,.5)
jog(S[7],W('SHE',7)-.1,.35,.17,.25); [P(tok(420),W('SHE',7)+.25*i,.25) for i in range(6)]; loff(W('SHE',7)+.35,.45)
walk_(S[8],W('BY',8)-.1,.35,.15); P(bark(),S[8]+.25,.4); P(huss_(1.4,.5),W('ONCE',8),.55); lon(W('ONCE',8)+.2,.5); P(boing(260),W('BY',8),.35)
# 9-10 dark, and a party
w_=W('WENT',9)-.1; loff(W('THIRD',9),.45); loff(W('THIRD',9)-.2,.35); [loff(w_+.13*i,.5) for i in range(5)]; hush(w_+.5,S[10],.15); P(wind(1.2),E[9]-.4,.3)
[P(tok(330),S[10]+.25+.3*i,.2) for i in range(2)]; [P(crunch(.6),W('THEY',10)+.1+.16*i,.35) for i in range(5)]; P(beat(2.0),W('AND',10),.3); P(load('crowd_cheer',1.6),W('PARTY',10)-.1,.14)
# 11-17 Bo goes out
[P(rustle(.16),S[11]+.1+.2*i,.5) for i in range(5)]; jog(S[12],E[12],.35,.46,.25); P(blub(260),W('AND',12)+.2,.3); P(blub(330),W('NOT',12)+.25,.3)
jog(S[13],E[13],.25,.44,.25); [P(tok(900),S[13]+.15+.28*i,.16) for i in range(9)]; P(ding(),W('WALKING',13),.3)
jog(S[14],W('LIT',14),.25,.44,.3); lon(W('ONE',14)-.1,.55); P(lau('af_heart','Hahaha!',1.1),S[15]+.05,.14); P(huss_(1.3),W('ALMOST',15)-.1,.5); lon(W('ALMOST',15)+.12,.3); loff(W('ALMOST',15)+.6,.4); P(thud(.1,200),W('ALMOST',15)+.45,.4)
P(tok(500),W('WHY',16),.25); hush(S[17]-.1,E[17]+.1,.3); P(musicbox([72,71,67],.2,.4),S[17]+.2,.45)
# 18-23 he runs, he falls
jog(S[18],E[18],.45,.22,.3); [P(crunch(),W('HUSS',19,i)+.02,.5) for i in range(6)]
P(wind(E[21]-S[20]),S[20]-.1,.35); w_=W('FELL',20); P(slide(.25,420,160),w_-.25,.2); P(thud(.3,70),w_,1.); P(crunch(1.3),w_+.06,.8); hush(w_,S[24],.0)
P(huss_(.5,.6),W('NO',21),.3); P(huss_(.4,.5),E[21]-.1,.18); [P(tok(1500),S[22]+.15+.13*i,.14) for i in range(6)]; loff(W('WENT',22)+.15,.7); P(wind(E[24]-S[23]),S[23]-.1,.28)
# 24-28 they come
P(rustle(.2),S[24]+.5,.25); hush(S[24],S[25],.0); w_=S[25]; lon(w_+.15,.5); walk_(w_,S[26],.2,.22)
jog(S[26],S[27],.4,.22,.3); [P(blub(500+80*(i%2),.08),W('IN',26)+.05+.22*i,.4) for i in range(4)]
jog(S[27],W('THEN',27,1),.4,.19,.3); lon(S[27]+.1); jog(W('THEN',27,1),W('THEN',27,2),.4,.18,.3); lon(W('THEN',27,1)+.1); P(bark(),W('TEACHER',27)+.2,.3); jog(W('THEN',27,2),E[27],.6,.12,.4); [lon(W('WHOLE',27)+.1*i,.25) for i in range(5)]
[P(thud(.2,70),W('HUSS',28,i),.35+.05*i) for i in range(9)]
# 29-32 the light, the window
[lon(S[29]+.13*i,.4) for i in range(12)]; P(whoosh(),W('THE',29)-.1,.5); [lon(W('THE',29)+.08*i,.4) for i in range(8)]; P(load('crowd_cheer',2.0),W('THE',29),.14); P(musicbox([60,64,67,72,76,79],.24,.12),W('THE',29),.5)
hush(S[30],E[32]+.2,.25); P(musicbox([72,None,76,None,74,None,71,None,72],.22,.42),W('THE',30)-.1,.6); P(creak(.5),W('IN',31),.15); P(musicbox([67,71,74,79],.22,.25),S[32]+.3,.6); lon(S[32]+.4,.35); P(snorepuff(),W('NEEDED',32),.25)
# 33-35 now
P(ding(),S[33],.35); jog(W('AND',33),E[33],.25,.4,.2); jog(S[34],W('HE',34),.35,.27,.28); w_=W('HE',34); P(rumble(E[34]-w_),w_,.3); P(creak(.6),w_+.1,.25); [P(huss_(.8),w_+.2+.5*i,.3) for i in range(3)]
jog(S[35],W('SHE',35),.3,.27,.25); [P(tok(900),S[35]+.1+.26*i,.16) for i in range(7)]; w_=W('WHOLE',35)-.1; [lon(w_+.05*i,.4) for i in range(8)]; P(boom(),w_,.45); P(musicbox([60,67,72,76,79,84],.26,.07),w_,.6)
w_=E[35]+.2; hush(w_,w_+1.5,.25); [P(tok(950),w_+.45+.16*i,.22) for i in range(5)]; P(huss_(.8,.6),w_+.55,.5); lon(w_+.95,.35)
done(); print('ok')
