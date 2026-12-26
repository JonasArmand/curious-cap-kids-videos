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
[P(load('pop',.3),.3+.5*i,.12) for i in range(4)]; P(whoosh(),.05,.25); P(boing(200),W('RIGHT',1),.25)
steps(S[2],W('IT',2)-.1,.14,.3); P(thud(.3,100),W('CLOSED',2)-.1,.5); P(ding(),W('AT',3),.35); [P(tok(900),S[3]+.4+.35*i,.2) for i in range(3)]
P(lau('af_heart','La la laaa!',1.0),W('SAYS',4),.3); P(cluck(2),W('JUST',4)+.1,.15); P(whoosh(),S[5]+.1,.35); P(slide(.6,600,200),W('GAVE',5),.2)
hush(S[6]-.1,S[13]-.1,.05); P(musicbox([72,None,76,None,79,None,76,None,72,None,74],.22,.44),S[7],.55)
[P(tok(1000),W('COUNTING',9)-.1+.42*i,.2) for i in range(3)]; P(musicbox([67,None,64,None,None,62,None,None,60],.22,.5),S[11]+.4,.7)
P(rumble(1.8),S[12],.45); P(load('hiss',.8),S[12]+1.0,.2); P(rumble(1.8),W('AND',12)+.2,.3)
steps(S[13],W('AND',13),.1,.4); [P(tok(620+60*(i%3)),W('AND',13)+.19*i,.35) for i in range(6)]; [P(load('drip',.4),S[14]+.2+.35*i,.3) for i in range(2)]; P(whoosh(),W('YESTERDAY',14)-.1,.35); P(ding(),W('YESTERDAY',14)+.1,.35)
steps(S[16],W('THE',16),.17,.3); [P(thud(.2,130),W('THE',16)+.15*i,.25) for i in range(5)]; P(pop(),W('SOUP',17),.3)
hush(S[18]-.1,S[19]-.1,.1); P(rumble(2.0),S[18],.5); P(load('hiss',.8),W('ONE',18)-.2,.25)
P(musicbox([72,76,79,None,84,None,83,79,None,76,79,84,None,88],.26,.4),S[19]-.1,.9); steps(S[19]+.1,S[19]+.9,.22,.2); P(load('crowd_cheer',2.4),W('I',19)+1.2,.25)
done(); print('ok')
