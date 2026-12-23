from snd import *   # every sound has a cause on screen
def tick(f=2400): u=np.arange(int(.05*SR))/SR; return np.sin(2*np.pi*f*u)*np.exp(-u*110)*.6
def crack():
    n=int(.55*SR); u=np.arange(n)/SR; x=nz(.55,3)*np.exp(-u*9)*.5
    for t0,f in((0,2900),(.05,3700),(.11,2300),(.19,4300)): i=int(t0*SR); k=u[:n-i]; x[i:]+=np.sin(2*np.pi*f*k)*np.exp(-k*16)*.35
    return x
def flap(): # split-flap sign turning over
    x=np.zeros(int(.6*SR)); 
    for i in range(7): c=click()*(.35+.09*i); k=int(i*.06*SR); x[k:k+c.size]+=c[:x.size-k]
    return x
def thump(): u=np.arange(int(.14*SR))/SR; return np.sin(2*np.pi*(120-280*u)*u)*np.exp(-u*30)
def snore(T=1.2): u=np.arange(int(T*SR))/SR; return (nz(T,90)*.7+.35*np.sin(2*np.pi*(70+18*np.sin(np.pi*u/T))*u))*np.sin(np.pi*u/T)**1.3*(.6+.4*np.sign(np.sin(2*np.pi*27*u)))
def crickets(T): u=np.arange(int(T*SR))/SR; return np.sin(2*np.pi*4300*u)*(np.sin(2*np.pi*31*u)>0)*(np.sin(2*np.pi*1.5*u)>.1)*.12*np.minimum(1,u/.3)*np.minimum(1,(T-u)/.3)
def swish(): u=np.arange(int(.3*SR))/SR; return nz(.3,5)*np.sin(np.pi*u/.3)**2*.4
def hops(a,b,g_=.4):
    for i,t in enumerate(np.arange(np.ceil(a*1.75)/1.75-.03,b,1/1.75)): P(thump(),t,g_*(1 if i%2 else .75)); P(slide(.2,240,470),t+.05,.12)
FZ=W('FREEZE',0)-.1; hops(.1,FZ-.2,.5); P(crack(),FZ,.95); P(ding(),FZ+.08,.3); hops(S[1],S[2]-.2,.3)
for t in np.arange(S[2]-.05,W('SIGN',2)-.1,.25): P(tick(),t,.3)
P(flap(),W('SIGN',2)-.05,.9); P(ding(),W('SIGN',2)+.42,.4)
for l,o in((3,.18),(5,.16),(7,.16),(8,.14)): P(flap(),S[l]+o,.7); P(ding(),S[l]+o+.45,.2)
P(pop(),W('IT',3)-.02,.5); P(swish(),S[4],.5)
P(rumble(1.2),W('EVEN',4)-.05,.6); P(slide(.5,190,120),W('MONSTER',4)+.35,.5)
P(snore(),W('THE',5)-.05,.55); P(snore(1.0),S[6]-.25,.35)
SN=W('SNEEZED',6); hush(S[6]-.1,SN,.25); P(slide(.5,300,620),SN-.55,.25); P(lau('af_heart','Achoo!',1.25),SN+.02,.75); P(boom(),SN+.42,.8); P(rumble(1.0),SN+.45,.9); P(slide(.7,900,300),SN+.5,.3)
P(slide(.9,900,260),W('UP',7),.4); P(moo(1.3),W('IS',7)+.1,.35); P(whoosh(),W('DOWN',7),.4)
P(pop(),W('THIS',8)-.05,.5); P(moo(1.15),E[8]+.05,.55)
hush(S[9]-.1,S[12]-.15,.22); P(crickets(S[12]-S[9]-.1),S[9]-.05,.5); steps(S[9]+.1,S[10]-.2,.3,.16)
for t in np.arange(W('ONE',10,1)-.05,W('STILL',10)-.1,.42): P(tick(1900),t,.8)
P(pop(),W('GAVE',11),.4); P(ding(),W('BRUSH',11)-.03,.4)
for t in np.arange(S[12]+.1,W('BE',12)-.4,.38): P(swish(),t,.5)
P(flap(),W('BE',12)-.05,.6); P(ding(),W('KIND',12),.45); P(load('crowd_cheer',1.6),W('KIND',12),.16)
P(boom(),S[13]-.02,.35)
def horn(f,T=.32): u=np.arange(int(T*SR))/SR; return np.tanh(2*np.sin(2*np.pi*f*u)+1.2*np.sin(2*np.pi*f*1.26*u))*np.minimum(1,u/.02)*np.minimum(1,(T-u)/.04)*.3
P(horn(330),S[13]+.35,.35); P(horn(392),S[13]+.75,.3)
P(lau('af_heart','After you!',1.12),W('NOBODY',13)+.25,.22); P(lau('am_michael','No, after you!',.95),W('GO',13)+.25,.2)
for t in np.arange(S[14]+.1,W('HOP',14)-.25,.36): P(swish(),t,.45)
P(pop(),W('HOP',14)-.05,.7); P(ding(),W('HOP',14)+.02,.4)
hops(S[15]-.1,E[15]-.15,.35); hush(E[15]-.2,E[15]+3,0); P(crack(),E[15]+.32,1.0); P(tick(3000),E[15]+1.0,.3); P(tick(2600),E[15]+1.35,.25)
done(); print('ok')
