"""LOOPS (see LOOPS.md; script: scripts/what_if_you_were_as_small_as_an_ant.md). Main loop: what if you were as small as an ant?
line | opens | closes
0  | MAIN: as small as an ant? LONG: why does a fall not hurt? |
4  | who is coming? | 5: an ant
6  | how does an ant say hello? | 8: with smell
8  | why do they walk in a line? | 9: a smell path
10 | where does the path go? | 11: a cookie crumb
13 | how can Cap lift that? | 14: tiny is strong for its size
15 | reminder: the falling part |
17 | what is that wobbly ball? | 18: a raindrop
19 | will it pop? | 20: no, water has a stretchy skin
22 | what does the garden look like from up there? | 25: the picture, as Cap floats down
23 | how do ants breathe? | 24: tiny holes along their sides
27 | why did you not get hurt? | 28: LONG: light, so the air slows you down
30 | can we be big again? | 31: yes
32 | reminder of MAIN | 33: MAIN: trees of grass, wobbly drops, super strong, soft landing
34 | the child's task |
"""
import ep; from ep import *; import props_ant; from props_ant import *
C_,P_='cap','pip'
L=[(C_,"What if you were as small as an ant? You could fall from a tall tree and never get hurt."),(P_,"Never? But why?"),(C_,"Let us shrink and find out. Hold on, Pip. Three, two, one, shrink!"),
(P_,"Whoa! The grass is as tall as trees, and that pebble is a mountain!"),(C_,"Down here, everything is giant. But look, who is coming?"),(P_,"An ant! She is as big as us! Hello, Mrs Ant!"),
(C_,"She cannot answer with words. Ants do not talk like we do. So how does an ant say hello?"),(P_,"With a song? La la!"),
(C_,"Nope! With smell. An ant smells with its feelers. They are called antennae. She is sniffing us, to find out who we are. But look, why are all her friends walking in a line?"),
(C_,"They are following a smell path. One ant found food, and left a trail of smell all the way home. So now her friends can follow it."),(P_,"Food? Where does the path go? Let us follow them!"),
(P_,"Look! A cookie crumb as big as a car!"),(C_,"Let me try. Hup! I can lift it!"),(P_,"Cap, that crumb is bigger than you! How can you lift that?"),
(C_,"When you are tiny, your muscles are very strong for your size. That is why an ant can carry a crumb that is heavier than itself."),(P_,"So tiny means strong. But I still do not get the falling part!"),(C_,"Soon, Pip. First, look up!"),
(P_,"What is that giant wobbly ball?"),(C_,"It is a raindrop! Down here, it is bigger than your head."),(P_,"Will it pop on us?"),
(C_,"It will not pop! Water has a thin, stretchy skin on top. So down here, a raindrop holds together like a wobbly ball. Boing!"),(P_,"Boing! Again, again!"),(C_,"But what does the garden look like from up there? Let us climb that tree, and see!"),
(P_,"Puff, puff. Ants climb all day. How do they even breathe?"),(C_,"Ants have no nose, and no lungs. They breathe through tiny holes along their sides. But whoa, this leaf is slippery!"),(P_,"Cap! Hold on!"),
(C_,"Boing! I am fine!"),(P_,"You fell from the top of a tree! Why did you not get hurt?"),(C_,"When you are tiny, you are very light. So the air pushes back, and slows you down, like a feather. That is why an ant can fall from a tall tree, and walk away."),
(C_,"But it only works when you are tiny. Big explorers keep their feet on the ground!"),(P_,"Can we be big again?"),(C_,"Three, two, one, grow!"),(P_,"So, what if you were as small as an ant?"),
(C_,"Grass would be as tall as trees. Raindrops would be wobbly balls. You would be super strong. And you would land as soft as a feather."),
(C_,"Here is a challenge for you! Next time you are outside, find a line of ants, and see where their trail goes. Just look, do not touch."),(P_,"I bet they are going to a crumb!"),(C_,"Three words to learn: antennae, trail, and strong."),(C_,"Thanks for exploring with us. See you next time!")]
ep.load('what_if_you_were_as_small_as_an_ant_v6',L,lead=.35,extra={2:.5,25:3.4,31:.6}); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
RG=((.65,1,.95),-5,3); RB=((1,.95,.8),-4,3); GOLD=(1,.86,.25); R0=((0,'rest'),)
def C(c,t,i,x,y,k,keys=R0,look=(0,0),**kw): mo,ta=moth(i,t,'cap'); boy(c,x,y,k,t,poses(t,keys),kw.pop('mouth',mo),look,talk=ta*.6,**kw)
def P(c,t,i,x,y,k,look=(0,0),**kw): mo,ta=moth(i,t,'pip'); pip(c,x,y,k,t,kw.pop('mouth',mo),look,ta,**kw)
def labs(f,*q): c=LA.clear(); [label(c,s,x,y,z,col,t,t0,t1) for t,s,x,y,z,col,t0,t1 in q]; return over(f,LA.arr())
SH=[]
def shot(t0):
    def w(fn): SH.append((t0,fn)); return fn
    return w
INF=1e9
def ants(c,t,y,x0=-200,n=8,gap=330,v=150,s=.5,d=1,carry=False):
    for z in range(n): X=(z*gap+t*v)%(n*gap)+x0; X=X if d>0 else 1920-X; ant(c,X,y,s,t+z,d,walk=t*9+z*1.3,carry=(lambda c,z=z:crumb(c,0,-62,.72,z+2)) if carry and z%4!=3 else None)
def dots(c,t,y,x0,x1,a=1.,step=62):
    x=x0
    while x<x1: k=.6+.4*math.sin(t*4-x*.012); disc(c,x,y+9*math.sin(x*.02),17*k+3,(1,.55,.95,.30*a)); disc(c,x,y+9*math.sin(x*.02),8*k+2,(1,.86,1,.95*a)); x+=step
def arrowup(c,x,y,h,a=1.): line(c,[(x,y),(x,y-h)],22,(*INK,a)); line(c,[(x-26,y-h+28),(x,y-h),(x+26,y-h+28)],22,(*INK,a)); line(c,[(x,y),(x,y-h)],11,(.75,.95,1,a)); line(c,[(x-26,y-h+28),(x,y-h),(x+26,y-h+28)],11,(.75,.95,1,a))
def glass(c,x,y,R):   # magnifying glass, lens left open for the picture inside
    line(c,[(x+R*.72,y+R*.72),(x+R*1.5,y+R*1.5)],54,INK); line(c,[(x+R*.80,y+R*.80),(x+R*1.48,y+R*1.48)],32,(.85,.32,.30)); c.new_path(); c.arc(x,y,R,0,7); c.set_source_rgb(*INK); c.set_line_width(34); c.stroke_preserve(); c.set_source_rgb(1,.82,.25); c.set_line_width(16); c.stroke(); c.new_path(); c.arc(x,y,R*.82,1.08*math.pi,1.36*math.pi); c.set_line_cap(1); c.set_source_rgba(1,1,1,.7); c.set_line_width(12); c.stroke()
# ---------- 1-2: the question
@shot(0)
def q1(t,i,a,b):
    an=W_(0,'SMALL')-.25; cm=cam(t,a,b,(930,560,1.02),(960,560,1.10)); f=wood(t,cm,0,0,(1500,150))
    def d(c):
        C(c,t,i,600,930,.92,[(0,'open'),(an,'point')],(.1,0) if t<an else (.9,.5)); P(c,t,i,330,400,1.05,(.9,.5),shadow=935); ant(c,1090,934,.10,t,-1,shadow=0); k=pop(t,an,.5)
        if k>.01:
            c.save(); c.translate(1290,560); c.scale(k,k); c.save(); c.new_path(); c.arc(0,0,205,0,7); c.clip(); c.set_source(lin(0,-200,0,200,(0,hx('bff0a0')),(1,hx('4fa84e')))); c.paint(); ant(c,20,95,.80,t,-1,flower=True,feel=.3); c.restore(); glass(c,0,0,205); c.restore()
    f=fdraw(f,d,cm,rim=RM); return labs(f,(t,'AS SMALL AS AN ANT?',1000,130,116,GOLD,W_(0,'SMALL')-.1,INF))
@shot(W_(0,'YOU',1)-.12)
def q2(t,i,a,b):
    fl=W_(0,'FALL'); cm=Cam(960,lerp(420,540,sm(a,b,t)),1.12-.08*sm(a,b,t)); f=wood(t,cm,0,0,(300,150))
    def d(c):
        bigtree(c,1240,960,1.72,SUMP[:2],random.Random(4)); C(c,t,i,470,930,.80,[(0,'open'),(a+.25,'pointup'),(W_(0,'NEVER')-.1,'cheer')],(.8,-.7)); P(c,t,i,250,330,.95,(.9,-.3),shadow=935)
        u=cl((t-fl)/(b-fl-.25)); X,Y=1640+70*math.sin(u*9),lerp(250,880,u); [disc(c,1640+70*math.sin(u*q/9*9),lerp(250,880,u*q/9)-20,7,(1,1,1,.8)) for q in range(9)] if u>0 else None; ant(c,X,Y+45,.34,t,-1,rot=.35*math.sin(u*9),shadow=0,feel=.6)
    f=fdraw(f,d,cm,rim=RM); return labs(f,(t,'NEVER HURT?',560,130,130,GOLD,W_(0,'NEVER')-.1,INF))
@shot(cut(1))
def q3(t,i,a,b): cm=cam(t,a,b,(980,520,1.35),(1010,510,1.5)); f=wood(t,cm,0,0,(1500,150)); return fdraw(f,lambda c:(C(c,t,i,700,930,.92,R0,(.9,-.2)),P(c,t,i,1130,510,1.5,(-.7,-.1),shadow=935)),cm,rim=RM)
@shot(cut(2))
def shr(t,i,a,b):
    T=[W_(2,w)-.05 for w in('THREE','TWO','ONE')]; tu=T[0]; cm=cam(t,a,b,(930,560,1.05),(900,520,1.32)); f=wood(t,cm,0,0,(1500,150)); h=W_(2,'HOLD')-.1
    f=fdraw(f,lambda c:(C(c,t,i,820,930,.95,[(0,'open'),(h,'both'),(tu,'cheer')],(.2,0),d=1 if t<tu else -1,hop=16*abs(math.sin((t-tu)*7)) if t>tu else 0),P(c,t,i,lerp(1330,1130,sm(h,h+.5,t)),lerp(500,570,sm(h,h+.5,t)),1.0,(-.9,0))),cm,rim=RM)
    return labs(f,*[(t,n,1600,430,330,col,T[q],(T+[b+1])[q+1]) for q,(n,col) in enumerate((('3',(1,.45,.5)),('2',GOLD),('1',(.5,1,.55))))])
# ---------- 3-8: the giant world and Mrs Ant
@shot(W_(2,'SHRINK',1)-.05)
def small(t,i,a,b):
    u=back(cl((t-a)/.55),1.2); k=lerp(2.6,.62,u); cm=Cam(960+8*math.sin(t),540,1.02+.05*(t-a)); f=meadow(t,cm,lambda c:(C(c,t,i,820,930,max(.1,k),[(0,'cheer')],(.3,-.6),d=-1),P(c,t,i,1080,560,max(.1,k*1.3),(.2,-.8))))
    return labs(f,(t,'SHRINK!',960,170,150,(.6,1,.6),a+.05,INF))
@shot(cut(3))
def world(t,i,a,b):
    pb=W_(3,'PEBBLE')-.35; k=sm(pb,pb+.6,t); cm=Cam(lerp(820,1160,k)+6*math.sin(t),lerp(lerp(330,500,sm(a,a+2,t)),560,k),lerp(1.25,1.08,sm(a,a+2,t))); gr=W_(3,'GRASS')
    f=meadow(t,cm,lambda c:(pebble(c,1560,932,1.55),C(c,t,i,640,930,.62,[(0,'open'),(pb,'point')],(.2,-.95) if t<pb else (.9,-.4)),P(c,t,i,900,600,.95,(.0,-.95) if t<pb else (.9,-.3),shadow=935)))
    return labs(f,(t,'GRASS',700,140,120,(.65,1,.5),gr-.1,pb),(t,'A PEBBLE!',1130,150,130,(.88,.92,1),pb+.25,INF))
@shot(cut(4))
def who_(t,i,a,b):
    lo=W_(4,'LOOK')-.15; cm=cam(t,a,b,(900,560,1.12),(980,560,1.2)); s=sm(W_(4,'WHO')-.2,b,t)
    f=meadow(t,cm,lambda c:(C(c,t,i,640,930,.72,[(0,'open'),(lo,'point')],(.1,-.6) if t<lo else (.95,0)),P(c,t,i,930,540,1.0,(-.6,0) if t<lo else (.95,.1),shadow=935)))
    if s>0:   # only a shadow slides in: the picture opens the loop
        def d(c): c.push_group(); ant(c,lerp(2500,1690,s),1010,1.5,t,-1,walk=t*8,shadow=0); g=c.pop_group(); c.set_source_rgba(.04,.10,.08,.62); c.mask(g)
        f=fdraw(f,d,cm)
    return labs(f,(t,'?',1480,300,260,GOLD,W_(4,'WHO')-.1,INF))
@shot(cut(5))
def hello(t,i,a,b):
    hl=W_(5,'HELLO')-.15; w=cl((t-a+.2)/1.1); x=lerp(1900,1290,w*(2-w)); cm=cam(t,a,b,(1010,560,1.05),(960,570,1.15)); pk=sm(W_(5,'SHE')-.3,W_(5,'SHE')+.1,t)
    f=meadow(t,cm,lambda c:(P(c,t,i,lerp(355,650,pk),lerp(470,390,pk),1.0,(.95,.2),shadow=935),C(c,t,i,480,930,.78,[(0,'rest'),(a+.3,'open'),(hl,'wave')],(.95,0)),ant(c,x,935,1.35,t,-1,walk=t*9 if w<.97 else None,flower=True,look=(.4,-.1),feel=.0)))
    return labs(f,(t,'ANT',1330,190,170,(1,.72,.45),W_(5,'ANT')-.1,INF))
@shot(cut(6))
def nowords(t,i,a,b):
    ho=W_(6,'HOW')-.15; cm=cam(t,a,b,(960,560,1.1),(1040,560,1.24)); 
    def d(c):
        C(c,t,i,500,930,.78,[(0,'open'),(W_(6,'NOT')-.1,'shrug'),(ho,'think')],(.2,0) if t<ho else (.9,-.1)); P(c,t,i,730,420,1.0,(-.7,.2) if t<ho else (.9,.2),shadow=935); ant(c,1290,935,1.35,t,-1,flower=True,look=(.3,0)); k=pop(t,W_(6,'WORDS')-.1)*(1-sm(ho-.2,ho,t))
        if k>.01: c.save(); c.translate(1010,330); c.scale(k,k); rrect(c,-150,-95,300,170,50); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); text(c,'bla bla',0,-12,66,(.35,.4,.5),1,0); line(c,[(-125,65),(125,-85)],20,(.92,.25,.25)); c.restore()
    return labs(meadow(t,cm,d),(t,'HELLO?',1030,190,150,GOLD,W_(6,'HELLO')-.15,INF))
@shot(cut(7))
def song(t,i,a,b):
    la=W_(7,'LA')-.05; cm=cam(t,a,b,(900,520,1.3),(930,510,1.42))
    def d(c):
        C(c,t,i,420,930,.78,R0,(.9,-.2)); P(c,t,i,760,520,1.35,(.6,-.3),shadow=935,rot=8*math.sin(t*9) if t>la else 0); ant(c,1330,935,1.25,t,-1,flower=True,look=(.2,0))
        for q in range(4):
            u=t-la-.22*q
            if u>0: X,Y=930+q*75+14*math.sin(u*5),400-90*u-(q%2)*50; s=back(cl(u/.3)); disc(c,X,Y,20*s,(1,.5,.75),6); line(c,[(X+17*s,Y),(X+17*s,Y-72*s)],9,INK); line(c,[(X+17*s,Y-72*s),(X+44*s,Y-54*s)],13,INK)
    return meadow(t,cm,d)
@shot(cut(8))
def smell(t,i,a,b):
    sm_=W_(8,'SMELL')-.2; fe=W_(8,'FEELERS')-.3; sn=W_(8,'SNIFFING')-.3; u=sm(a+.2,sm_+.3,t); k=sm(fe-.3,fe+.4,t)*(1-sm(sn-.4,sn,t)); cm=cam(t,a,b,(900,560,1.12),(860,540,1.22)); cm=Cam(lerp(cm.cx,870,k),lerp(cm.cy,540,k),lerp(cm.z,1.42,k))
    def d(c):
        ax=lerp(1290,1125,u); C(c,t,i,540,930,.80,[(0,'cheer'),(sm_,'open'),(sn,'both')],(.9,.1)); P(c,t,i,345,400,.92,(.9,.2),shadow=935); ant(c,ax,935,1.35,t,-1,flower=True,feel=.35+.65*u,look=(.6,-.1))
        if t>sm_:
            for q in range(9): p=(t*.55+q/9)%1; X=lerp(610,850,p); Y=600+70*math.sin(q*2.1)+20*math.sin(p*9); al=math.sin(math.pi*p); c.new_path(); c.arc(X,Y,17,t*3+q,t*3+q+4.6); c.set_line_cap(1); c.set_source_rgba(*INK,al); c.set_line_width(17); c.stroke_preserve(); c.set_source_rgba(1,.45,.85,al); c.set_line_width(9); c.stroke()
    return labs(meadow(t,cm,d),(t,'SMELL',960,150,140,(1,.65,.95),sm_+.1,fe),(t,'ANTENNAE',960,150,140,(1,.72,.45),W_(8,'ANTENNAE')-.1,sn))
@shot(W_(8,'LOOK')-.15)
def line_(t,i,a,b): cm=cam(t,a,b,(900,580,1.06),(1020,580,1.14)); return labs(meadow(t,cm,lambda c:(pebble(c,1750,900,.7),C(c,t,i,330,888,.68,[(0,'rest'),(a+.1,'point')],(.9,.3)),P(c,t,i,560,470,.92,(.8,.6)),ants(c,t,945,v=170,s=.62,gap=350))),(t,'WHY A LINE?',1090,170,135,GOLD,W_(8,'LINE')-.1,INF))
@shot(cut(9))
def path1(t,i,a,b): sp=W_(9,'SMELL')-.15; cm=Cam(960+30*math.sin(t*.3),640,1.22+.02*(t-a)); return labs(meadow(t,cm,lambda c:(dots(c,t,948,-300,2200,pop(t,sp)) if t>sp else None,ants(c,t,930,v=170,s=.66,gap=350)),0),(t,'SMELL PATH',960,170,140,(1,.70,.96),sp,INF))
def nest(c,x,y,k=1): c.save(); c.translate(x,y); c.scale(k,k); c.new_path(); c.move_to(-230,0); c.curve_to(-150,-60,-90,-210,0,-215); c.curve_to(90,-210,150,-60,230,0); c.close_path(); c.set_source(lin(0,-215,0,0,(0,hx('d9a566')),(1,hx('7d5230')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.save(); c.translate(0,-70); c.scale(1,.8); disc(c,0,0,52,(.16,.08,.05),8); c.restore(); c.restore()
@shot(W_(9,'ONE')-.15)
def path2(t,i,a,b):
    lf=W_(9,'LEFT')-.2; hm=W_(9,'HOME'); fr=W_(9,'NOW')-.1; u=sm(lf,hm+.2,t); x=lerp(1480,480,u); cm=cam(t,a,b,(960,560,1.02),(940,570,1.1))
    def d(c):
        nest(c,290,912,1.05); crumb(c,1650,815,.95,1); dots(c,t,936,x+70,1560) if t>lf else None
        if t<fr: ant(c,x,928,.72,t,-1,walk=t*10 if 0<u<1 else None,flower=True,feel=.2)
        else: [ant(c,430+z*300+(t-fr)*150,928,.6,t+z,1,walk=t*10+z) for z in range(-2,4) if 330<430+z*300+(t-fr)*150<1520]
    return labs(meadow(t,cm,d),(t,'HOME',290,560,96,(1,.85,.6),W_(9,'HOME')-.1,INF),(t,'FOOD',1650,560,96,GOLD,W_(9,'FOOD')-.1,INF))
@shot(cut(10))
def follow(t,i,a,b): go=W_(10,'LET')-.1; u=sm(go,b+.6,t); cm=cam(t,a,b,(880,560,1.15),(1060,580,1.2)); return meadow(t,cm,lambda c:(ants(c,t,915,v=200,s=.5,n=7),dots(c,t,945,-300,2200),C(c,t,i,lerp(480,1000,u),950,.74,[(0,'think'),(go,'point')],(.9,.1),walk=(t-go)*9 if t>go else None),P(c,t,i,lerp(830,1420,u),480,1.25,(.7,.5) if t<go else (.9,.1),shadow=935)))
# ---------- 9-11: super strong
@shot(cut(11))
def crumb1(t,i,a,b): cm=cam(t,a,b,(1000,560,1.3),(980,540,1.05)); return labs(meadow(t,cm,lambda c:(crumb(c,1190,640,2.35,1),P(c,t,i,520,430,1.15,(.9,.2),shadow=935),C(c,t,i,330,930,.62,[(0,'cheer')],(.9,-.2)),[ant(c,x,945,.5,t+x,d,feel=.4,walk=t*3) for x,d in((800,1),(1560,-1),(1200,1))])),(t,'A COOKIE CRUMB!',1000,150,116,GOLD,W_(11,'COOKIE')-.1,INF))
POSE['push']=((22,8),(55,60)); POSE['lift']=((128,164),(128,164))
def lift(c,t,i,x,y,k,t0,look=(0,0),**kw):
    u=back(cl((t-t0)/.45),1.3); wob=.03*math.sin(t*5)*u; crumb(c,x+5*math.sin(t*4),lerp(y-150*k,y-(675*k),u)-0,1.55*k/.7*.72,4,wob); C(c,t,i,x,y,k,[(0,'both'),(t0,'lift')],look,**kw)
@shot(cut(12))
def lift1(t,i,a,b): h=W_(12,'HUP')-.05; cm=cam(t,a,b,(900,560,1.1),(880,530,1.16)); return labs(meadow(t,cm,lambda c:(crumb(c,1530,800,1.15,1),P(c,t,i,1190,480,1.1,(-.9,0),shadow=935,mouth=.9 if t>h+.3 else 0),lift(c,t,i,760,930,.80,h,(.1,-.4) if t>h else (0,.6)))),(t,'HUP!',330,300,170,(.6,1,.6),h,INF))
@shot(cut(13))
def lift2(t,i,a,b): cm=cam(t,a,b,(1010,500,1.2),(1040,490,1.3)); return meadow(t,cm,lambda c:(lift(c,t,i,760,930,.80,a-3,(.8,-.1)),P(c,t,i,1240,480,1.5,(-.9,-.2),shadow=935)))
PB=sky((0,hx('ffcf6b')),(1,hx('ff9a5a'))); PC=sky((0,hx('8fe3c0')),(1,hx('3fae8c')))
@shot(cut(14))
def split(t,i,a,b):
    cm=cam(t,a,b,(960,540,1.0),(960,540,1.05)); f=plate(PB,cm,.2); g=plate(PC,cm,.2); f[:,W//2:]=g[:,W//2:]; tn=W_(14,'TINY')-.2; st=W_(14,'STRONG')-.2; sh=5*math.sin(t*38)
    def d(c):
        c.save(); c.rectangle(-300,-300,1252,1700); c.clip(); c.set_source_rgb(.55,.40,.35); c.rectangle(-300,925,1300,400); c.fill(); C(c,t,i,175+3*math.sin(t*20),930,.86,[(0,'rest'),(a+.2,'push')],(.9,.1),mouth=0,tilt=9,sh_dx=0); car(c,640,935,1.03); [droplet_(c,150+q*190+sh,330-30*(q%2)) for q in range(2)]; c.restore()
        c.save(); c.rectangle(968,-300,1300,1700); c.clip(); c.set_source_rgb(.45,.33,.22); c.rectangle(960,925,1300,400); c.fill()
        lift(c,t,i,1440,930,.80,tn,(-.1,-.3)); [ (line(c,[(1440+e*(250+q*40),700-q*90),(1440+e*(290+q*46),680-q*100)],12,(1,1,1,.9*pop(t,st)))) for e in(-1,1) for q in range(3)]; c.restore(); line(c,[(960,-200),(960,1300)],16,(1,1,1))
    return labs(fdraw(f,d,cm),(t,'BIG',480,140,130,(1,1,1),a+.2,INF),(t,'TINY',1440,140,130,GOLD,tn,INF))
def droplet_(c,x,y): c.new_path(); c.move_to(x,y-26); c.curve_to(x+8,y-8,x+18,y+2,x+16,y+12); c.arc(x,y+12,16,0,math.pi); c.curve_to(x-18,y+2,x-8,y-8,x,y-26); c.close_path(); c.set_source_rgb(.55,.85,1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
@shot(W_(14,'THAT')-.15)
def carry1(t,i,a,b): cm=cam(t,a,b,(900,560,1.15),(1040,540,1.2)); x=lerp(560,1240,(t-a)/(b-a)); hv=W_(14,'HEAVIER')-.1; return labs(meadow(t,cm,lambda c:(ants(c,t,893,v=60,s=.34,n=7),ant(c,x,935,1.15,t,1,walk=t*8,flower=True,carry=lambda c:crumb(c,-40,-150,1.35,6)))),(t,'HEAVIER THAN ITSELF',960,130,104,GOLD,hv,INF))
@shot(cut(15))
def tinystrong(t,i,a,b):
    st=W_(15,'STILL')-.2; cm=cam(t,a,b,(960,540,1.2),(1000,520,1.35)); return meadow(t,cm,lambda c:(C(c,t,i,620,930,.78,[(0,'cheer'),(st,'rest')],(.9,-.1)),P(c,t,i,1060,500,1.55,(-.4,-.1) if t<st else (.1,-.7),shadow=935),[line(c,[(1290+q*34,340+q*30+90*((t*.6+q*.3)%1)),(1290+q*34,390+q*30+90*((t*.6+q*.3)%1))],10,(1,1,1,.8)) for q in range(3)] if t>st+.8 else None))
@shot(cut(16))
def lookup(t,i,a,b): up=W_(16,'LOOK')-.1; k=sm(up+.1,b+.2,t); cm=Cam(930,lerp(560,300,k),lerp(1.15,1.25,k)); return meadow(t,cm,lambda c:(C(c,t,i,700,930,.80,[(0,'open'),(up,'pointup')],(.2,0) if t<up else (.6,-1)),P(c,t,i,1050,500,1.1,(-.8,0) if t<up else (.3,-1),shadow=935)))
# ---------- 12-15: the raindrop
DX,DR=1190,195
@shot(cut(17))
def ball(t,i,a,b):
    u=sm(a,b+.1,t); cm=Cam(960,lerp(330,480,u),1.12); w=.09*math.sin(t*9)
    def d(c): blade(c,1500,1250,1500,190,-430,(.10,.40,.18),(.40,.76,.26),6); drop(c,lerp(1160,DX,u),lerp(-60,420,u),DR,w); P(c,t,i,820,620,1.15,(.6,-.9),shadow=935); C(c,t,i,480,930,.78,[(0,'rest'),(a+.2,'pointup')],(.8,-.9))
    return meadow(t,cm,d)
def dropy(t,t0): u=cl((t-t0+.35)/.35); return lerp(420,930-DR,u*u),(-.10*(1-u) if u<1 else .30*math.exp(-3.2*(t-t0))*math.cos(13*(t-t0))+.025*math.sin(t*5))
@shot(cut(18))
def rain1(t,i,a,b): h=a+.4; y,w=dropy(t,h); cm=cam(t,a,b,(900,560,1.05),(960,560,1.16)); by=W_(18,'BIGGER')-.1; return labs(meadow(t,cm,lambda c:(C(c,t,i,620,930,.80,[(0,'cheer'),(by,'point')],(.9,-.1),hop=30*math.exp(-4*max(0,t-h))*abs(math.sin(9*max(0,t-h)))),P(c,t,i,330,460,1.0,(.9,.2),shadow=935),drop(c,DX,y,DR,w))),(t,'RAINDROP',1100,170,150,(.6,.9,1),W_(18,'RAINDROP')-.1,INF))
@shot(cut(19))
def pop_(t,i,a,b): cm=cam(t,a,b,(980,560,1.4),(1000,570,1.55)); return meadow(t,cm,lambda c:(drop(c,DX+60,930-DR,DR,.03*math.sin(t*6)),P(c,t,i,850,590,1.35,(.9,0),shadow=935)))
@shot(cut(20))
def skin(t,i,a,b):
    sk=W_(20,'STRETCHY')-.2; ho=W_(20,'HOLDS')-.1; bo=W_(20,'BOING')-.05; pk=a+.5; w=.03*math.sin(t*5); 
    for q in(pk,ho,bo): w+=.20*math.exp(-3*(t-q))*math.cos(12*(t-q)) if t>q else 0
    cm=cam(t,a,b,(960,570,1.12),(1010,580,1.28))
    def d(c): C(c,t,i,800,930,.80,[(0,'point'),(pk+.6,'open'),(sk,'point'),(bo,'cheer')],(.9,-.1)); P(c,t,i,480,470,1.0,(.9,.2),shadow=935); drop(c,DX,930-DR,DR,w,pop(t,sk))
    return labs(meadow(t,cm,d),(t,'STRETCHY SKIN',1060,170,130,GOLD,sk,bo-.1),(t,'BOING!',1060,170,170,(.6,.9,1),bo,INF))
@shot(cut(21))
def boing2(t,i,a,b):
    T=[W_(21,'BOING')-.05,W_(21,'AGAIN')-.05,W_(21,'AGAIN',1)-.05]; w=.02*math.sin(t*5); y=430.
    for q in T: w+=.22*math.exp(-4*(t-q))*math.cos(12*(t-q)) if t>q else 0
    q=max([q for q in T if q<=t],default=T[0]-.4); n=min([q for q in T if q>t],default=q+.75); u=cl((t-q)/(n-q)); y=530-4*190*u*(1-u) if q>=T[0] or t>T[0] else lerp(330,530,cl(u))
    cm=cam(t,a,b,(1040,520,1.12),(1060,520,1.18)); return meadow(t,cm,lambda c:(C(c,t,i,560,930,.80,[(0,'cheer')],(.9,-.2)),drop(c,DX,930-DR,DR,w),P(c,t,i,DX,y-70,1.05,(-.3,.1))))
def fartree(c,t): blade(c,0,0,1,1,0,(0,0,0),(0,0,0)); bigtree(c,1130,905,1.6,SUMP[:2],random.Random(4))
TREE=L2(); fartree(TREE.c,0); TREE=cv2.GaussianBlur(TREE.arr(),(0,0),2.5)
@shot(cut(22))
def totree(t,i,a,b):
    th=W_(22,'THERE')-.5; cl_=W_(22,'CLIMB')-.2; cm=cam(t,a,b,(900,520,1.05),(1080,470,1.2)); f=plate(MD[0],cm,.12); f=over(f,plate(TREE,cm,.6,cv2.BORDER_CONSTANT)); g=plate(MD[2],cm,1.).copy(); f=over(f,g)
    f=fdraw(f,lambda c:(C(c,t,i,560,930,.76,[(0,'open'),(th,'pointup'),(cl_+.5,'cheer')],(.9,-.7)),P(c,t,i,lerp(330,470,sm(a,b,t)),lerp(440,360,sm(a,b,t)),.95,(.9,-.6),shadow=935)),cm,rim=RG); return labs(f,(t,'UP THERE?',480,120,130,GOLD,W_(22,'THERE')-.3,INF))
# ---------- 16-19: up, down and soft landing
def rot(c,x,a): c.translate(x,BR(x)); c.rotate(a); c.translate(-x,-BR(x))
@shot(cut(23))
def climb(t,i,a,b):
    cm=cam(t,a,b,(960,560,1.08),(990,530,1.18)); f=treetop(t,cm,1.05); off=(t-a)*190
    def d(c):
        branch(c,off); [ (c.save(),rot(c,x,-.197),ant(c,x,BR(x)+4,.55,t+x,1,walk=t*10+x),c.restore()) for x in(270,1340,1700)]
        c.save(); rot(c,660,-.10); C(c,t,i,660,BR(660)+4,.72,[(0,'rest')],(.7,-.2),walk=t*7,shadow=.2); c.restore(); P(c,t,i,990,430+30*math.sin(t*4),1.15,(.2,.1) if t<W_(23,'HOW')-.1 else (.9,.7),flap=1.4)
        for q in range(3): p=(t*1.1+q/3)%1; disc(c,1090+90*p,470-60*p,(10+18*p),(1,1,1,.75*(1-p)),0) if t<W_(23,'ANTS')-.1 else None
    f=fdraw(f,d,cm,rim=RB); return labs(f,(t,'HOW DO THEY BREATHE?',960,140,108,GOLD,W_(23,'HOW')-.1,INF))
MB=props_ant.macro([(.55,.80,.98),(.20,.45,.80),(.85,.95,1),(.6,.85,1),(1,.95,.75),(.45,.7,.95)],14)
@shot(cut(24))
def holes(t,i,a,b):
    ti=W_(24,'TINY')-.2; no=W_(24,'NOSE')-.1; lu=W_(24,'LUNGS')-.1; k=sm(ti-.7,ti+.1,t); cm=Cam(lerp(960,830,k)+8*math.sin(t),lerp(540,600,k),lerp(1.02,1.5,k)+.02*(t-a)); f=plate(MB,cm,.25)
    def d(c):
        ant(c,1000,900,2.7,t,1,flower=True,holes=[pop(t,ti+.16*q) for q in range(6)],look=(.2,0))
        if t>ti+.6:
            for q in range(10): p=(t*.6+q*.1)%1; hx_=(-214,-180,-146,-112,-34)[q%5]; X=1000+hx_*2.7; Y=900-84*2.7+30; e=1-p if q%2 else p; disc(c,X+18*math.sin(p*6+q),Y+150*e,9+7*e,(1,1,1,.8*math.sin(math.pi*p)))
    f=fdraw(f,d,cm,rim=RB); return labs(f,(t,'NO NOSE',430,170,110,(1,.75,.75),no,ti-.2),(t,'NO LUNGS',430,310,110,(1,.75,.75),lu,ti-.2),(t,'TINY HOLES',700,140,130,(.7,.95,1),ti,INF))
@shot(W_(24,'WHOA')-.35)
def slip(t,i,a,b):
    sl=W_(24,'SLIPPERY')-.1; u=sm(sl,b+.25,t); cm=cam(t,a,b,(960,540,1.05),(1060,560,1.16)); f=treetop(t,cm,1.1); x=lerp(760,1330,u**1.5); r_=.12+.12*u
    def d(c):
        bigleaf(c,960,690,1.35,r_*.8); c.save(); c.translate(x,lerp(672,800,u)); c.rotate(.12*math.sin(t*11)*(1-u)+.35*u); C(c,t,i,0,0,.72,[(0,'open'),(a+.3,'both'),(sl,'cheer')],(.5,.7),shadow=.2); c.restore(); P(c,t,i,480,340,1.05,(.9,.4))
    return labs(fdraw(f,d,cm,rim=RB),(t,'SLIPPERY!',1350,170,140,(.7,1,.6),sl,INF))
@shot(cut(25))
def fall(t,i,a,b):
    u=cl((t-a)/(b-a)); cm=Cam(lerp(960,1010,u)+20*math.sin(t*.9),lerp(420,820,u),lerp(1.02,1.75,u**1.4)); f=plate(AER,cm,1.); f=glow(f,1500,40,900,(170,235,255),.3); sw=math.sin((t-a)*1.9); c1=Cam(960,540,1.)
    def d(c):
        for q in range(16): X=(q*271)%1900; Y=(q*177-(t-a)*330)%1300-100; line(c,[(X,Y),(X,Y+70)],6,(1,1,1,.45))
        c.save(); c.translate(960+190*sw,lerp(330,600,sm(a,a+1.6,t))); c.rotate(.28*math.cos((t-a)*1.9)); C(c,t,i,0,250,.80,[(0,'cheer'),(a+.5,'both')],(.2,.7),shadow=0,float_=True,mouth=.45); c.restore(); P(c,t,i,lerp(330,430,u)+90*sw,lerp(180,420,sm(a,a+1.8,t)),1.05,(.8,.5),flap=1.6)
        for z,(X,Y,s) in enumerate(((1560,300,1),(1720,760,.8),(200,820,.8))): props_ant.leafbit(c,X+40*math.sin(t*1.5+z),(Y-(t-a)*120)%1250-80,2.2*s,t*.8+z,(.45,.75,.32))
    f=fdraw(f,d,c1,rim=RB); return f
@shot(cut(26))
def land(t,i,a,b):
    h=W_(26,'BOING'); q=t-h; hop=max(0,150*abs(math.sin(q*5.2))*math.exp(-2.6*q)) if q>0 else 900*cl(-q/.4); sq=.32*math.exp(-5*q)*math.cos(11*q) if q>0 else 0; fi=W_(26,'FINE')-.1; cm=cam(t,a,b,(960,560,1.05),(960,560,1.18))
    return labs(meadow(t,cm,lambda c:(moss(c,960,955,1.05,max(-.2,sq)),C(c,t,i,960,835+60*max(0,sq),.76,[(0,'both'),(fi,'cheer')],(.1,0),shadow=0,hop=hop/.76),P(c,t,i,1390,430,1.05,(-.9,.3),shadow=935))),(t,'BOING!',960,160,160,(.6,1,.6),h,INF))
@shot(cut(27))
def whynot(t,i,a,b): wy=W_(27,'WHY')-.1; cm=cam(t,a,b,(1090,540,1.18),(1120,520,1.32)); return labs(meadow(t,cm,lambda c:(moss(c,760,955,.95),C(c,t,i,760,845,.74,[(0,'rest'),(a+.5,'shrug')],(.9,-.1),shadow=0),P(c,t,i,1280,500,1.5,(-.7,-.5) if t<wy else (-.9,.1),shadow=935))),(t,'WHY NOT HURT?',960,130,120,GOLD,wy,INF))
@shot(cut(28))
def air(t,i,a,b):
    pu=W_(28,'PUSHES')-.15; li=W_(28,'LIGHT')-.15; sl=W_(28,'SLOWS')-.1; cm=cam(t,a,b,(960,540,1.02),(960,540,1.12)); k=sm(pu,pu+.4,t); v=1-.65*sm(sl,sl+.5,t); f=plate(props_ant.SKS,cm,.1); f=over(f,plate(CL,Cam(cm.cx,cm.cy+((t-a)*90*v)%300-150,cm.z),.6,cv2.BORDER_CONSTANT))
    def d(c):
        X=960+50*math.sin(t*1.5)*k; c.save(); c.translate(X,500); c.rotate(.12*math.sin(t*1.7)); C(c,t,i,0,290,.84,[(0,'cheer'),(pu,'both')],(.2,.2),shadow=0,float_=True); c.restore(); P(c,t,i,1510,380,1.05,(-.9,.3),flap=1.4)
        if k>0: [arrowup(c,X+dx,940-60*((t*1.3+z*.37)%1),115,k*math.sin(math.pi*min(1,.15+((t*1.3+z*.37)%1)))) for z,dx in enumerate((-250,-110,110,250))]
    f=fdraw(f,d,cm,rim=RB); return labs(f,(t,'VERY LIGHT',960,120,130,(1,1,1),li,pu),(t,'AIR PUSHES BACK',960,120,122,(.75,.97,1),pu,INF))
@shot(W_(28,'SLOWS')-.12)
def fstone(t,i,a,b):
    q=t-a-.35; cm=cam(t,a,b,(960,540,1.0),(960,540,1.08)); f=wood(t,cm,0,0,(300,150)); y1=lerp(190,640,cl(q/3.6)); y2=min(850,190+1500*max(0,q)**2)
    def d(c): feather(c,660+95*math.sin(q*2.6),y1,.95,.7*math.cos(q*2.6)); c.save(); c.translate(1290,y2+70); c.scale(.36,.36); pebble(c,0,0,1.); c.restore(); [line(c,[(1290+e*95,880),(1290+e*150,850)],12,(1,1,1,1-sm(.7,1.3,q))) for e in(-1,1)] if .66<q<1.3 else None
    return labs(fdraw(f,d,cm,rim=RM),(t,'FEATHER',660,120,104,(1,1,1),W_(28,'FEATHER')-.15,INF),(t,'STONE',1290,120,104,(.82,.86,.95),W_(28,'FEATHER')+.15,INF))
@shot(W_(28,'THAT')-.15)
def antfall(t,i,a,b):
    fl=W_(28,'FALL')-.1; wk=W_(28,'WALK')-.15; u=cl((t-fl)/(wk-fl)); cm=cam(t,a,b,(960,540,1.02),(1010,560,1.15)); f=wood(t,cm,0,0,(300,150)); x=1290+80*math.sin(u*8)-(60*0) if t<wk else 1290+80*math.sin(8)+(t-wk)*170; y=lerp(290,935,u)
    def d(c): bigtree(c,760,960,1.72,SUMP[:2],random.Random(4)); ant(c,x,y,.62,t,1,walk=t*10 if t>wk else None,rot=.3*math.cos(u*8)*(1-sm(.9,1,u)),flower=True,shadow=.3 if u>=1 else 0,feel=.5)
    return labs(fdraw(f,d,cm,rim=RM),(t,'AND WALKS AWAY!',960,130,120,(.6,1,.6),wk,INF))
@shot(cut(29))
def onlytiny(t,i,a,b):
    bg=W_(29,'BIG')-.15; ti=W_(29,'TINY')-.15; cm=cam(t,a,b,(960,560,1.06),(980,550,1.14))
    def d(c):
        C(c,t,i,480,930,.74,[(0,'open'),(bg,'point')],(.2,0) if t<bg else (.9,-.2)); P(c,t,i,290,430,.9,(.8,0),shadow=935); k=pop(t,bg,.5)
        if k>.01:
            c.save(); c.translate(1240,570); c.scale(.88*k,.88*k); panel(c,0,0,800,680,lin(0,-340,0,340,(0,hx('8fd0fa')),(.72,hx('e2f6ff')),(.73,hx('7cc860')),(1,hx('3f9a4a')))); c.save(); rrect(c,-395,-335,790,670,40); c.clip(); bigtree(c,210,230,.95,SUMP[:2],random.Random(4)); boy(c,-130,255,.80,t,poses(t,[(0,'rest'),(W_(29,'FEET')-.1,'cheer')]),0,(.2,0)); c.restore()
            g=pop(t,W_(29,'GROUND')-.15); c.translate(300,-250); c.scale(g+.001,g+.001); disc(c,0,0,62,(.2,.82,.4),9); line(c,[(-26,2),(-8,22),(30,-20)],16,(1,1,1)); c.restore()
    return labs(meadow(t,cm,d),(t,'ONLY WHEN TINY',960,150,124,GOLD,ti,bg-.05),(t,'FEET ON THE GROUND',1240,110,84,(1,1,1),W_(29,'FEET')-.1,INF))
@shot(cut(30))
def bigagain(t,i,a,b): cm=cam(t,a,b,(1000,540,1.3),(1030,530,1.42)); return meadow(t,cm,lambda c:(C(c,t,i,700,930,.76,R0,(.9,-.1),d=-1),P(c,t,i,1130,510,1.45,(-.8,0),shadow=935)))
@shot(cut(31))
def cnt(t,i,a,b):
    T=[W_(31,w)-.05 for w in('THREE','TWO','ONE')]; cm=cam(t,a,b,(900,560,1.1),(880,520,1.3)); f=meadow(t,cm,lambda c:(C(c,t,i,820,930,.76,[(0,'both'),(T[0],'cheer')],(.2,0),d=-1 if t<T[0] else 1),P(c,t,i,1080,560,1.0,(-.9,0))))
    return labs(f,*[(t,n,1600,430,330,col,T[q],(T+[b+1])[q+1]) for q,(n,col) in enumerate((('3',(1,.45,.5)),('2',GOLD),('1',(.5,1,.55))))])
@shot(W_(31,'GROW')-.05)
def big(t,i,a,b): u=back(cl((t-a)/.6),1.3); cm=Cam(960,560,1.05+.04*(t-a)); f=wood(t,cm,0,0,(1500,150)); return labs(fdraw(f,lambda c:(C(c,t,i,800,930,max(.05,lerp(.05,.95,u)),[(0,'cheer')],(.1,0)),P(c,t,i,1180,480,max(.05,lerp(.05,1.15,u)),(-.6,0),shadow=935)),cm,rim=RM),(t,'BIG AGAIN!',960,150,140,(.6,1,.6),a+.3,INF))
# ---------- 21-24: the answer, the challenge, the words
@shot(cut(32))
def again(t,i,a,b): cm=cam(t,a,b,(980,540,1.15),(1010,530,1.28)); f=wood(t,cm,0,0,(1500,150)); return labs(fdraw(f,lambda c:(C(c,t,i,660,930,.92,[(0,'rest'),(a+1,'think')],(.8,-.1)),P(c,t,i,1160,510,1.45,(-.5,0),shadow=935)),cm,rim=RM),(t,'AS SMALL AS AN ANT?',960,130,112,GOLD,W_(32,'SMALL')-.1,INF))
@shot(cut(33))
def r1(t,i,a,b): cm=Cam(960,lerp(560,470,sm(a+.4,b,t)),1.12); return labs(meadow(t,cm,lambda c:(C(c,t,i,820,930,.55,[(0,'open'),(W_(33,'TALL')-.1,'pointup')],(.3,-.9)),P(c,t,i,1050,640,.8,(-.1,-.9)))),(t,'GRASS TREES',960,150,130,(.7,1,.5),W_(33,'GRASS')+.1,INF))
@shot(W_(33,'RAINDROPS')-.12)
def r2(t,i,a,b): cm=cam(t,a,b,(980,560,1.1),(1000,570,1.2)); return labs(meadow(t,cm,lambda c:(C(c,t,i,480,930,.74,[(0,'cheer')],(.9,0)),*[drop(c,x,930-R-120*abs(math.sin(t*3.4+q)),R,.13*math.sin(t*9+q)) for q,(x,R) in enumerate(((880,130),(1240,175),(1600,115)))])),(t,'WOBBLY BALLS',960,150,130,(.6,.9,1),W_(33,'WOBBLY')-.1,INF))
@shot(W_(33,'YOU')-.12)
def r3(t,i,a,b): cm=cam(t,a,b,(960,560,1.05),(960,540,1.13)); return labs(meadow(t,cm,lambda c:(lift(c,t,i,960,930,.80,a+.15,(.1,-.2)),ant(c,430,935,.7,t,1,feel=.5,flower=True),P(c,t,i,1480,600,1.1,(-.9,-.2),shadow=935))),(t,'SUPER',390,230,130,GOLD,W_(33,'SUPER')-.1,INF),(t,'STRONG!',1540,230,130,GOLD,W_(33,'STRONG')-.1,INF))
@shot(W_(33,'AND')-.12)
def r4(t,i,a,b):
    ln=W_(33,'LAND'); u=sm(a-.3,ln+.35,t); q=t-ln-.35; sq=.2*math.exp(-5*q)*math.cos(10*q) if q>0 else 0; cm=cam(t,a,b,(960,560,1.06),(960,570,1.16)); sw=(1-u)
    return labs(meadow(t,cm,lambda c:(moss(c,960,955,1.05,sq),feather(c,560+60*math.sin(t*2),lerp(200,800,sm(a,b,t)),.7,.6*math.cos(t*2)),C(c,t,i,960+170*math.sin(t*2.4)*sw,lerp(330,838,u)+50*sq,.76,[(0,'both'),(ln+.5,'cheer')],(.1,.1),shadow=0,float_=u<1),P(c,t,i,1420,430,1.05,(-.9,.2),shadow=935))),(t,'SOFT AS A FEATHER',960,140,116,(1,1,1),W_(33,'SOFT')-.1,INF))
PV=L2(); PV.c.set_source(lin(0,-135,0,1215,(0,hx('e2d3b4')),(1,hx('b99f78')))); PV.c.paint(); _r=random.Random(3)
for _y in range(-1,7):
    for _x in range(-1,8):
        rrect(PV.c,-240+_x*340+(_y%2)*170+8,-135+_y*210+8,324,194,26); _k=_r.uniform(-.05,.05); PV.c.set_source_rgb(.80+_k,.72+_k,.60+_k); PV.c.fill_preserve(); PV.c.set_source_rgba(.40,.30,.2,.6); PV.c.set_line_width(5); PV.c.stroke()
for _ in range(700): disc(PV.c,_r.uniform(-240,2160),_r.uniform(-135,1215),_r.uniform(1.5,4),(.45,.36,.26,.35))
PV=solid(PV)
def realant(c,x,y,s,an,ph):   # seen from above, like a real ant
    c.save(); c.translate(x,y); c.rotate(an); c.scale(s,s)
    for q,X in enumerate((-9,2,13)):
        for e in(-1,1): w=7*math.sin(ph+q*2.1+(e>0)*3.1); line(c,[(X,0),(X+w*.5+(q-1)*8,e*20),(X+w+(q-1)*20,e*36)],3.6,(.16,.07,.05))
    for e in(-1,1): line(c,[(34,e*5),(50,e*14),(64,e*8+3*math.sin(ph))],3,(.16,.07,.05))
    for X,a_,b_ in((-34,21,14),(2,15,8),(27,12,11)): c.save(); c.translate(X,0); c.scale(a_,b_); disc(c,0,0,1,(.26,.11,.08)); disc(c,-.2,-.3,.35,(.6,.35,.28,.6)); c.restore()
    c.restore()
TR=lambda x:620+110*math.sin(x*.0042)
def trail(c,t,s=.8,n=17):
    for z in range(n): x=(z*150+t*95)%(n*150)-250; realant(c,x,TR(x),s,math.atan(110*.0042*math.cos(x*.0042)),t*14+z)
@shot(cut(34))
def chal(t,i,a,b):
    fi=W_(34,'FIND')-.2; se=W_(34,'SEE')-.1; ju=W_(34,'JUST')-.1
    if t<fi: cm=cam(t,a,fi,(940,560,1.08),(980,555,1.2)); f=wood(t,cm,0,0,(1500,150)); return labs(fdraw(f,lambda c:(C(c,t,i,700,930,.92,[(0,'open'),(W_(34,'OUTSIDE')-.4,'point')],(.1,0)),P(c,t,i,1210,480,1.2,(-.8,.1),shadow=935)),cm,rim=RM),(t,'YOUR CHALLENGE',960,150,130,GOLD,W_(34,'CHALLENGE')-.2,INF))
    cm=cam(t,fi,b,(900,560,1.06),(1030,560,1.16)); f=plate(PV,cm,1.); gx=lerp(420,1500,sm(se-.3,b+.3,t)); gy=TR(gx)-20; R=215
    f=fdraw(f,lambda c:(crumb(c,1830,TR(1830)-20,.42,1),trail(c,t)),cm)
    def d(c): c.save(); c.new_path(); c.arc(gx,gy,R,0,7); c.clip(); c.set_source_rgb(.90,.83,.70); c.paint(); c.translate(gx,gy); c.scale(1.9,1.9); c.translate(-gx,-gy); trail(c,t); c.restore(); glass(c,gx,gy,R)
    f=fdraw(f,d,cm); return labs(f,(t,'WHERE DOES IT GO?',960,140,120,GOLD,se,ju-.1),(t,'JUST LOOK,',470,140,100,(.6,1,.6),ju,INF),(t,'DO NOT TOUCH',1310,140,100,(1,.65,.6),W_(34,'DO')-.1,INF))
@shot(cut(35))
def bet(t,i,a,b): cm=cam(t,a,b,(1010,530,1.3),(1040,520,1.42)); cr=W_(35,'CRUMB')-.15; f=wood(t,cm,0,0,(1500,150)); return fdraw(f,lambda c:(C(c,t,i,650,930,.92,R0,(.9,-.2)),P(c,t,i,1130,510,1.45,(-.3,0) if t<cr else (.8,-.3),shadow=935),crumb(c,1500,330,.70*pop(t,cr)+.001,1,.1*math.sin(t*3))),cm,rim=RM)
@shot(cut(36))
def words(t,i,a,b):
    cm=cam(t,a,b,(930,530,1.),(990,545,1.05)); f=cv2.resize(cv2.GaussianBlur(cv2.resize(meadow(t,cm),(960,540)),(0,0),5),(W,H)); c=LA.clear()
    def draw(c,j,p,t):
        if j==0: c.set_source(lin(0,-195,0,195,(0,hx('bfeaf6')),(1,hx('8fd070')))); c.paint(); c.save(); c.translate(-95,300); ant(c,0,0,1.75,t,1,shadow=0,flower=True,feel=p); c.restore()
        elif j==1: c.set_source(lin(0,-195,0,195,(0,hx('e2d3b4')),(1,hx('b99f78')))); c.paint(); dots(c,t,95,-220,-220+440*max(.35,p),1,46); [ant(c,((z*190+t*70)%760)-330,80,.52,t+z,1,walk=t*9+z,shadow=.2) for z in range(4)]
        else: c.set_source(lin(0,-195,0,195,(0,hx('ffcf6b')),(1,hx('ff8f5a')))); c.paint(); ant(c,-30,170,.80,t,1,carry=lambda c:crumb(c,-50,-120-18*math.sin(math.pi*p),1.05,6),shadow=.3)
    vocab(c,t,a,[('ANTENNAE','feelers that smell','c0562b',W_(36,'ANTENNAE')),('TRAIL','a path to follow','c04fb0',W_(36,'TRAIL')),('STRONG','can lift heavy things','e8841b',W_(36,'STRONG'))],draw); return over(f,LA.arr())
@shot(cut(37))
def bye(t,i,a,b):
    cm=cam(t,a,b,(900,560,1.22),(960,540,1.0)); f=wood(t,cm,0,.6,(1500,430)); w=sm(a+.3,a+.7,t); mo,ta=moth(i,t,'cap'); ar=poses(t,[(0,'open'),(a+.3,'wave')]); ar=[ar[0],[ar[1][0],ar[1][1]+24*math.sin(t*10)*w]]; u=(t-a)*1.7; k=sm(a+.2,a+.8,t)
    def d(c): boy(c,700,930,.92,t,ar,mo,(.15,0),talk=ta*.4); P(c,t,i,1300+170*math.sin(u)*k,560-60*(1-math.cos(u))*k,1.1,(0,0)); ant(c,1010,934,.12,t,-1,shadow=0)
    return labs(fdraw(f,d,cm,tint=(.92,.86,.94),rim=((.4,.7,1),6,3)),(t,'See you next time!',960,150,116,(1,1,1),W_(37,'SEE')-.1,INF))
SH.sort(key=lambda q:q[0]); BR_=(split,holes,words,air)
CUTS=[]; bright=[]
for _k,(_a,_f) in enumerate(SH):
    _b=SH[_k+1][0] if _k+1<len(SH) else TOTAL
    def _w(t,i,_f=_f,_a=_a,_b=_b): return _f(t,i,_a,_b)
    CUTS.append((_a,_w)); bright.append(_w) if _f in BR_ else None
P1='pop'; SFX=[(P1,W_(l,w)+o,.28) for l,w,o in((0,'SMALL',-.2),(0,'NEVER',-.1),(2,'THREE',0),(2,'TWO',0),(2,'ONE',0),(3,'PEBBLE',-.1),(4,'WHO',-.1),(5,'ANT',-.1),(6,'WORDS',-.1),(8,'SMELL',-.1),(8,'LINE',-.1),(9,'FOOD',-.1),(9,'HOME',-.1),(11,'COOKIE',-.1),(14,'TINY',-.2),(14,'HEAVIER',-.1),(23,'HOW',-.1),(24,'NOSE',-.1),(24,'LUNGS',-.1),(27,'WHY',-.1),(28,'LIGHT',-.15),(29,'BIG',-.15),(31,'THREE',0),(31,'TWO',0),(31,'ONE',0),(33,'GRASS',.1),(33,'SOFT',-.1),(34,'SEE',-.1),(35,'CRUMB',-.15),(36,'ANTENNAE',-.1),(36,'TRAIL',-.1),(36,'STRONG',-.1))]
SFX+=[('down',W_(2,'SHRINK',1)-.05,.16),('up',W_(31,'GROW')-.05,.16),('note',W_(7,'LA'),.25),('note',W_(7,'LA',1),.25),('shim',W_(9,'SMELL')-.15,.16),('ding',W_(12,'LIFT')-.05,.2),('drip',cut(18)+.4,.4),('boing',cut(18)+.42,.2),('boing',cut(20)+.5,.16),('boing',W_(20,'BOING')-.05,.3),('boing',W_(21,'BOING')-.05,.3),('boing',W_(21,'AGAIN')-.05,.25),('boing',W_(21,'AGAIN',1)-.05,.25),('boing',W_(26,'BOING'),.32),('shim',W_(28,'PUSHES')-.1,.14),('ding',W_(28,'WALK')-.1,.2),('ding',W_(29,'GROUND')-.1,.22),('ding',W_(33,'STRONG')-.1,.2)]+[(P1,W_(24,'TINY')-.2+.16*q,.2) for q in range(6)]
if __name__=='__main__': ep.main(CUTS,SFX,bright=tuple(bright))
