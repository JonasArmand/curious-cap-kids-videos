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
def buzz(T,a=.5): return nz(T,5)*(.6+.4*np.sign(np.sin(2*np.pi*13*np.arange(int(T*SR))/SR)))*a
P(ding(),.15,.3); [P(pop(),S[1]+.1+.25*i,.2) for i in range(3)]; hush(W('MINE',1)-.1,E[1]+.2,.05); P(buzz(.9),W('EMPTY',1)-.2,.3)
P(ding(),S[2]+.3,.45); [P(tok(700+60*i),W('NINE',3)+.07*i,.2) for i in range(6)]; [P(click(),W('MAX',3)+.05*i,.25) for i in range(11)]; P(load('crowd_cheer',1.4),W('ELEVEN',3),.2)
P(boing(300),S[4]+.2,.3); hush(W('IT',5)-.1,E[5]+.4,.05); P(buzz(1.0),W('NO',5)-.1,.4)
steps(S[6],E[6]+.3,.4,.2); [P(thud(.25,130),S[7]-.1+.166+.476*i,.5) for i in range(3)]; [P(click(),W('OFF',7)+.3*i,.4) for i in range(3)]; P(buzz(.5),W('ON',7),.25)
hush(S[8]-.1,S[17]-.1,.05); P(load('crowd_cheer',2.2),S[9]-.05,.25); P(musicbox([72,None,76,None,79],.22,.4),W('AND',9,1),.6); P(ding(),S[10]+.05,.25)
P(boing(400),S[12]+.02,.2); P(load('rain_light',3.0),S[13]-.05,.45); P(musicbox([67,None,72,None,76,None,74],.22,.42),W('SOMEBODY',13),.6)
P(musicbox([72,76,79,None,84,None,83,79,None,76,None,79,None,72],.22,.42),S[15],.75)
P(ding(),W('PLING',17)-.02,.7); P(ding(),W('PLING',17)+.12,.4); hush(S[18]-.1,S[18]+.8,.1); P(musicbox([76,79,84,None,88,None,86,84,None,79,84],.26,.34),W('THANK',18)-.1,.9)
P(load('crowd_cheer',2.2),W('FROM',18),.2); hush(W('HIT',20)-.1,E[20]+1.2,.1); P(thud(.3,120),W('HIT',20),.7); P(buzz(.3),W('HIT',20)+.1,.4); P(boing(260),W('HIT',20)+.15,.35)
done(); print('ok')
