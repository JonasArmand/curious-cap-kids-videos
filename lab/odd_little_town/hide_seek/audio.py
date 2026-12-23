from snd import *
def flap():
    x=np.zeros(int(.6*SR))
    for i in range(7): c=click()*(.35+.09*i); k=int(i*.06*SR); x[k:k+c.size]+=c[:x.size-k]
    return x
def wind(T): u=np.arange(int(T*SR))/SR; return nz(T,60)*(.5+.5*np.sin(2*np.pi*.23*u+1))*.25*np.minimum(1,u/.6)*np.minimum(1,(T-u)/.6)
def stomp_(): u=np.arange(int(.7*SR))/SR; return np.sin(2*np.pi*(58*u-18*u*u))*np.exp(-u*6)+nz(.7,60)*np.exp(-u*12)*.7
def heart(): u=np.arange(int(.5*SR))/SR; f=lambda d: np.where(u>d,np.sin(2*np.pi*52*(u-d))*np.exp(-(u-d).clip(0)*16),0); return f(0)+.7*f(.17)
def musicbox(notes,g0=.28,dt=.3):
    N_=int((len(notes)*dt+1.4)*SR); x=np.zeros(N_)
    for i,n in enumerate(notes):
        if n is None: continue
        f=440*2**((n-69)/12); u=np.arange(int(1.3*SR))/SR; y=(np.sin(2*np.pi*f*u)+.35*np.sin(2*np.pi*3.01*f*u)*np.exp(-u*5))*np.exp(-u*3.4); k=int(i*dt*SR); x[k:k+y.size]+=y[:N_-k]
    return x*g0
def mutter(p): return lau('af_heart','mm mm mm',p,1.0)
P(whoosh(),.03,.3); P(flap(),S[1]+.05,.7); P(ding(),W('HIDE',1),.3); steps(W('SO',1)-.05,W('SO',1)+.8,.07,.4,30); P(whoosh(),W('SO',1),.7); P(load('pop',.3),W('THREE',1)+.2,.3)
P(pop(),W('BREAD',2)-.05,.4); P(boom(),W('FEET',3)-.03,.45); P(click(),W('HE',4)-.05,.5); [P(click()*.5,W('TEETH',4)+.07*i,.5) for i in range(6)]; P(slide(.4,500,250),W('TWO',5),.3); P(rumble(1.2),W('SHOOK',6)-.15,.8)
D0=S[8]-.1; hush(W('THEN',8)+.3,S[11]-.1,0); P(wind(S[13]-D0),D0,.4)
[P(stomp_(),W('STEP',9,i)-.02,1.0) for i in range(3)]; [P(stomp_(),S[10]+.35+.8*i,.45) for i in range(3)]
steps(S[11],W('THERE',11)-.1,.13,.35,30); P(pop(),W('THERE',11)-.05,.4); hush(S[12]-.1,S[21]-.1,0)
[P(heart(),S[12]+.4+.75*i,.7) for i in range(int((S[14]-S[12]-.4)/.75))]; P(stomp_(),S[13]-.15,.8)
P(mutter(1.25),W('COUNTING',14)-.55,.3)
P(pop(),W('IN',16),.35); P(slide(.35,300,500),W('IN',16)+.1,.2)
MB=S[17]-.15; P(musicbox([72,76,79,84,79,76,77,81,84,81,77,74,76,79,None,72,76,79,84,79,76,77,74,72]),MB,.75); steps(W('HIDE',17),W('HIDE',17)+1.0,.1,.18,30)
P(wind(S[21]-S[19]),S[19]-.1,.35); P(musicbox([72,None,71,None,67],.2,.45),W('FOR',20)-.1,.6)
P(ding(),W('MILLION',21),.35); hush(S[21]-.1,S[23],0); P(wind(S[23]-S[22]),S[22]-.05,.35)
P(lau('am_puck','Achoo!',1.05),W('SNEEZED',23)-.03,.7); hush(S[23],S[24]-.1,0); P(whoosh(),S[24],.4); P(ding(),W('FOUND',24),.5); P(lau('af_heart','ha ha ha ha',1.22),S[25]+.15,.4); P(musicbox([72,76,79,84],.25,.16),W('SIX',25)-.35,.6)
P(pop(),S[26]+.1,.5); P(lau('am_michael','ahem',1.0),S[26]+.1,.35); P(pop(),W('MIA',26),.4); [P(stomp_(),W('THE',26)+.15+.4*i,.5) for i in range(3)]
P(load('crowd_cheer',2.4),S[27]-.05,.2); [P(slide(.18,400+60*i,600+60*i),S[28]+.3+.22*i,.12) for i in range(5)]; P(pop(),E[28]+.5,.5); P(ding(),E[28]+.6,.25)
done(); print('ok')
