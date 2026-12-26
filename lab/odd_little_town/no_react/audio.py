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
CH=lambda t0,T,g: P(load('crowd_cheer',T),t0,g)
def say(txt,t0,g=.4): P(lau('af_heart',txt,1.0),t0,g); P(lau('am_michael',txt,1.0),t0+.04,g)
P(slide(2.4,900,260),.15,.16); P(boom(),S[1]+.2,1.0); P(thud(.6,45),S[1]+.2,.9); hush(W('EVERYBODY',1)-.1,E[1]+.2,.02)
P(whoosh(),S[2]+.08,.35); P(ding(),W('COOL',2)-.02,.3)
steps(S[3],W('NOBODY',3)-.2,.1,.35); P(pop(),W('RACE',3),.3); hush(W('NOBODY',3)-.1,E[3]+.2,.02)
steps(S[4],S[4]+.4,.15,.3); P(ding(),S[4]+.45,.5); P(thud(.3,120),S[4]+.45,.6); hush(W('NOBODY',4)-.1,E[4]+.2,.02)
P(cluck(4),S[5]+.15,.5); hush(W('OKAY',5)-.1,E[5]+.2,.02)
P(rumble(1.4),S[7],.2); P(boing(320),W('SHE',7)+.35,.2); P(boing(360),W('SHE',7)+1.0,.2)
P(whoosh(),S[8]+.3,.4); [P(ding(),S[8]+.75+.16*i,.18) for i in range(4)]
P(musicbox([72,76,79,84,None,83,79,None,76,79,None,72],.24,.34),S[9],.8); hush(S[10]-.1,S[15]-.1,.03)
P(slide(.8,500,90),W('OFF',11)-.05,.35); steps(W('SHE',12),E[12],.4,.14)
P(musicbox([67,None,64,None,None,62],.2,.5),S[12],.5); steps(S[14],S[14]+.8,.25,.2)
P(lau('am_puck','Aaaah!',1.25),S[15]-.02,.35); P(boom(),S[15],.6); P(load('pop',.4),S[15]+.1,.4); P(whoosh(),W('BEST',15),.3)
hush(E[15],S[16],.02); [P(tok(420+30*(i%2)),W('CLAPPED',16)-.2+.14*i,.5) for i in range(5)]; P(lau('af_heart','Waaah!',1.2),W('ZOE',16)+.1,.3)
CH(W('EVERYBODY',16)-.1,2.8,.4); P(moo(.45),S[17]+.05,.5); P(rumble(1.2),S[17],.3)
P(musicbox([72,76,79,None,84,83,79,None,76,79,84,None,88],.24,.36),S[18],.6); [P(ding(),S[19]+.7+.15*i,.2) for i in range(2)]
hush(W('NICE',20)-.1,W('BUT',20)-.1,.05); P(boing(420),W('BUT',20)+.35,.3); CH(W('FACE',20),1.6,.2)
done(); print('ok')
