from snd import *   # every sound has a cause on screen
KT=[W('KNOCKING',0)+.42,W('KNOCKING',0)+.7,E[6]+.12,E[6]+.45,W('KNOCKED',7)+.02,W('KNOCKED',7)+.3,E[7]+.1,E[7]+.42,E[15]+.2,E[15]+.55,E[16]+.2,E[16]+.55,E[17]+.85]
def kn(f=95): u=np.arange(int(.3*SR))/SR; return np.sin(2*np.pi*(f*u-60*u*u))*np.exp(-u*17)+nz(.3,30)*np.exp(-u*45)*.8
def flap():
    x=np.zeros(int(.6*SR))
    for i in range(7): c=click()*(.35+.09*i); k=int(i*.06*SR); x[k:k+c.size]+=c[:x.size-k]
    return x
def wind(T): u=np.arange(int(T*SR))/SR; return nz(T,60)*(.5+.5*np.sin(2*np.pi*.23*u+1))*.25*np.minimum(1,u/.6)*np.minimum(1,(T-u)/.6)
def sob(p=1.): u=np.arange(int(.62*SR))/SR; f=p*(620-190*u/.62+26*np.sin(2*np.pi*7*u)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/.62)**.8*.4+nz(.62,6)*np.sin(np.pi*u/.62)**2*.05
def creak(T,f0=170,f1=330): u=np.arange(int(T*SR))/SR; f=f0+(f1-f0)*u/T; ph=np.cumsum(f)/SR; return np.tanh(3*np.sin(2*np.pi*ph))*(np.sin(2*np.pi*(14+9*u/T)*u)>-.2)*np.sin(np.pi*u/T)**.5*.16
def clink(): u=np.arange(int(.3*SR))/SR; return (np.sin(2*np.pi*2600*u)+.6*np.sin(2*np.pi*3910*u))*np.exp(-u*20)*.35
for i,k in enumerate(KT): P(kn(130 if i in(4,5) else 92),k,[.95,.95,.9,.9,.7,.7,1,1,.8,.8,.8,.8,.42][i])
P(whoosh(),.02,.35); P(boom(),S[1],.35); P(flap(),S[2]-.05,.5); P(ding(),W('OPEN',2),.25)
steps(S[4],S[5]-.2,.17,.22,30); P(slide(.9,300,900),S[5]+.1,.22); P(nz(.5,4)*np.linspace(0,1,int(.5*SR))*.4,W('SMELLED',5),.35); P(pop(),W('HOMEWORK',5)-.05,.4)
P(load('crowd_panic',1.4),W('MISTAKE',8)+.1,.16); steps(S[9],S[9]+1.5,.13,.22,30); P(rumble(1.2),W('SOMETHING',9),.6)
P(alarm(1.3),S[10]+.3,.4); P(creak(1.6,120,240),W('WANTED',10)-.2,.6); P(creak(1.0,140,260),S[11]-.1,.5); P(whoosh(),W('MOVE',11)-.1,.4); steps(W('MOVE',11)+.1,W('MOVE',11)+.5,.12,.6,60)
hush(W('MADE',11)-.3,S[13]-.1,.0); [P(sob(p),E[11]+o,g_) for p,o,g_ in((1.,.1,.55),(1.08,.62,.45),(.96,1.3+S[12]-S[12],.0),)]; P(sob(.97),E[12]+.02,.5); P(sob(1.05),E[12]+.5,.35)
NI=S[13]-.1; hush(NI,S[18]-.05,.35); P(wind(S[20]-NI),NI,.35); steps(S[13]+.1,W('AND',13)-.1,.3,.25,50)
P(ding(),S[18]+.1,.25); hush(S[18]-.05,S[20]-.15,.5)
P(creak(.9,90,150),W('TABLE',20)-.2,.35); P(clink(),W('PLATES',20),.5); P(clink(),W('PLATES',20)+.18,.4)
steps(S[22],W('MIA',22)+.4,.24,.28,50); P(load('crowd_cheer',1.6),W('WHOLE',22),.12)
for i,o in enumerate(np.arange(W('WHOLE',22),S[24]-.2,.43)): P(clink(),o+.1*(i%3),.16+.05*(i%2))
hush(S[24]-.1,S[25]-.1,.0); P(creak(2.2,80,190),S[24]+.35,.75); P(load('crowd_panic',.8),W('INSIDE',24)+.2,.07)
P(pop(),S[25]+.2,.45); P(slide(.35,420,700),S[25]+.35,.2); P(pop(),W('HI',26),.3); steps(W('MOVED',26)+.1,W('MOVED',26)+.9,.18,.25,50)
P(load('crowd_cheer',2.2),W('FROST',27)-.05,.2); P(ding(),W('FROST',27),.3)
hush(W('FREEZE',28)-.05,W('FREEZE',28)+.55,0); P(click(),W('FREEZE',28)+.45,.7); P(slide(.3,600,300),W('FREEZE',28)+.55,.3)
done(); print('ok')
