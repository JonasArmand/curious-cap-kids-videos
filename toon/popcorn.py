"""LOOPS. Format: a visit inside one tiny house that gets too warm (a story with a countdown). Main loop: what happens when popcorn pops? Where does the cloud come from?
line | opens | closes
0 | MAIN: small and hard, then a fluffy cloud |   1 | where did the cloud come from? |   2 | who is inside? knock |   3 | who lives here? | 4: starch and a drop of water
5 | what is the water doing here? | 6: it waits for heat, turns to steam    7 | where can the steam go? | 8: nowhere, the shell is shut   9 | how long can the wall hold? | 10-12: until about 180 degrees, pop
12 | MAIN half: the puff |   14 | what makes the sound? | 16: steam rushing out (scientists think)    17 | why does it jump? | 18: a leg of starch
19 | why did this one not pop? | 20: maybe a crack     21 | reminder of MAIN | 22    23 | the task | 24    27 | teaser: swallow a seed (planned 8 Jan)
Facts: Virot & Ponomarenko 2015 (180 C, hull breaks, starch leg and somersault, sound from released vapour, like a cork), Scientific American (water in the kernel, hard hull, cracked hull lets vapour out, starch sets as foam)."""
from corn_props import *
c_,p_='cap','pip'
L=[(c_,"What happens when popcorn pops? One moment, it is small and hard. And then, pop! It is a fluffy little cloud."),(p_,"Whoa! Where did that cloud come from? Did somebody swap it?"),(c_,"Nobody swapped it. The secret is inside. Let us get tiny, and visit one corn seed. It is called a kernel."),(p_,"Knock, knock! This wall is as hard as a rock. Who lives in here?"),
(c_,"Come in! See the soft white pillows? That is starch, the seed's food. And look who is hiding in the middle. A tiny drop of water!"),(p_,"Water? In dry corn? What is it doing here?"),(c_,"It is waiting for heat. When a grown up warms the pot, the drop gets warm. Then hot. And then it turns into steam!"),(p_,"Steam! It wants to get out. But where is the door?"),
(c_,"There is no door! The hard shell keeps all the steam inside. So the steam pushes, and pushes, on every wall."),(p_,"Oh, it is getting tight in here! And the pillows are going all soft and gooey. How long can the wall hold?"),(c_,"Until it is about one hundred and eighty degrees hot! Time for us to go, Pip. Quick!"),(p_,"Three! Two! One!"),
(c_,"Pop! The shell breaks open. The steam rushes out. And the gooey pillows puff up, like foam. Then they cool down, and stay fluffy."),(p_,"So the cloud was inside the whole time! It turned inside out, like a sock."),(c_,"Exactly! But listen again. What makes the pop sound? Is it the shell, or is it the steam?"),(p_,"I think it is the shell. Crack!"),
(c_,"Good guess! But scientists looked with very fast cameras. They think it is the steam, rushing out, a bit like a cork from a bottle."),(p_,"And why does it jump so high?"),(c_,"It grows a little leg! Some hot starch pushes down on the pot, and, hop! The popcorn does a somersault."),(p_,"Popcorn gymnastics! But look, this one did not pop. Is it lazy?"),
(c_,"Not lazy! Maybe its shell has a tiny crack. Then the steam sneaks out. No big push, no pop."),(p_,"So, what happens when popcorn pops?"),(c_,"A drop of water turns into steam. The steam pushes. The shell breaks. And the soft inside puffs up into a cloud!"),(c_,"Here is a challenge for you! Next time you have popcorn, look very closely. Can you find a little piece of the old, hard shell? But leave the hot pot to a grown up."),
(p_,"Found it! It was stuck on my beak."),(c_,"Three words to learn: kernel, steam, and shell."),(c_,"Thanks for exploring with us. See you next time!"),(p_,"Next time: what happens if you swallow a seed? Will a tree grow in your tummy?")]
S,E,TOTAL=load('what_happens_when_popcorn_pops_v7',L,lead=.35,extra={3:.2,10:.2,11:.15,14:.3,26:.4},tail=2.2)
RW=((.62,.88,1.),-4,3); AMB=((.45,.80,1.),-5,3)
def kit_(t,cm,fn): return fdraw(plate(TILE,cm,.6),fn,cm,rim=RW)
def flies(c,t,t0,x,y,n=9,sd=3):
    r=random.Random(sd)
    for q in range(n):
        u=t-t0-.09*q; vx,vy=r.uniform(-520,520),r.uniform(-1100,-700); X,Y=x+vx*u,y+vy*u+1100*u*u
        if u>0 and Y<1200: fluff(c,X,Y,.46,t,sd=q,plain=q%3!=0,rot=u*r.uniform(-6,6))
@shot(0)
def ask(t,i,a,b):
    pp=W_(0,'POP')-.03; hd=W_(0,'SMALL')-.1; cm=Cam(960+4*math.sin(t),540,lerp(1.05,1.14,sm(a,pp,t)) if t<pp else lerp(1.22,1.05,sm(pp,pp+.6,t)))
    def d(c):
        C(c,t,i,440,930,.92,[(0,'open'),(hd,'point'),(pp,'cheer')],(.8,-.1)); P(c,t,i,1570,430,1.15,(-.8,.4)); rrect(c,880,820,430,70,20); c.set_source_rgb(.95,.42,.45); c.fill_preserve(); st(c,12)
        if t<pp: kernel(c,1095,700+0*t,1.15,t,(-.2,-.1),'happy' if t<pp-.7 else 'wow',sm(pp-1.2,pp,t),.03*math.sin(t*44)*(t>pp-.8))
        else: fluff(c,1095,650-240*max(0,math.sin(min(math.pi,(t-pp)*4.2))),1.35*back(cl((t-pp)/.22)),t,(-.2,-.1),rot=(1-sm(pp,pp+.75,t))*-6.28)
        burst(c,1095,690,t,pp)
    return labs(kit_(t,cm,d),(t,'SMALL AND HARD',1010,170,110,WHT,hd,pp),(t,'POP!',1010,180,220,GOLD,pp,W_(0,'IT',1)),(t,'A FLUFFY CLOUD',1010,170,116,GOLD,W_(0,'FLUFFY')-.1,INF))
@shot(cut(1))
def where(t,i,a,b): cm=cam(t,a,b,(1010,560,1.22),(1040,550,1.32)); sw=W_(1,'SWAP')-.5; return labs(kit_(t,cm,lambda c:(rrect(c,1080,840,430,60,20),c.set_source_rgb(.95,.42,.45),c.fill_preserve(),st(c,12),fluff(c,1290,700,1.35,t,(-.7,-.2)),P(c,t,i,790+60*math.sin((t-a)*2),500,1.5,(.8,.4)))),(t,'WHERE FROM?',1010,190,120,GOLD,W_(1,'WHERE')-.1,sw),(t,'SWAPPED?',1010,190,120,(.6,.95,1),sw,INF))
@shot(cut(2))
def shrink(t,i,a,b):
    ty=W_(2,'TINY')-.25; ke=W_(2,'KERNEL')-.2; k=sm(ty,ty+.8,t); s=lerp(.92,.30,back(k,1.2) if k>0 else 0); cm=Cam(lerp(960,1000,k),lerp(540,600,k),lerp(1.05,1.22,k)); return labs(fdraw(plate(WARM,cm,.3),lambda c:(c.set_source(lin(0,900,0,1215,(0,hx('c98046')),(1,hx('7a4424')))),c.rectangle(-300,905,2700,500),c.fill(),line(c,[(-300,905),(2400,905)],12,INK),kernel(c,1230,lerp(850,630,k),lerp(.5,2.5,k),t,(-.6,.3)),C(c,t,i,lerp(560,740,k),930,s,[(0,'open'),(ty,'both'),(ke,'point')],(.7,-.2)),P(c,t,i,lerp(850,600,k),lerp(450,690,k),lerp(1.1,.45,k),(.7,0))),cm,rim=AMB),(t,'GET TINY!',620,200,130,(.6,1,.6),ty,ke),(t,'KERNEL',620,200,140,GOLD,ke,INF))
@shot(cut(3))
def knock(t,i,a,b):
    T=[W_(3,'KNOCK')-.03,W_(3,'KNOCK',1)-.03]; hit=max([math.exp(-9*(t-q)) for q in T if t>=q],default=0); cm=cam(t,a,b,(900,560,1.12),(940,560,1.2))
    def d(c):
        c.new_path(); c.move_to(1050+8*hit,-300); c.curve_to(900+8*hit,200,900+8*hit,800,1080,1400); c.line_to(2400,1400); c.line_to(2400,-300); c.close_path(); c.set_source(lin(900,0,2100,0,(0,hx('ffe27a')),(.25,hx('f7b52e')),(1,hx('b8660f')))); c.fill_preserve(); st(c,16); [line(c,[(1010+q*150,120+q*40),(1000+q*150,420+q*50)],20,(1,1,1,.5)) for q in range(3)]
        x=640+ (120*max([math.exp(-14*abs(t-q)) for q in T])); P(c,t,i,x,520,1.7,(.9,0)); C(c,t,i,330,930,.72,[(0,'think')],(.9,-.2)); [line(c,[(850-60*z,420+q*90),(810-70*z,400+q*100)],12,(1,1,1,.9*hit)) for z in(0,1) for q in range(3)]
    return labs(fdraw(plate(WARM,cm,.3),d,cm,rim=AMB),(t,'KNOCK!',560,200,110,WHT,T[0],T[1]),(t,'KNOCK KNOCK!',560,200,110,WHT,T[1],W_(3,'HARD')-.1),(t,'HARD AS A ROCK',620,200,96,GOLD,W_(3,'HARD')-.1,W_(3,'WHO')-.1),(t,'WHO IS IN THERE?',620,200,90,(.6,.95,1),W_(3,'WHO')-.1,INF))
def inn(t,cm,fn,**k): f=plate(INB_,cm,.4); return fdraw(f,lambda c:(room_in(c,t,**k),fn(c)),cm,rim=AMB)
@shot(cut(4))
def inside_(t,i,a,b):
    p_=W_(4,'PILLOWS')-.2; sc=W_(4,'STARCH')-.15; lo=W_(4,'LOOK')-.15; dr=W_(4,'DROP')-.3; k=sm(lo,lo+.6,t); cm=Cam(lerp(860,1000,k)+4*math.sin(t),540,lerp(1.0,1.16,k)); q=pop(t,dr)
    return labs(inn(t,cm,lambda c:(dropc(c,1130,680,1.45*q+.001,t,(-.5,-.1)) if q>0 else text(c,'?',1130,640,220,(1,1,1),.9 if t>lo else 0,.16,scale=pop(t,lo)),C(c,t,i,640,850,.62,[(0,'cheer'),(p_,'pointup'),(lo,'point')],(.1,-.6) if t<lo else (.9,-.1)),P(c,t,i,1480,380,.85,(-.8,.4)))),(t,'STARCH',960,250,130,WHT,sc,lo),(t,'WATER!',1130,380,120,(.55,.88,1),dr+.1,INF))
@shot(cut(5))
def dry(t,i,a,b): cm=cam(t,a,b,(960,560,1.3),(970,560,1.42)); return inn(t,cm,lambda c:(dropc(c,1200,640,1.55,t,(-.8,0),mouth=0),P(c,t,i,730,540,1.35,(.9,.2))))
@shot(cut(6))
def heat(t,i,a,b):
    w=W_(6,'WHEN')-.15; wm=W_(6,'WARM')-.2; ho=W_(6,'HOT')-.2; s_=W_(6,'STEAM')-.3
    if t<w: cm=cam(t,a,w,(960,560,1.2),(990,560,1.3)); return labs(inn(t,cm,lambda c:(dropc(c,1130,660,1.5,t,(0,-.3),'sleep' if t<W_(6,'HEAT')-.2 else 'happy'),C(c,t,i,620,850,.62,[(0,'point')],(.9,0)))),(t,'WAITING...',1130,360,100,(.55,.88,1),a+.1,W_(6,'HEAT')))
    if t<wm-.1: cm=cam(t,w,wm,(960,560,1.1),(1010,560,1.2)); r=random.Random(5); return labs(kit_(t,cm,lambda c:(pot(c,1080,850,1.0,t,sm(w,w+1,t),lambda c:[kernel(c,-240+q*68,-36-(q%2)*16,.34,t+q,rot=q) for q in range(8)]),P(c,t,i,480,420,1.2,(.8,.3)))),(t,'A GROWN-UP COOKS',960,150,104,WHT,W_(6,'GROWN')-.2,INF))
    h=sm(wm,s_,t); cm=cam(t,wm,b,(1000,550,1.15),(960,540,1.0))
    def d(c):
        if t<s_: dropc(c,1000,660,1.55,t,(0,-.2),'happy' if t<ho else 'wow',h)
        else: 
            for q in range(6): u=back(cl((t-s_-.05*q)/.6),1); steam(c,1000+u*(-420+q*165),620-u*(120+130*(q%2)),.85*max(.2,u),t,(0,-.5),q)
    return labs(inn(t,cm,d,heat=.8*h,soft=.2*h),(t,'WARM',960,250,110,(1,.72,.35),wm,ho),(t,'HOT!',960,250,140,(1,.45,.35),ho,s_),(t,'STEAM!',960,760,140,(.55,.80,1),s_+.1,INF))
@shot(cut(7))
def door(t,i,a,b): x=lerp(760,1120,sm(W_(7,'WHERE')-.3,b,t)); cm=cam(t,a,b,(960,540,1.12),(980,540,1.22)); return labs(inn(t,cm,lambda c:([steam(c,500+q*230,330+260*(q%2),.75,t,(math.sin(t*3+q),0),q) for q in range(5)],P(c,t,i,x,520,1.4,(math.sin(t*4),.1))),heat=.8,soft=.4,push=.3),(t,'WHERE IS THE DOOR?',960,250,100,GOLD,W_(7,'WHERE')-.1,INF))
@shot(cut(8))
def pushes(t,i,a,b):
    T=[W_(8,'PUSHES')-.1,W_(8,'PUSHES',1)-.1]; n=sum(t>q for q in T); hit=max([math.exp(-3*(t-q)) for q in T if t>=q],default=0); cm=cam(t,a,b,(960,540,1.08),(960,540,.99))
    def d(c):
        for q in range(8): u=q*.785+.3; k=.62+.20*hit+.05*n; X,Y=960+800*k*math.cos(u),520+430*k*math.sin(u); steam(c,X,Y,.72,t,(math.cos(u),math.sin(u)),q)
        C(c,t,i,840,790,.55,[(0,'shrug'),(T[0],'cheer')],(.3,0)); P(c,t,i,1110,560,.85,(-.6,.2))
        if n: [line(c,[(960+260*math.cos(u),520+150*math.sin(u)),(960+(300+90*hit)*math.cos(u),520+(175+60*hit)*math.sin(u))],0.01,WHT) for u in(0,)]
    return labs(inn(t,cm,d,heat=.85,soft=.5,push=.4+hit*1.6),(t,'NO DOOR!',960,300,120,WHT,W_(8,'NO')-.1,W_(8,'KEEPS')),(t,'PUSH!',960,300,140,GOLD,T[0],T[1]),(t,'PUSH!!',960,300,180,(1,.55,.4),T[1],INF))
@shot(cut(9))
def tight(t,i,a,b): g=W_(9,'SOFT')-.2; ho=W_(9,'HOW')-.15; cm=cam(t,a,b,(960,530,1.18),(960,530,1.35)); return labs(inn(t,cm,lambda c:([steam(c,960+q[0],520+q[1],.95,t,(-q[0]/400,-q[1]/300),z) for z,q in enumerate(((-430,-190),(-440,180),(430,-200),(440,170),(0,300),(0,-300)))],P(c,t,i,960,520,1.35,(0,0) if t<g else (.7,.7) if t<ho else (0,-.3),mouth=None or moth(i,t,'pip')[0])),heat=1,soft=.6+.4*sm(g,g+1,t),push=.9),(t,'SOFT AND GOOEY',960,240,90,WHT,g,ho),(t,'HOW LONG?',960,240,110,GOLD,ho,INF))
def thermo(c,x,y,s,v):
    c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-44,-430,88,440,44); c.set_source_rgb(1,1,1); c.fill_preserve(); st(c,13); disc(c,0,40,78,(.95,.25,.25),13); h=60+330*v; rrect(c,-22,-h,44,h+40,20); c.set_source_rgb(.95,.25,.25); c.fill(); [line(c,[(52,-q*62-60),(82,-q*62-60)],9,INK) for q in range(6)]; disc(c,-24,20,16,(1,1,1,.6)); c.restore()
@shot(cut(10))
def degrees(t,i,a,b):
    n=W_(10,'ONE')-.3; q_=W_(10,'TIME')-.1; k=sm(a,n+.8,t); sh=.03*math.sin(t*50); cm=cam(t,a,b,(980,540,1.05),(1010,540,1.16)); run_=sm(q_,b+.2,t)
    return labs(fdraw(plate(WARM,cm,.3),lambda c:(kernel(c,1140,560,2.6*(1+.02*math.sin(t*37)),t,(.4,-.1),'wow',.5+.5*k,sh),thermo(c,1640,760,1.15,.35+.6*k),C(c,t,i,lerp(560,180,run_),930,.80,[(0,'open'),(n,'point'),(q_,'cheer')],(.8,-.3) if t<q_ else (-.5,0),walk=(t-q_)*14 if t>q_ else None,d=1 if t<q_ else -1),P(c,t,i,lerp(300,60,run_),470,1.0,(.8,.2))),cm,rim=AMB),(t,'180 °C',760,150,130,(1,.50,.38),n,q_),(t,'QUICK!',560,170,150,WHT,W_(10,'QUICK')-.1,INF))
@shot(cut(11))
def count(t,i,a,b):
    T=[W_(11,w)-.05 for w in('THREE','TWO','ONE')]; n=sum(t>q for q in T); cm=Cam(1020+5*math.sin(t*40),540,1.05+.10*n+.03*math.sin(t*3)); return labs(fdraw(plate(WARM,cm,.3),lambda c:(kernel(c,1160,560,2.7*(1+.02*n*math.sin(t*45)),t,(-.6,0),'wow',1,.02*n*math.sin(t*52)),P(c,t,i,560,560,1.3,(.8,0))),cm,rim=AMB),*[(t,str(3-q),1660,300,330,[(1,.45,.45),GOLD,(.55,1,.6)][q],T[q],(T+[INF])[q+1]) for q in range(3)])
@shot(W_(12,'POP')-.05)
def bang(t,i,a,b):
    br=W_(12,'SHELL')-.1; stm=W_(12,'STEAM')-.2; pf=W_(12,'PUFF')-.25; co=W_(12,'COOL')-.2; k=.25+.75*back(cl((t-a)/.25)) ; g=.95+.30*sm(pf-.3,pf+.8,t); cm=Cam(960+16*math.exp(-6*(t-a))*math.sin(t*60),540,lerp(1.25,1.02,sm(a,a+.8,t)))
    def d(c):
        for q in range(9): u=q*.698+.2; p=cl((t-a)/1.6); z=(t-stm)*.5; pp=cl(p*.55+max(0,z)*.6); steam(c,960+(260+620*pp)*math.cos(u),540+(170+430*pp)*math.sin(u),.8,t,(math.cos(u),math.sin(u)),q,'happy',a=.9) if t<co+.4 else None
        for q in range(5): u=q*1.257+.6; p=1-math.exp(-3*(t-a)); X,Y=960+520*p*math.cos(u),560+360*p*math.sin(u)+60*(t-a)*.6; c.save(); c.translate(X,Y); c.rotate(u+(t-a)*1.2*math.exp(-(t-a))); c.new_path(); c.arc(0,0,86,-.7,.9); c.arc_negative(-26,0,80,.7,-.5); c.close_path(); c.set_source_rgb(.98,.72,.18); c.fill_preserve(); st(c,10); c.restore()
        fluff(c,960,560,2.25*k*g,t,(0,-.1),'wow' if t<pf else 'happy' if t<co else 'yum'); burst(c,960,540,t,a,760,18)
    f=fdraw(plate(WARM if t<co else TEAL,cm,.3),d,cm,rim=AMB); f=glow(f,W/2,H/2,1100,(200,240,255),math.exp(-5*(t-a))); return labs(f,(t,'POP!',960,170,240,GOLD,a,br),(t,'SHELL BREAKS',960,130,116,WHT,br,stm),(t,'STEAM RUSHES OUT',960,130,110,(.55,.80,1),stm,pf),(t,'PUFF!',960,130,170,GOLD,pf,co),(t,'COOL AND FLUFFY',960,130,116,WHT,co,INF))
@shot(cut(13))
def insideout(t,i,a,b):
    so=W_(13,'INSIDE',1)-.2; cm=cam(t,a,b,(960,540,1.1),(980,530,1.2)); k=pop(t,so)
    def d(c):
        fluff(c,1090,620,1.8,t,(-.6,-.2)); P(c,t,i,560,480,1.45,(.8,.2))
        if k>0: c.save(); c.translate(1520,480+12*math.sin(t*3)); c.scale(k,k); c.rotate(.1*math.sin(t*2)); c.new_path(); c.move_to(-60,-190); c.line_to(60,-190); c.line_to(60,20); c.curve_to(150,40,190,70,180,120); c.curve_to(170,170,40,170,-10,150); c.curve_to(-60,130,-60,60,-60,20); c.close_path(); c.set_source_rgb(.45,.65,1); c.fill_preserve(); st(c,12); rrect(c,-74,-215,148,60,20); c.set_source_rgb(1,.60,.72); c.fill_preserve(); st(c,12); c.restore()
    return labs(fdraw(plate(TEAL,cm,.3),d,cm,rim=RW),(t,'INSIDE OUT!',1120,170,130,GOLD,so,INF))
@shot(cut(14))
def soundq(t,i,a,b):
    li=W_(14,'LISTEN')-.1; T=[W_(14,'SHELL')-.2,W_(14,'STEAM')-.2]; cm=cam(t,a,b,(960,540,1.04),(980,550,1.12))
    def card(c,x,k,fn,col): c.save(); c.translate(x,560); c.scale(k,k); rrect(c,-190,-220,380,440,40); c.set_source(lin(0,-220,0,220,(0,WHT),(1,col))); c.fill_preserve(); st(c,12); fn(c); c.restore()
    def d(c):
        C(c,t,i,420,930,.90,[(0,'open'),(li,'think')],(.8,-.1)); 
        if t>T[0]: card(c,1010,pop(t,T[0]),lambda c:kernel(c,0,0,1.2,t,crack=1),(1,.85,.5))
        if t>T[1]: card(c,1500,pop(t,T[1]),lambda c:steam(c,0,10,1.2,t,(0,0),1),(.65,.85,1))
        if t<T[0]: fluff(c,1150,620,1.5,t); [ (c.new_path(),c.arc(1150,620,230+q*90+60*((t*1.5)%1),-.6,.6),c.set_source_rgba(1,1,1,.8),c.set_line_width(14),c.stroke()) for q in range(3)]
        P(c,t,i,690,400,.95,(.7,.3))
    return labs(fdraw(plate(TEAL,cm,.3),d,cm,rim=RW),(t,'WHAT GOES POP?',1200,170,120,GOLD,W_(14,'POP')-.2,INF),(t,'SHELL',1010,880,96,WHT,T[0],INF),(t,'STEAM',1500,880,96,WHT,T[1],INF))
@shot(cut(15))
def crackg(t,i,a,b): k=W_(15,'CRACK')-.05; cm=cam(t,a,b,(980,520,1.25),(1000,510,1.35)); return labs(fdraw(plate(TEAL,cm,.3),lambda c:(kernel(c,1330,600,1.7,t,(-.5,0),'happy' if t<k else 'wow',0,0,1 if t>k else 0),P(c,t,i,790,500,1.6,(.7,.1))),cm,rim=RW),(t,'CRACK!',1330,190,140,WHT,k,INF))
@shot(cut(16))
def camera_(t,i,a,b):
    cu=W_(16,'CAMERAS')-.5; sq=W_(16,'STEAM')-.2; ck=W_(16,'CORK')-.2; cm=cam(t,a,b,(960,540,1.04),(990,540,1.12))
    def cam3(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); [line(c,[(0,60),(e*90,330)],20,INK) for e in(-1,0,1)]; rrect(c,-130,-80,240,160,24); c.set_source(lin(0,-80,0,80,(0,(.45,.50,.65)),(1,(.22,.25,.38)))); c.fill_preserve(); st(c,12); rrect(c,108,-50,80,100,14); c.set_source_rgb(.3,.33,.46); c.fill_preserve(); st(c,11); disc(c,-60,-120,52,(.55,.6,.75),11); disc(c,50,-120,52,(.55,.6,.75),11); [line(c,[(q-26*math.cos(t*6),-120-26*math.sin(t*6)),(q+26*math.cos(t*6),-120+26*math.sin(t*6))],8,INK) for q in(-60,50)]; disc(c,-90,-40,12,(1,.25,.25) if t%1<.6 else (.5,.1,.1),4); c.restore()
    def d(c):
        if t<ck:
            cam3(c,lerp(100,780,sm(cu,cu+.5,t)) if t>cu else -300,600,1.05); C(c,t,i,360,930,.86,[(0,'open'),(cu,'think'),(sq,'point')],(.8,-.1)); fluff(c,1350,640,1.5,t,(-.3,0),'happy'); [steam(c,1350+(210+170*((t*.9+q*.25)%1))*math.cos(-2.6+q*.75),640+(210+170*((t*.9+q*.25)%1))*math.sin(-2.6+q*.75),.46,t,(0,-.5),q,'happy') for q in range(4)] if t>sq else None
        else:
            u=t-ck-.25; line(c,[(1130,980),(1130,620)],0.01,INK); rrect(c,1010,560,240,420,60); c.set_source(lin(1010,0,1250,0,(0,(.45,.85,.60)),(1,(.15,.50,.35)))); c.fill_preserve(); st(c,14); rrect(c,1080,390,100,210,24); c.set_source(lin(1080,0,1180,0,(0,(.45,.85,.60)),(1,(.15,.50,.35)))); c.fill_preserve(); st(c,14); rrect(c,1030,700,200,150,12); c.set_source_rgb(1,.95,.8); c.fill_preserve(); st(c,9); star5(c,1130,775,48,(1,.7,.3),0,7); y=350-(900*u if u>0 else 0); c.save(); c.translate(1130+(160*u if u>0 else 0),y); c.rotate(4*max(0,u)); rrect(c,-44,-50,88,100,16); c.set_source_rgb(.85,.62,.40); c.fill_preserve(); st(c,11); c.restore()
            if u>0: [steam(c,1130+(q-1.5)*110*min(1,u*2.5),300-60*(q%2)-80*min(1,u*2),.52,t,(0,-.6),q,'happy') for q in range(4)]
            C(c,t,i,560,930,.88,[(0,'cheer')],(.8,-.7)); P(c,t,i,1600,460,1.15,(-.8,-.3))
    from props_night import star5
    return labs(fdraw(plate(TEAL,cm,.3),d,cm,rim=RW),(t,'VERY FAST CAMERA',830,160,100,WHT,cu,sq),(t,'THE STEAM!',960,160,140,GOLD,sq,ck),(t,'LIKE A CORK',560,150,96,GOLD,ck,INF))
@shot(cut(17))
def jumpq(t,i,a,b): cm=cam(t,a,b,(980,520,1.15),(990,500,1.22)); u=((t-a)*.9)%1; return kit_(t,cm,lambda c:(pot(c,1200,850,1.0,t,.6,lambda c:[kernel(c,-240+q*68,-36,.34,t+q,rot=q) for q in range(8)],lid=False),fluff(c,1200,560-1500*u*(1-u)+200,.9,t,rot=u*6.28),P(c,t,i,640,440,1.45,(.8,lerp(.4,-.8,4*u*(1-u))))))
@shot(cut(18))
def leg(t,i,a,b):
    lg=W_(18,'LEG')-.25; pu=W_(18,'PUSHES')-.2; ho=W_(18,'HOP')-.03; so=W_(18,'SOMERSAULT')-.3; cm=cam(t,a,b,(960,560,1.05),(1000,520,1.10)); g=back(cl((t-lg)/.4)); sq=sm(pu,pu+.4,t)*(1-sm(ho-.05,ho,t))
    def d(c):
        c.set_source(lin(0,890,0,1215,(0,hx('5a6278')),(1,hx('2b3145')))); c.rectangle(-300,890,2700,500); c.fill(); line(c,[(-300,890),(2400,890)],14,INK); line(c,[(-300,908),(2400,908)],8,(1,.5,.3,.8)); u=cl((t-ho)/2.0); X,Y=1080,890-(142*g*(1-.35*sq)+6)*1.55+40*(1-g)
        if t>ho: Y-=1750*u*(1-u); X+=200*u
        fluff(c,X,Y,1.55,t,(-.2,.1),'happy' if t<ho else 'wow',rot=6.283*sm(0,1,u) if t>ho else 0,leg=max(.01,g*(1-.35*sq)) if t>lg else 0); C(c,t,i,420,930,.86,[(0,'open'),(lg,'point'),(ho,'cheer')],(.8,-.1) if t<ho else (.9,-.9)); P(c,t,i,1640,460,1.1,(-.8,.1))
    return labs(fdraw(plate(WARM,cm,.3),d,cm,rim=AMB),(t,'A LITTLE LEG!',760,150,120,GOLD,lg,ho),(t,'HOP!',620,170,180,(.6,1,.6),ho,so),(t,'SOMERSAULT!',640,170,110,GOLD,so,INF))
@shot(cut(19))
def lazy(t,i,a,b): lo=W_(19,'LOOK')-.15; k=sm(lo,lo+.5,t); cm=Cam(lerp(860,1060,k),lerp(500,640,k),lerp(1.15,1.5,k)); return labs(kit_(t,cm,lambda c:(bowl(c,620,900,1.0,t),kernel(c,1240,800,.95,t,(-.4,-.3),'sad' if t>lo else 'sleep'),P(c,t,i,lerp(960,1010,k),lerp(330,560,k),1.15,(-.6,.5) if t<lo else (.8,.7)))),(t,'LAZY?',1290,250,130,GOLD,W_(19,'LAZY')-.15,INF))
@shot(cut(20))
def crack_(t,i,a,b):
    cr=W_(20,'CRACK')-.2; sn=W_(20,'SNEAKS')-.2; no=W_(20,'NO')-.1; cm=cam(t,a,b,(980,540,1.08),(1020,540,1.18))
    def d(c):
        kernel(c,1140,600,2.5,t,(-.3,-.1),'happy' if t<cr else 'wow' if t<no else 'sad',.3,0,1 if t>cr else 0); [steam(c,1290+260*((t*.5+q*.33)%1),400-230*((t*.5+q*.33)%1),.30+.25*((t*.5+q*.33)%1),t,(.6,-.5),q,'happy',a=1) for q in range(3)] if t>sn else None; C(c,t,i,460,930,.88,[(0,'shrug'),(cr,'point'),(no,'shrug')],(.8,-.2)); P(c,t,i,760,330,.95,(.8,.3))
    return labs(fdraw(plate(WARM,cm,.3),d,cm,rim=AMB),(t,'A TINY CRACK',780,140,116,GOLD,cr,sn),(t,'STEAM SNEAKS OUT',780,140,100,(.60,.85,1),sn,no),(t,'NO PUSH, NO POP',780,140,110,WHT,no,INF))
@shot(cut(21))
def reminder(t,i,a,b): cm=cam(t,a,b,(980,520,1.25),(1000,500,1.35)); return kit_(t,cm,lambda c:(C(c,t,i,620,930,.90,R0,(.8,-.2)),P(c,t,i,1050,480,1.5,(-.3,0)),bowl(c,1500,905,.75,t)))
@shot(cut(22))
def answer(t,i,a,b):
    T=[W_(22,'WATER')-.4,W_(22,'STEAM',1)-.2,W_(22,'SHELL')-.2,W_(22,'SOFT')-.2]
    def d(c):
        for q in range(4):
            k=pop(t,T[q])
            if k<=0: continue
            x=240+q*480; c.save(); c.translate(x,560); c.scale(k,k); rrect(c,-210,-300,420,560,40); c.set_source(lin(0,-300,0,260,(0,WHT),(1,((.60,.82,1),(1,.80,.45),(1,.62,.45),(1,.86,.40))[q]))); c.fill_preserve(); st(c,12); u=t-T[q]
            if q==0: (dropc(c,0,20,1.15,t) if t<W_(22,'STEAM')-.1 else steam(c,0,0,1.2,t,(0,0),1,'happy'))
            elif q==1: kernel(c,0,0,1.5*(1+.03*math.sin(t*40)),t,(0,0),'wow',.8)
            elif q==2: kernel(c,0,0,1.5,t,(0,0),'wow',1,.04*math.sin(t*45),1); burst(c,0,0,t,T[2]+.3,220,10)
            else: fluff(c,0,-10,1.35*back(cl(u/.35)),t,(0,0),'yum')
            disc(c,-158,-248,42,GOLD,9); text(c,str(q+1),-158,-248,54,WHT,1,.2); c.restore()
    return labs(fdraw(plate(TEAL,cam(t,a,b,(960,540,1.0),(960,540,1.06)),.3),d,Cam(960,540,1)),*[(t,s,240+q*480,190,84,WHT,T[q],INF) for q,s in enumerate(('STEAM','PUSH','BREAK','PUFF!'))])
@shot(cut(23))
def challenge(t,i,a,b):
    lo=W_(23,'LOOK')-.2; sh=W_(23,'SHELL')-.4; hp=W_(23,'BUT')-.1; k=pop(t,lo); cm=cam(t,a,b,(950,550,1.06),(990,550,1.14))
    def d(c):
        if t<hp:
            C(c,t,i,480,930,.92,[(0,'open'),(lo,'point')],(.1,0) if t<lo else (.8,0)); bowl(c,1500,905,.85,t); P(c,t,i,860,360,1.0,(.6,.3))
            if k>0: c.save(); c.translate(1130,560); c.scale(k,k); c.new_path(); c.arc(0,0,225,0,7); c.clip(); c.set_source_rgb(1,.86,.62); c.paint(); fluff(c,-30,-30,2.0,t,plain=True,sd=3); oval(c,98,86,58,32,(.93,.60,.14),9); oval(c,88,78,22,8,(1,.9,.6)); c.restore(); c.save(); c.translate(1130,560); c.scale(k,k); PS.glass(c,0,0,225); c.restore()
        else: pot(c,1200,850,1.0,t,1,lambda c:[fluff(c,-220+q*88,-60-abs(150*math.sin(t*5+q*1.3)),.42,t,sd=q,plain=True,rot=q+t) for q in range(6)]); C(c,t,i,470,930,.92,[(0,'both')],(.7,0)); P(c,t,i,1660,400,1.0,(-.8,.4))
    f=labs(kit_(t,cm,d),(t,'YOUR CHALLENGE',960,130,116,GOLD,W_(23,'CHALLENGE')-.2,lo),(t,'FIND THE OLD SHELL',960,130,104,GOLD,sh,hp),(t,'HOT! FOR GROWN-UPS',960,130,104,(1,.62,.5),hp+.2,INF)); return f
import props_seed as PS
@shot(cut(24))
def found(t,i,a,b): cm=cam(t,a,b,(980,500,1.3),(1000,490,1.42)); return kit_(t,cm,lambda c:(bowl(c,1420,905,.9,t),C(c,t,i,500,930,.90,R0,(.8,-.2)),P(c,t,i,960,500,1.7,(.2,.5)),oval(c,985,544+14*math.sin(t*3.2),24,13,(.93,.60,.14),7)))
@shot(cut(25))
def words(t,i,a,b):
    f=blurred(plate(TILE,Cam(960,540,1.1),.6)); c=LA.clear()
    def draw(c,j,p,t):
        c.set_source(lin(0,-195,0,195,(0,WHT),(1,((1,.80,.45),(.60,.82,1),(.75,.92,.70))[j]))); c.paint()
        if j==0: kernel(c,0,5,1.45*(1+.08*math.sin(3.1*p)),t)
        elif j==1: steam(c,-60,50-70*p,1.05,t,(0,-.4),1,'happy'); steam(c,120,-40-40*p,.6,t,(0,-.4),2,'happy')
        else: c.save(); c.rotate(-.2); kpath_big(c,1.5); c.restore()
    vocab(c,t,a,[('KERNEL','a seed of corn','d98a14',W_(25,'KERNEL')),('STEAM','water as a gas','3a7fd0',W_(25,'STEAM')),('SHELL','the hard outside','8a5a2c',W_(25,'SHELL'))],draw); return over(f,LA.arr())
def kpath_big(c,s): c.save(); c.scale(s,s); kpath(c); c.set_source_rgb(1,.97,.86); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(44); c.stroke_preserve(); c.set_source_rgb(.96,.66,.16); c.set_line_width(28); c.stroke(); c.restore()
@shot(cut(26))
def bye(t,i,a,b):
    cm=cam(t,a,b,(960,560,1.18),(960,540,1.02)); w=sm(a+.3,a+.7,t); ar=poses(t,[(0,'open'),(a+.3,'wave')]); ar=[ar[0],[ar[1][0],ar[1][1]+24*math.sin(t*10)*w]]; mo,ta=moth(i,t,'cap')
    return labs(kit_(t,cm,lambda c:(boy(c,640,930,.92,t,ar,mo,(.1,0),talk=ta*.4),P(c,t,i,1010,440,1.15,(0,0)),bowl(c,1430,905,.95,t),fluff(c,1430,500-60*abs(math.sin(t*4)),.62,t))),(t,'See you next time!',960,150,110,WHT,W_(26,'SEE')-.1,INF))
@shot(cut(27))
def teaser(t,i,a,b):
    tr=W_(27,'TREE')-.2; cm=cam(t,a,b,(960,540,1.05),(1000,540,1.16)); f=wood(t,cm,0,0,(1500,150))
    def d(c):
        PS.seed(c,1220,560,1.7*pop(t,W_(27,'SEED')-.5)+.001,t,.1) if t<tr else C(c,t,i,1220,930,.95,[(0,'both')],(0,.6)); PS.sprout(c,1220,340,1.3,pop(t,tr+.1),t) if t>tr else None; P(c,t,i,620,470,1.5,(.8,0),shadow=935)
    return labs(fdraw(f,d,cm,rim=RM),(t,'NEXT TIME',520,140,110,WHT,a+.1,tr),(t,'A TREE IN YOUR TUMMY?',620,140,80,GOLD,tr,INF))
Q=SFXN; SFX=[Q('pop',0,'POP',-.03,.6),Q('pop',12,'POP',-.05,.7),Q('boing',0,'FLUFFY',-.1,.12),Q('down',2,'TINY',-.2,.15),Q('click',3,'KNOCK',0,.5),Q('click',3,'KNOCK',0,.5,1),Q('drip',4,'DROP',-.2,.35),Q('shim',6,'STEAM',-.2,.18),Q('rumble',8,'PUSHES',-.05,.18),Q('rumble',8,'PUSHES',-.05,.24,1),Q('up',10,'ONE',-.2,.12),Q('note',11,'THREE',0,.22),Q('note',11,'TWO',0,.22),Q('note',11,'ONE',0,.22),Q('shim',12,'PUFF',-.1,.18),Q('click',15,'CRACK',0,.5),Q('pop',16,'CORK',.05,.5),Q('boing',18,'HOP',0,.35),Q('ding',24,'FOUND',0,.25),Q('pop',22,'SHELL',.1,.4)]
SFX+=[Q('pop',l,w,-.1,.25) for l,w in((1,'WHERE'),(2,'KERNEL'),(4,'STARCH'),(6,'HOT'),(7,'WHERE'),(9,'HOW'),(13,'INSIDE'),(14,'SHELL'),(14,'STEAM'),(16,'STEAM'),(18,'LEG'),(19,'LAZY'),(20,'CRACK'),(22,'WATER'),(23,'CHALLENGE'),(25,'KERNEL'),(25,'STEAM'),(25,'SHELL'),(27,'TREE'))]
if __name__=='__main__': run(SFX,('inside_','dry','door','pushes','tight','answer','words','bang','heat'))
