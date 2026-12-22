from props_body import *
from short_purr import cat,LG
L=[('cap',"Why do we yawn? Careful! This video may make you yawn."),('pip',"Even scientists are not completely sure! But they have a cool idea."),('cap',"A big yawn may help cool down your brain, a bit like a fan. So why do we yawn when we are sleepy?"),('pip',"Maybe to help us wake up! But wait. Why is everybody yawning now?"),('cap',"Because yawns are catching! Just seeing one can make you yawn too."),('pip',"So, did this video get you?")]
ep.load('why_do_we_yawn_loops',L,lead=.35,gap=.4,tail=1.6); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
C3=W_(2,'SO')-.15; C4=W_(3,'WAIT')-.35
def m_(a,b,q,sd): return props.macro([a,b]+q,sd)
HOT=m_((1,.55,.28),(.66,.16,.14),[(1,.72,.35),(1,.45,.25),(1,.85,.5),(.9,.3,.25)],5); COOL=m_((.40,.78,.98),(.12,.32,.70),[(.7,.95,1),(.45,.75,1),(.9,1,1),(.35,.6,.95)],5); LAB=m_((.52,.40,.86),(.20,.14,.44),[(.7,.6,1),(.55,.45,.95),(.85,.75,1),(.45,.3,.8)],8)
NG=sets.sky((0,hx('0c1038')),(.6,hx('2a2f78')),(1,hx('54509c'))); NG=cv2.add(NG,sets.stars(300,5,700))
def yk(t,a,d=1.5): u=(t-a)/d; return 0. if u<=0 or u>=1 else math.sin(math.pi*u)**.6
def yboy(c,x,y,k,t,Y,arms=None,**kw): boy(c,x,y,k,t,arms or [[22+75*Y,8+150*Y],[22+75*Y,8+150*Y]],1.45*Y if Y>.05 else kw.pop('mouth',0),kw.pop('look',(0,-.1)),tilt=kw.pop('tilt',0)-6*Y,eyes='shut' if Y>.35 else kw.pop('eyes','auto'),**{q:v for q,v in kw.items() if q not in('mouth','eyes')})
def s0(t,i):
    cm=cam(t,0,cut(1),(960,590,1.16),(955,565,1.0),.10); mo,ta=moth(i,t,'cap'); q=S[0]; Y=yk(t,E[0]-.05,1.0); f=plate(NG,cm,.1); x,y=cm.pt(1200,40,.2); f=glow(f,x,y,420,(255,200,150),.5); cv2.circle(f,(int(x),int(y)),76,(214,232,242),-1,cv2.LINE_AA); f=over(f,plate(D.GN[1],cm,.7)); f=over(f,plate(D.GN[2],cm,1.)); f=fdraw(f,lambda c:(yboy(c,845,930,.80,t,max(Y,.0),mouth=mo,look=(.2,-.1)),pip(c,1140,560,.92,t,0,(-.7,0),shadow=935)),cm,rim=((1,.85,.68),-4,3),tint=(1,.88,.86)); return screen(f,lambda c:top(c,'Why do we','YAWN?',360,WH,GOLD,t,0,100,200) if t<W_(0,'CAREFUL')-.1 else top(c,'careful!','YOU MAY YAWN!',360,WH,(1,.72,.42),t,W_(0,'CAREFUL')-.1,110,140))
def s1(t,i):
    a,b=cut(1),cut(2); f=plate(LAB,Cam(960,540,1.1),.3); mo,ta=moth(i,t,'pip'); cm=cam(t,a,b,(960,570,1.0),(960,580,1.1)); r=random.Random(3); f=fdraw(f,lambda c:([text(c,'?',(715,800,890,985,1080,1180,1000,1215,960)[z],(420,320,430,330,430,340,530,470,250+190)[z]+14*math.sin(t*2+z),(90,140,100,130,110,140,80,80,1)[z],[(1,.86,.3),(.62,.9,1),(1,.62,.75)][z%3],.9,.16,scale=pop(t,a+.1*z)) for z in range(8)],brain(c,830,712,.82,t,'happy',0,.2,0,(.6,-.5)),pip(c,1115,680,1.1,t,mo,(-.4,-.3),ta),[(rrect(c,1170+e*37-31,700-14*1.45-30,62,60,26),st(c,9)) for e in(-1,1)] if 0 else None),cm,rim=((1,.92,.85),-4,3)); return screen(f,lambda c:top(c,'scientists are','NOT SURE!',190,WH,GOLD,t,W_(1,'NOT')-.15,90,160) if t<W_(1,'COOL')-.25 else top(c,'but they have','A COOL IDEA',190,WH,(.66,.94,1),t,W_(1,'COOL')-.25,90,150))
def fan(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_join(1); line(c,[(0,150),(0,330)],44,INK); line(c,[(0,150),(0,330)],24,(.75,.8,.9)); rrect(c,-110,318,220,42,20); c.set_source_rgb(.95,.45,.45); c.fill_preserve(); st(c,11); disc(c,0,0,176,(.86,.95,1,.5),14)
    for q in range(3): c.save(); c.rotate(t*17+q*2.094); c.new_path(); c.move_to(0,0); c.curve_to(-70,-60,-66,-150,10,-152); c.curve_to(60,-140,44,-50,0,0); c.close_path(); c.set_source_rgba(.28,.62,.95,.92); c.fill_preserve(); st(c,7); c.restore()
    for q in range(8): u=q*math.pi/8; line(c,[(-172*math.cos(u),-172*math.sin(u)),(172*math.cos(u),172*math.sin(u))],4,(.3,.36,.5,.55))
    disc(c,0,0,32,(1,.8,.3),9); c.restore()
def s2(t,i):
    a,b=cut(2),C3; co=W_(2,'COOL')-.2; fn=W_(2,'FAN')-.55; k=sm(co,co+.8,t); h=plate(HOT,Cam(960,540,1.1),.3); f=cv2.addWeighted(h,1-k,plate(COOL,Cam(960,540,1.1),.3),k,0); mo,ta=moth(i,t,'cap'); Y=yk(t,W_(2,'YAWN')-.25,1.6); by=lerp(690,680,k)
    def d(c):
        brain(c,540,by,1.35,t,'sad' if k<.5 else 'happy',1-k,.2 if k<.5 else .7,0,(0,.2),cool=1 if t>co+.5 else 0)
        if t>co-.2:
            for z in range(16): p=((t-co)*.8+z*.0625)%1; X=lerp(330,540+260*math.sin(z*1.9),p); Yq=lerp(1130,by+60+130*math.sin(z*2.7),p); line(c,[(X,Yq),(X+30,Yq-44)],11,(.88,.98,1,.9*math.sin(math.pi*p)))
        if t>fn: fan(c,850,1080,.80*pop(t,fn),t)
    f=screen(f,d,rim=((1,.95,.85),-4,4)); f=fdraw(f,lambda c:yboy(c,745,1225,.60,t,Y,mouth=mo,look=(.4,-.8),talk=ta*.4,shadow=0),Cam(960,560,1.0)); return screen(f,lambda c:(text(c,'hot brain',540,200,120,(1,.80,.42),1,.18,scale=pop(t,a+.3)) if t<co else top(c,'a yawn may','COOL IT',170,WH,(.66,.94,1),t,co,86,180)))
def s3(t,i):
    a,b=C3,C4; wu=W_(3,'WAKE')-.15; sl=W_(2,'SLEEPY')-.45; k=sm(wu,wu+.4,t); cm=cam(t,a,b,(960,570,1.0),(960,580,1.12)); f=plate(NG,cm,.1); f=glow(f,540,820,900,(130,215,255),.75*k); mo,ta=moth(i,t,'pip')
    f=fdraw(f,lambda c:(brain(c,860,680,.98,t,'happy' if k>.4 else 'sleep',0,k,0,(0,0)),[line(c,[(860+math.cos(q)*205,680+math.sin(q)*190),(860+math.cos(q)*250,680+math.sin(q)*232)],13,(1,.9,.35,k)) for q in np.linspace(0,6.0,11)],zzz(c,960,480,t,1.5) if k<.3 else None,pip(c,1130,450,.95,t,mo,(-.8,.5),ta)),cm,rim=((1,.9,.75),-4,3)); return screen(f,lambda c:(top(c,'maybe to help us','WAKE UP!',180,WH,GOLD,t,wu,86,170) if t>wu else top(c,'but why when we are','SLEEPY?',180,WH,(.76,.82,1),t,sl,84,180)))
def s4(t,i):
    a,b=C4,cut(5); ca=W_(4,'CATCHING')-.2; ev=W_(3,'WHY')-.1; T=[ev-.3,ev+.1,ev+.5,ev+.9]; T2=[99,W_(4,'SEEING')-.1,W_(4,'SEEING')+.5,W_(4,'SEEING')+1.0]; m2=moth(i,t,'pip'); cm=cam(t,a,b,(960,600,1.12),(960,570,1.0)); f=plate(LG,cm,.7); mo,ta=moth(i,t,'cap'); Y=[max(yk(t,q,1.35),yk(t,r,1.35)) for q,r in zip(T,T2)]
    def d(c): yboy(c,735,960,.68,t,Y[0],mouth=mo,look=(.6,0),talk=ta*.5); cat(c,1175,1045,.80,t,'shut' if Y[2]>.3 else 'open',0,1.25*Y[2],look=(-.6,-.2)); pip(c,985,430,1.1,t,max(1.6*Y[1],m2[0]),(-.5,.3),m2[1],eyes='shut' if Y[1]>.3 else 'auto'); drip(c,950,1030,.66,t,mood='wow' if Y[3]>.3 else 'happy',look=(0,-.2),arms=Y[3])
    f=fdraw(f,d,cm,rim=((1,.95,.8),-4,3)); return screen(f,lambda c:top(c,'yawns are','CATCHING!',190,WH,GOLD,t,ca,90,160) if t>ca else top(c,'why is everybody','YAWNING?',190,WH,(.76,.84,1),t,ev,90,170))
def s5(t,i):
    a=cut(5); cm=cam(t,a,TOTAL,(960,590,1.22),(960,565,1.0)); mo,ta=moth(i,t,'pip'); Y=yk(t,E[5]-.1,1.5); f=plate(NG,cm,.1); f=over(f,plate(D.GN[1],cm,.7)); f=over(f,plate(D.GN[2],cm,1.)); f=fdraw(f,lambda c:(yboy(c,835,930,.80,t,Y,look=(0,0)),pip(c,1140,550,1.0,t,mo if Y<.1 else 1.4*Y,(0,0),ta,shadow=935,eyes='shut' if Y>.4 else 'auto')),cm,rim=((1,.85,.68),-4,3),tint=(1,.9,.88)); f=fireflies(f,cm,t); return screen(f,lambda c:top(c,'did this video','GET YOU?',240,WH,GOLD,t,W_(5,'DID')-.1,96,180))
def fireflies(f,cm,t): return D.fireflies(f,cm,t,16)
P='pop'; SFX=[(P,.05,.3),(P,W_(1,'NOT')-.15,.28),('shim',W_(2,'COOL')-.2,.18),(P,W_(2,'FAN')-.55,.28),(P,W_(3,'WAKE')-.15,.3),(P,W_(0,'CAREFUL')-.1,.28),(P,W_(1,'COOL')-.25,.25),(P,W_(2,'SLEEPY')-.45,.25),(P,W_(4,'CATCHING')-.2,.25)]+[(P,W_(3,'WHY')+.4*z,.18) for z in range(4)]+[('ding',cut(5)+.15,.2)]
if __name__=='__main__': ep.main([(0,s0)]+[({3:C3,4:C4}.get(k,cut(k)),globals()[f's{k}']) for k in range(1,6)],SFX,bright=(s4,))
