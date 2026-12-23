from snd import *
def flap():
    x=np.zeros(int(.6*SR))
    for i in range(7): c=click()*(.35+.09*i); k=int(i*.06*SR); x[k:k+c.size]+=c[:x.size-k]
    return x
def boing(a=180,b=420,T=.45): u=np.arange(int(T*SR))/SR; f=a+(b-a)*np.minimum(1,u/.12)+40*np.sin(2*np.pi*13*u)*np.exp(-u*6); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-u*6)*.5
def deflate(): return slide(.8,420,110)
def bark(): u=np.arange(int(.16*SR))/SR; return np.tanh(3*np.sin(2*np.pi*(330-500*u)*u)+nz(.16,6)*1.2)*np.exp(-u*18)*.5
def wind(T): u=np.arange(int(T*SR))/SR; return nz(T,60)*(.5+.5*np.sin(2*np.pi*.23*u+1))*.25*np.minimum(1,u/.6)*np.minimum(1,(T-u)/.6)
def kn(f=120): u=np.arange(int(.25*SR))/SR; return np.sin(2*np.pi*(f*u-60*u*u))*np.exp(-u*19)+nz(.25,20)*np.exp(-u*50)*.8
def chord(T=2.6): u=np.arange(int(T*SR))/SR; return sum(np.sin(2*np.pi*f*u+i)*np.exp(-u*(.7+.12*i)) for i,f in enumerate((261.6,329.6,392,523.3,659.3,784,1046.5)))*np.minimum(1,u/.02)*.12
def sob(p=1.): u=np.arange(int(.5*SR))/SR; f=p*(560-150*u/.5+26*np.sin(2*np.pi*7*u)); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*u/.5)**.8*.35
for i,o in enumerate((.1,.5,.95,1.4,1.9)): P(boing(170+40*(i%3),380+60*(i%2)),o,.3)
P(flap(),W('YOUR',1)-.02,.7); P(ding(),W('YOUR',1)+.4,.3); P(load('crowd_cheer',1.1),S[2],.14)
P(bark(),S[3]+.5,.5); P(bark(),W('DOGS',3)+.25,.6); P(deflate(),W('HIS',3)-.05,.6)
P(boing(140,300),W('HER',4)-.02,.8); P(boom(),W('NO',4)-.03,.45); P(pop(),S[5]+.2,.4); P(boing(260,620),W('HEART',5)-.12,.7); P(ding(),W('HEART',5),.3)
P(load('crowd_cheer',1.3),S[6]-.05,.2); hush(W('UNTIL',6)-.05,W('WHY',6)-.05,.25); hush(S[7]+.9,S[8]-.1,0)
hush(S[8]-.1,S[13],.5); P(deflate(),S[10]+.1,.55); hush(S[11]-.1,S[12]-.1,.0); P(wind(3.4),S[11]-.1,.25); steps(W('AND',12)-.05,W('AND',12)+1.5,.33,.28,50)
R0=S[14]-.1; hush(R0,S[18]+.7,.4); P(wind(S[19]-R0),R0,.35)
X_=W('OFF',18)+.3; hush(X_-.55,X_+.12,0); P(click(),X_-.2,.5); P(boom(),X_+.15,1.0); P(whoosh(),X_+.1,1.0); P(chord(),X_+.18,.85); P(rumble(1.6),X_+.15,.6); [P(boing(200+70*i,520+90*i),X_+.35+.17*i,.3) for i in range(6)]
steps(S[19],S[20]-.1,.24,.22,50); P(load('crowd_panic',1.0),S[19]+.5,.08); P(boing(250,600),W('HAPPY',20),.35); P(deflate(),W('SAD',20),.35); P(boing(90,200),W('ANGRY',20),.6); P(slide(.5,500,1100),W('SCARED',20),.3)
[P(kn(),S[21]-.1+o,.9) for o in(.3,.55,.8)]; P(sob(),W('CRY',22),.35); P(sob(1.1),W('CRY',22)+.4,.3); P(lau('am_michael','ha ha ha',1.12),W('LAUGH',22)+.1,.35)
hush(W('TWO',23)-.03,S[24]-.15,.0); P(deflate(),W('TWO',23)+.1,.6)
P(boing(300,700),E[24]+.35,.6); P(lau('am_michael','ha ha',1.12),E[24]+.6,.3)
done(); print('ok')
