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
P(boing(260),W('COPY',0)-.04,.3); P(boing(340),W('COPY',0)+.06,.35); P(thud(.2,110),W('COPY',0)+.36,.4)
P(whoosh(),S[2]+.06,.35); P(ding(),W('COPY',2)-.02,.3)
P(tok(800),W('NOSE',3),.25); [P(tok(700+40*i),W('EVERYBODY',3)+.04*i,.2) for i in range(6)]
steps(S[4],W('TRIPPED',4)-.05,.12,.3); P(slide(.18,700,300),W('TRIPPED',4)-.05,.2); P(thud(.4,65),W('TRIPPED',4)+.12,.9)
[P(thud(.3,60+8*i),W('EVERYBODY',4)+.12+.045*i,.55) for i in range(7)]
P(slide(.35,600,200),S[5]+.2,.25); P(boom(),S[5]+.57,.9); hush(S[5]+.5,E[5]+.1,.3)
hush(S[6]-.1,W('STOP',7)-.05,.05); P(beat(W('STOP',7)-S[6]),S[6]-.05,.8); P(load('crowd_cheer',2.0),W('BEST',6),.1)
hush(W('STOP',7)-.1,W('AND',7),.02); hush(W('STOP',7,1)-.1,E[7]+.25,.02)
P(lau('af_heart','Stop!',1.1),W('STOP',7,1)+.02,.5); P(lau('am_michael','Stop!',1.1),W('STOP',7,1)+.05,.5)
steps(S[8],W('THEY',8),.1,.35); steps(W('THEY',8),W('I',8,1),.05,.45); P(boing(420),W('HID',8)-.02,.3); [P(boing(360+30*i),W('HID',8,1)-.08+.05*i,.18) for i in range(5)]
hush(S[9]-.1,S[10]-.1,.15); P(beat(1.3),W("WASN'T",9)-.05,.35)
P(ding(),S[10]+.3,.4); hush(S[11]-.1,S[12],.05); P(beat(S[12]-S[11]-.1),S[11]-.05,.7)
steps(W('REALLY',11),S[12]-.3,.17,.3); P(slide(.2,500,250),S[12]-.05,.3); hush(S[12],S[14]-.1,.12); P(load('drip',.5),W('PAINT',12)+.1,.4)
steps(S[14]+1.0,E[14],.24,.35); P(click(),W('SHADES',14),.4)
hush(S[15]-.1,W('DANCED',18)-.1,.05); P(musicbox([67,None,72,None,71,None,67,None,None,64,None,67,None,None,72,None,71,None,67,None,None,69],.24,.44),S[15],.75)
P(boing(240),S[18]-.05,.35); P(boing(330),W('EVEN',18),.3); P(lau('am_michael','Haha!',1.15),W('WORSE',18),.3)
hush(S[18],E[21]+.2,.05); P(beat(E[21]-W('EVEN',18)+.1),W('EVEN',18)-.05,.75)
steps(S[19],W('SO',19),.1,.3); P(load('crowd_cheer',2.4),W('SO',19)-.05,.2); P(boing(200),W('NOBODY',20),.3); P(cluck(3),W('NOBODY',20)+.2,.3); P(lau('am_michael','Hahaha!',1.15),W('LEO',21),.35)
P(beat(.9),W('DANCE',22),.4); hush(S[23]-.1,E[23]+1.4,.05); [P(tok(600+70*i),W('ME',23)+.6+.14*i+(.1 if i else 0),.4) for i in range(4)]
done(); print('ok')
