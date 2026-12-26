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
def wind(T): u=np.arange(int(T*SR))/SR; return nz(T,60)*(.5+.5*np.sin(2*np.pi*.23*u+1))*.2*np.minimum(1,u/.4)*np.minimum(1,(T-u)/.4)
P(rumble(1.0),0,.3); P(boing(180),W('LISTEN',0)-.1,.35); P(boom(),S[1]+.24,1.0); P(thud(.5,50),S[1]+.24,.8)
hush(W('NOTHING',2)-.1,E[2]+.2,.05); P(pop(),W('NOTHING',2)+.05,.3)
P(lau('am_michael','Hello!',1.1),S[3]+.35,.45); hush(W('NOTHING',3)-.1,E[3]+.2,.05)
P(alarm(1.6),S[4],.35); hush(W('HE',4)-.1,E[4]+.2,.15)
P(slide(.8,900,1800),S[5]-.05,.3); P(load('pop',.4),W('THAT',5)+.02,.5); P(load('pop',.4),W('THAT',5)+.4,.5)
P(load('crowd_panic',2.2),S[7],.25); P(slide(1.0,400,120),W('AND',7,1),.35); P(boing(140),W('FLATTER',8)-.05,.35)
hush(S[9]-.1,S[18]-.1,.05); P(wind(S[14]-S[9]),S[9]-.05,.4); steps(W('SO',9),E[9],.3,.2)
P(slide(1.1,200,520),W('AND',10)+.05,.22); P(musicbox([67,None,72,None,76,None,79],.2,.4),S[11],.5); P(ding(),S[12]+.2,.25)
P(tok(1400),W('HE',13,1)+.35,.3); P(load('crowd_panic',1.6),S[14],.12); P(wind(S[18]-S[15]+.2),S[15],.35)
P(rumble(1.0),S[16],.3); P(musicbox([72,None,76,None,79,None,84,None,83,None,79,None,76],.24,.42),S[17],.8); P(thud(.3,90),W('ONE',17)+.35,.35)
steps(S[18],W('EVEN',18),.24,.15); P(rumble(1.2),W('EVEN',18),.15); P(boing(160),S[19]+.1,.25)
hush(W('REALLY',20)-.1,E[20]+1.4,.1); P(tok(1200),E[20]+.7,.3)
done(); print('ok')
