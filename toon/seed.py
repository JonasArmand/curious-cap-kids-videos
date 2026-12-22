"""LOOPS (see LOOPS.md; script: scripts/what_happens_if_you_swallow_a_seed.md). Main loop: what happens if you swallow a seed? Will a tree grow in your tummy?
line | opens | closes
0  | MAIN: what happens if you swallow a seed? |
2  | LONG: one of us two can plant a tree with a tummy. Who? |
3  | where is the seed now? | 4-5: in the food pipe
6  | what is pushing it? | 7: muscles that squeeze
8  | what is that rumble? | 9: the stomach, mixing
10 | will the seed melt too? | 11: no, it has a hard coat
12 | what if it wakes up? |
13 | does a tummy have all four things? | 15: no, hardly any air and no time
16 | where does the seed go? | 17: a long, wiggly tunnel
19 | how does it get out? | 20: plop, in the toilet
22 | reminder of LONG |
24 | how did this little tree get up here? | 25: a bird
26 | | LONG: Pip! Birds plant trees
27 | reminder of MAIN | 28: MAIN: a trip, and out again, still asleep
29 | the child's task: which bean wakes up? |
"""
import ep; from ep import *; import props_seed; from props_seed import *
C_,P_='cap','pip'
L=[(C_,"Gulp! What happens if you swallow a seed? Will one tiny seed grow into a tree inside your tummy?"),(P_,"Yes! It will come out of your ears!"),
(C_,"Hmm. Let us find out! And here is a secret. One of us two can plant a tree with a tummy. But who?"),
(P_,"Detective Pip is on the case! Where is the seed now?"),(C_,"Look through my magic glass. There it goes!"),
(P_,"Wheee! It is sliding down a tunnel!"),(C_,"That is your food pipe. But it is not a slide. Something is pushing the seed. Can you see what?"),
(C_,"Muscles! They squeeze behind the food, and push it down, like paint in a tube."),(P_,"Squeeze, squeeze, squeeze! Plop! But what is that rumble?"),
(C_,"That is your stomach, hard at work. It mixes your food with a strong juice, until it turns into soup."),(P_,"Oh no! The melon is melting. Will the seed melt too?"),
(C_,"No! A watermelon seed wears a hard coat, like a little raincoat. It just floats along, fast asleep."),(P_,"Hmm. It is warm in here, and it is wet. Seeds love that! What if it wakes up?"),
(C_,"Good thinking, detective! To wake up, a seed needs four things. Water. Warmth. Air. And time. Does a tummy have all four?"),(P_,"Water, yes! Warmth, yes! Air? Hmm."),
(C_,"There is hardly any air for a seed in there. And there is no time, because the food keeps moving."),(P_,"So no tree in your ears! But then, where does the seed go?"),
(C_,"Into a long, wiggly tunnel, called the intestine. Here, your body takes all the good things out of the food."),(C_,"In a grown up, it is longer than a car!"),
(P_,"And all of that is folded up in there? But how does the seed get out again?"),(C_,"The same way as everything your body does not need. In one to three days, you go to the toilet, and plop!"),
(P_,"Hee hee! Bye bye, seed! Case closed!"),(C_,"Not yet, detective. One of us two can plant a tree with a tummy. Remember?"),(P_,"It is not you. The seed went down the toilet. So who?"),
(C_,"Here is a clue. Nobody planted this little tree. So how did it get all the way up here?"),
(C_,"A bird eats a berry. It flies far away, and plop! The seed lands outside. Now it has water, warmth, air, and time. And sometimes, it wakes up!"),
(P_,"A bird? Wait. I am a bird! It is me! I can plant a tree!"),(P_,"So, what happens if you swallow a seed?"),
(C_,"It gets a squeeze, a swim in the soup, and a long wiggly ride. Then it comes out again, still asleep. No tree in your tummy!"),
(C_,"Here is a challenge for you! With a grown up, put one bean on wet paper, and one bean on dry paper. Wait a few days. Which one wakes up? The beans are for looking, not for eating."),
(P_,"I bet it is the wet one!"),(C_,"Three words to learn: swallow, stomach, and sprout. A sprout is a baby plant."),(C_,"Thanks for exploring with us. See you next time!")]
ep.load('what_happens_if_you_swallow_a_seed_v6',L,lead=.35,extra={6:.7,14:1.0,20:.5,25:.4}); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
GOLD=(1,.86,.25); R0=((0,'rest'),); INF=1e9; GR=(.6,1,.6); WHT=(1,1,1); PNK=(1,.80,.82)
POSE['eat']=((22,8),(62,168)); POSE['tummy']=((40,-40),(40,-40))
def C(c,t,i,x,y,k,keys=R0,look=(0,0),**kw): mo,ta=moth(i,t,'cap'); boy(c,x,y,k,t,poses(t,keys),kw.pop('mouth',mo),look,talk=ta*.6,**kw)
def P(c,t,i,x,y,k,look=(0,0),hat='det',**kw): mo,ta=moth(i,t,'pip'); dpip(c,x,y,k,t,kw.pop('mouth',mo),look,ta,hat=hat,**kw)
def labs(f,*q): c=LA.clear(); [label(c,s,x,y,z,col,t,t0,t1) for t,s,x,y,z,col,t0,t1 in q]; return over(f,LA.arr())
def gard(t,cm): return wood(t,cm,0,0,(1500,150))
SH=[]
def shot(t0):
    def w(fn): SH.append((t0,fn)); return fn
    return w
INSQ=[]
def inset(c,*a,**k): INSQ.append((a,k))   # drawn last, without the camera, so it always stays in the corner
def _inset(c,t,i,x=262,y=172,lc=(.6,.5),lp=(-.2,.6)):   # Cap and Pip watch the inside pictures
    c.save(); c.translate(x,y); rrect(c,-226,-132,452,264,60); c.set_source(lin(0,-132,0,132,(0,hx('6db9f5')),(1,hx('d8f3ff')))); c.fill_preserve(); c.save(); c.clip(); C(c,t,i,-108,205,.43,[(0,'rest')],lc,shadow=0); P(c,t,i,104,18,.88,lp); c.restore(); rrect(c,-226,-132,452,264,60); c.set_source_rgb(*INK); c.set_line_width(20); c.stroke_preserve(); c.set_source_rgb(1,.82,.25); c.set_line_width(9); c.stroke(); c.restore()
def blanket(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s*.24); c.rotate(.78); rrect(c,-250,-250,500,500,20); c.set_source_rgb(1,.96,.92); c.fill_preserve(); c.save(); c.clip(); [(c.rectangle(-250+q*100,-250,50,500),c.set_source_rgba(.95,.30,.35,.55),c.fill(),c.rectangle(-250,-250+q*100,500,50),c.fill()) for q in range(5)]; c.restore(); rrect(c,-250,-250,500,500,20); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.restore()
# ---------- 1: the gulp and the question
@shot(0)
def bite(t,i,a,b):
    g=W_(0,'GULP'); sw=W_(0,'SWALLOW')-.1; cm=cam(t,a,b,(850,510,1.18),(800,500,1.34)); f=gard(t,cm)
    def d(c):
        blanket(c,760,940,1.5); C(c,t,i,720,930,.98,[(0,'eat'),(g+.55,'open'),(sw+.3,'tummy')],(.5,.3) if t<g+.4 else (.05,.6) if t>sw else (.1,0),mouth=max(moth(i,t,'cap')[0],.8 if t<g+.1 else 0)); P(c,t,i,1130,430,1.1,(-.9,.2),shadow=935,hat=None)
        if t<g+.55: melon(c,850,560,.62,-.55,1)
        else: melon(c,1040,800,.62,.4,1)
        u=(t-g-.02)/.5
        if 0<u<1.2: seed(c,lerp(815,734,cl(u)),lerp(500,545,cl(u))-40*math.sin(math.pi*cl(u)),.34*(1-.7*sm(.8,1.1,u)),t,2*u,z=False)
    return labs(fdraw(f,d,cm,rim=RM),(t,'GULP!',1230,170,140,GR,g,sw-.05),(t,'A SEED!',1220,150,130,GOLD,sw+.2,INF))
def earhead(c,t,i,x,y,k,gk):   # what Pip is afraid of
    for e in(-1,1): c.save(); c.translate(x+e*118*k,y-455*k); c.rotate(e*1.0); sprout(c,0,0,1.25*k,gk,t+e); c.restore()
    if gk>.02: bigtree(c,x,y-590*k,.72*k*gk+.001,SUMP[:2],random.Random(4))
    C(c,t,i,x,y,k,[(0,'shrug')],(0,-.6))
@shot(W_(0,'WILL')-.12)
def think(t,i,a,b):
    tr=W_(0,'TREE')-.25; cm=cam(t,a,b,(960,560,1.05),(980,550,1.14)); f=gard(t,cm)
    def d(c):
        C(c,t,i,480,930,.88,[(0,'think'),(tr,'tummy')],(.7,-.4)); P(c,t,i,770,560,1.0,(.8,-.5),shadow=935,hat=None); k=pop(t,a+.05,.5)
        if k>.01:
            [disc(c,870+q*46,430-q*22,(14+q*8)*k,WHT,8) for q in range(2)]; c.save(); c.translate(1330,450); c.scale(k,k); [disc(c,X,Y,R,WHT,12) for X,Y,R in ((-240,30,170),(240,30,170),(-90,-120,190),(110,-120,190),(-90,130,190),(110,130,190))]; [disc(c,X,Y,R,WHT) for X,Y,R in ((-240,30,170),(240,30,170),(-90,-120,190),(110,-120,190),(-90,130,190),(110,130,190),(0,0,220))]
            g=sm(tr,tr+1.1,t); bag(c,0,40,1.35,t); seed(c,30,70,.44,t,z=g<.1); sprout(c,30,25,1.2,g,t); c.restore()
    return labs(fdraw(f,d,cm,rim=RM),(t,'A TREE?',560,150,140,GOLD,tr,INF))
@shot(cut(1))
def ears(t,i,a,b):
    g=back(cl((t-W_(1,'COME')+.15)/.7),1.3) if t>W_(1,'COME')-.15 else 0; cm=cam(t,a,b,(900,540,1.12),(890,500,1.2)); return fdraw(gard(t,cm),lambda c:(earhead(c,t,i,620,930,.80,max(0,g)),P(c,t,i,1200,500,1.4,(-.8,-.3),shadow=935,hat=None)),cm,rim=RM)
@shot(cut(2))
def secret(t,i,a,b):
    se=W_(2,'SECRET')-.2; on=W_(2,'ONE')-.12; pl=W_(2,'PLANT')-.15; wh=W_(2,'WHO')-.1; cm=cam(t,a,b,(960,560,1.04),(960,540,1.18)); f=gard(t,cm); w=(t-on)*2.6
    def d(c):
        C(c,t,i,560,930,.90,[(0,'think'),(se,'pointup'),(on,'open')],(.7,0) if t<on else (.3,-.5)); P(c,t,i,1330,540,1.45,(-.7,0) if t<on else (-.4,-.5),shadow=935,hat=None)
        if on<t: x=lerp(620,1300,.5+.5*math.sin(w)) if t<wh else 950; y=300-90*abs(math.cos(w)) if t<wh else 330; text(c,'?',x,y,250*pop(t,on)*(1.25 if t>wh else 1),GOLD,1,.16)
        k=pop(t,pl)
        if k>.01: babytree(c,950,900,1.05*k,t)
    return labs(fdraw(f,d,cm,rim=RM),(t,'A SECRET!',960,140,130,GR,se,on))
# ---------- 2: the case
@shot(cut(3))
def case(t,i,a,b):
    wh=W_(3,'WHERE')-.15; cm=cam(t,a,b,(980,540,1.12),(930,520,1.26)); return fdraw(gard(t,cm),lambda c:(book(c,1370,520,.86*pop(t,a+.05,.5)+.001,.08,lambda c:(seed(c,0,30,.95,t,z=False),text(c,'?',0,205,130*pop(t,wh),(.90,.35,.35),1,0)),('THE MISSING','SEED')),C(c,t,i,470,930,.80,R0,(.9,-.2)),P(c,t,i,900,500,1.55,(.1,0) if t<wh else (.8,.1),shadow=935)),cm,rim=RM)
def lens(c,t,i,x,y,k,draw,t0,keys,look,R=122,**kw):
    C(c,t,i,x,y,k,keys,look,**kw); q=pop(t,t0,.5)
    if q>.01: c.save(); c.translate(x,y-205*k); c.scale(q,q); c.save(); c.new_path(); c.arc(0,0,R,0,7); c.clip(); c.set_source(rad(0,0,10,0,0,R,(0,(1,.88,.80)),(1,(.95,.62,.62)))); c.paint(); draw(c); c.restore(); glass(c,0,0,R); c.restore()
@shot(cut(4))
def magic(t,i,a,b):
    mg=W_(4,'MAGIC')-.35; go=W_(4,'THERE')-.15; u=sm(go,b+.1,t); cm=cam(t,a,b,(900,560,1.15),(860,660,1.6)); return labs(fdraw(gard(t,cm),lambda c:(P(c,t,i,1190,560,1.2,(-.9,.4),shadow=935),lens(c,t,i,760,930,1.0,lambda c:(bag(c,6,14,.64,t),seed(c,lerp(-28,22,sm(.5,1,u)),lerp(-170,34,u),.25,t,z=False)),mg,[(0,'open'),(mg,'tummy')],(.2,.5))),cm,rim=RM),(t,'MAGIC GLASS',1420,190,96,GOLD,mg,go))
# ---------- 3-4: the food pipe
def ride(c,x,y,k,t,sq=0.): c.save(); c.translate(x,y); c.rotate(.13*math.sin(t*3)); c.scale(1-.12*sq,1+.12*sq); chunk(c,0,70*k,2.0*k,0); chunk(c,60*k,130*k,1.2*k,.5,(1,.45,.42)); seed(c,0,-40*k,.86*k,t,z=False); c.restore()
@shot(cut(5))
def slide(t,i,a,b): q=t-a; cm=Cam(960+16*math.sin(q*3),540,1.08+.04*q); f=plate(INB,cm,.2); return fdraw(f,lambda c:(pipe(c,t,q*760,-400),[line(c,[(740+z*88,(z*331-q*1500)%1300-150),(740+z*88,(z*331-q*1500)%1300-20)],9,(1,.85,.82,.5)) for z in range(6)],ride(c,960+50*math.sin(q*3.4),lerp(120,540,sm(a-.1,a+.8,t)),1.15,t),inset(c,t,i)),cm)
def wave(t,a,T=1.35): return -260+((t-a)%T)/T*760
@shot(cut(6))
def fpipe(t,i,a,b):
    so=W_(6,'SOMETHING')-.15; cs=W_(6,'CAN')-.1; q=t-a; wv=wave(t,so,1.5) if t>so else -400; cm=cam(t,a,b,(960,540,1.04),(960,520,1.16)); push=30*math.sin(cl((wv+260)/760)*math.pi) if t>so else 0; f=plate(INB,cm,.2)
    f=fdraw(f,lambda c:(pipe(c,t,q*240,wv),ride(c,960,600+push,1.1,t,.5*math.exp(-((wv-440)/120)**2)),inset(c,t,i)),cm); return labs(f,(t,'FOOD PIPE',1420,190,120,WHT,W_(6,'FOOD')-.1,so),(t,'WHAT PUSHES?',1420,190,110,GOLD,so,INF))
@shot(cut(7))
def musc(t,i,a,b):
    pa=W_(7,'LIKE')-.2; sq=W_(7,'SQUEEZE')-.35; q=t-a; wv=wave(t,sq,1.3) if t>sq else wave(t,sq-2.6,1.3); cm=cam(t,a,b,(960,540,1.12),(960,540,1.05)); f=plate(INB,cm,.2)
    def d(c):
        pipe(c,t,q*300,wv); ride(c,960,min(760,wv+330) if wv>-100 else 560,1.05,t,.6); squeeze_arrows(c,max(150,wv),pop(t,sq),t) if t>sq and wv>60 else None; inset(c,t,i); k=pop(t,pa,.5)
        if k>.01:
            z=.5+.5*math.sin((t-pa)*3.4-1.2); c.save(); c.translate(1545,660); c.scale(k*.92,k*.92); rrect(c,-290,-300,580,600,46); c.set_source(lin(0,-300,0,300,(0,hx('fff6d8')),(1,hx('ffd98a')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
            for e in(-1,1): line(c,[(e*250,-30),(e*(128-46*z),-40)],38,INK); disc(c,e*(118-46*z),-40,34,INK)
            c.set_line_join(1); c.new_path(); c.move_to(-110,-230); c.line_to(110,-230); c.curve_to(112,-150,92-50*z,-90,90-50*z,-40); c.curve_to(92-40*z,20,70,70,46,110); c.line_to(-46,110); c.curve_to(-70,70,-92+40*z,20,-90+50*z,-40); c.curve_to(-92+50*z,-90,-112,-150,-110,-230); c.close_path(); c.set_source(lin(-100,0,100,0,(0,(1,1,1)),(.5,(.92,.95,1)),(1,(.70,.78,.90)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); rrect(c,-122,-256,244,40,10); c.set_source_rgb(.75,.80,.88); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); rrect(c,-40,104,80,40,8); c.set_source_rgb(.3,.6,.95); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); h=30+90*z; rrect(c,-26,146,52,h,24); c.set_source_rgb(.25,.55,1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); c.restore()
    return labs(fdraw(f,d,cm),(t,'MUSCLES!',1420,190,130,GOLD,W_(7,'MUSCLES')-.05,INF))
@shot(cut(8))
def sqz(t,i,a,b):
    T=[W_(8,'SQUEEZE',q)-.08 for q in range(3)]; pl=W_(8,'PLOP')-.05; ru=W_(8,'RUMBLE')-.5; q=t-a; n=sum(t>=z for z in T); s0=T[max(0,n-1)]; wv=-150+640*sm(s0,s0+.38,t) if t<pl else 900; sh=7*math.sin(t*47)*(1 if t>ru else 0); cm=Cam(960+sh,540+sh*.7,1.08+(0 if t<ru else .05)); f=plate(INB,cm,.2)
    y=430+50*n if t<pl else 580+1500*(t-pl)**2+300*(t-pl); f=fdraw(f,lambda c:(pipe(c,t,n*150,wv,sm(pl-.2,pl+.2,t)),ride(c,960,y,1.05,t,.6*math.exp(-((t-s0-.25)/.12)**2)) if y<1500 else None,inset(c,t,i,lp=(-.2,.6) if t<ru else (-.1,.9))),cm); return labs(f,(t,'SQUEEZE!',1420,190,120+18*n,GOLD,T[0],pl),(t,'PLOP!',1420,190,160,(.7,.95,1),pl,ru),(t,'RUMBLE?',960+sh*2,430,190,GOLD,ru,INF))
# ---------- 5-6: the stomach
def soup(c,t,melt,sx=960,sy=0.,sk=1.15,coat=0.,lev=600,churn=1.):
    stomach(c,t,lev,False)
    for q,(X,Y,s,r_) in enumerate(((420,30,1.5,.4),(690,70,1.2,1.4),(1240,24,1.6,2.2),(1500,76,1.2,.2),(560,150,1.0,2.9),(1370,160,1.1,1.1))): u=t*1.1*churn+q; chunk(c,X+70*math.sin(u),lev+Y+28*math.sin(u*1.7),s*max(0,1-melt*(1.12-.05*q)),r_+.7*math.sin(u*.8))
    w=t*2.6; seed(c,sx+60*math.sin(t*.9*churn),lev-46+sy+26*math.sin(w),sk,t,.20*math.sin(t*1.9),coat=coat); stomach(c,t,lev,True)
@shot(cut(9))
def stom(t,i,a,b): mx_=W_(9,'MIXES')-.2; so=W_(9,'SOUP')-.2; cm=Cam(960+14*math.sin(t*4.4),540+10*math.sin(t*5.3),1.05+.012*(t-a)); return labs(fdraw(plate(INB,cm,.2),lambda c:(soup(c,t,.55*sm(mx_,so+.5,t),churn=1.9),inset(c,t,i)),cm),(t,'STOMACH',1160,170,150,WHT,W_(9,'STOMACH')-.1,mx_),(t,'MIX, MIX, MIX!',1160,170,130,GOLD,mx_+.3,so),(t,'SOUP!',1160,170,160,(1,.80,.45),so,INF))
@shot(cut(10))
def melt(t,i,a,b): wi=W_(10,'WILL')-.15; k=sm(wi-.1,wi+.6,t); cm=Cam(960,lerp(540,580,k),lerp(1.05,1.55,k)+.02*(t-a)); return labs(fdraw(plate(INB,cm,.2),lambda c:(soup(c,t,lerp(.5,.92,sm(a,b,t)),sx=960),inset(c,t,i,lp=(0,.9)) if k<.02 else None),cm),(t,'MELT TOO?',960,170,150,GOLD,W_(10,'SEED')-.2,INF))
@shot(cut(11))
def coat(t,i,a,b):
    hc=W_(11,'HARD')-.15; rc=W_(11,'RAINCOAT')-.4; fl=W_(11,'JUST')-.2; cm=cam(t,a,b,(960,560,1.12),(960,560,1.2)); f=plate(INB,cm,.2)
    def d(c):
        if t<fl:
            stomach(c,t,900,False); seed(c,960,610,2.2,t,coat=pop(t,hc)*.95,z=False); [ (lambda u,x:(c.save(),c.translate(x+(x-960)*.9*max(0,u-.45),lerp(-120,860,u) if u<.45 else 321+900*(u-.45)),disc(c,0,0,26,(.98,.86,.45),7),disc(c,-8,-8,7,(1,1,1,.9)),c.restore()))((t*.8+q*.19)%1,960+(q-2.5)*62) for q in range(6)]; stomach(c,t,900,True); k=pop(t,rc,.5)
            if k>.01:   # small raincoat picture
                c.save(); c.translate(1530,560); c.scale(k,k); disc(c,0,0,215,(.75,.90,1),13); c.save(); c.new_path(); c.arc(0,0,208,0,7); c.clip(); [line(c,[(-190+q*56,-220+(t*500+q*131)%440),(-196+q*56,-180+(t*500+q*131)%440)],8,(.30,.60,.95)) for q in range(8)]; boy(c,0,330,.72,t,poses(t,[(0,'open')]),0,(0,0),look2=dict(shirt=((1,.92,.35),(.92,.68,.05)),mid=(.98,.8,.2),hair=None),shadow=0); c.restore(); c.restore()
            inset(c,t,i)
        else: soup(c,t,1,sx=lerp(620,1260,sm(fl,b,t)),lev=640,sk=1.35); inset(c,t,i)
    return labs(fdraw(f,d,cm),(t,'HARD COAT',1180,170,140,GOLD,hc,fl),(t,'FAST ASLEEP',1180,170,130,(.80,.90,1),W_(11,'FAST')-.1,INF))
@shot(cut(12))
def warm(t,i,a,b):
    wa,we,wu=W_(12,'WARM')-.15,W_(12,'WET')-.15,W_(12,'WAKES')-.35; cm=cam(t,a,b,(960,540,1.1),(980,530,1.2)); f=gard(t,cm)
    def pg(c):
        bag(c,0,0,1.0,t); [ (icon(c,q,X,190,.66*pop(t,z)+.001,t)) for q,X,z in((1,-110,wa),(0,110,we))]
    return labs(fdraw(f,lambda c:(C(c,t,i,420,930,.80,[(0,'rest'),(a+.6,'think')],(.9,-.1)),book(c,1350,520,.95,.06,pg),P(c,t,i,860,520,1.5,(.8,.1) if t<wu else (0,0),shadow=935)),cm,rim=RM),(t,'IF IT WAKES UP?',600,150,104,GOLD,wu,INF))
# ---------- 7-8: four things
def board(c,t,t0,ti,marks): 
    for q,n in enumerate(('WATER','WARMTH','AIR','TIME')):
        x=450+q*340; k=pop(t,t0+q*.08)
        if k<.01: continue
        c.save(); c.translate(x,480); c.scale(k,k); rrect(c,-150,-190,300,380,40); c.set_source(lin(0,-190,0,190,(0,(1,1,1)),(1,(.90,.95,1)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); z=pop(t,ti[q])
        if z>.01: icon(c,q,0,-40,1.12*z,t); text(c,n,0,135,(48 if q==1 else 58)*z,((.20,.55,.95),(.95,.55,.10),(.35,.65,.85),(.40,.42,.80))[q],1,0)
        else: text(c,str(q+1),0,-10,150,(.80,.86,.93),1,0)
        m,mt=marks[q] if marks else (None,INF); g=pop(t,mt)
        if g>.01: (tick if m else cross)(c,104,-150,1.25*g)
        c.restore()
@shot(cut(13))
def four(t,i,a,b):
    fo=W_(13,'FOUR')-.35; do=W_(13,'DOES')-.12; ti=[W_(13,w)-.1 for w in('WATER','WARMTH','AIR','TIME')]; cm=cam(t,a,b,(960,540,1.0),(960,540,1.06)); f=gard(t,cm); f=cv2.GaussianBlur(cv2.resize(f,(480,270)),(0,0),4); f=cv2.resize(f,(W,H)) 
    return labs(fdraw(f,lambda c:(board(c,t,fo,ti,None),C(c,t,i,200,1010,.62,[(0,'open'),(fo,'point')],(.8,-.4)),P(c,t,i,1730,790,.90,(-.8,-.5)),seed(c,960,840,.8,t) if t<do else None),cm,rim=RM),(t,'A SEED NEEDS 4 THINGS',960,170,112,WHT,fo,do),(t,'ALL 4 IN A TUMMY?',960,170,120,GOLD,do,INF))
MK=[(1,W_(14,'YES')-.05),(1,W_(14,'YES',1)-.05),(0,W_(15,'AIR')-.05),(0,W_(15,'TIME')-.05)]
@shot(cut(14))
def guess(t,i,a,b):
    ai=W_(14,'AIR')-.15; cm=cam(t,a,b,(960,540,1.0),(990,530,1.1)); f=cv2.resize(cv2.GaussianBlur(cv2.resize(gard(t,cm),(480,270)),(0,0),4),(W,H)); return labs(fdraw(f,lambda c:(board(c,t,0,[0]*4,MK),P(c,t,i,lerp(450,1130,sm(a+.2,ai,t)),820,1.1,(0,-.8) if t<ai+1 else (0,0)),C(c,t,i,200,1010,.62,R0,(.8,-.3))),cm,rim=RM),(t,'AIR? YES OR NO?',1000,170,120,GOLD,ai,INF))
@shot(cut(15))
def noair(t,i,a,b):
    mv=W_(15,'BECAUSE')-.12; cm=cam(t,a,b,(960,540,1.04),(960,540,1.1))
    if t<mv: f=cv2.resize(cv2.GaussianBlur(cv2.resize(gard(t,cm),(480,270)),(0,0),4),(W,H)); return labs(fdraw(f,lambda c:(board(c,t,0,[0]*4,MK),C(c,t,i,200,1010,.62,[(0,'open'),(W_(15,'TIME')-.2,'shrug')],(.8,-.3)),P(c,t,i,1730,790,.90,(-.8,-.5))),cm,rim=RM),(t,'HARDLY ANY AIR',960,170,120,PNK,W_(15,'HARDLY')-.1,W_(15,'NO')-.2),(t,'NO TIME',960,170,130,PNK,W_(15,'NO')-.1,INF))
    return labs(fdraw(plate(INB,cm,.2),lambda c:(soup(c,t,1,sx=lerp(500,1560,sm(mv-.2,b+.3,t)),lev=620,sk=1.2,churn=.4),[(line(c,p,w,col)) for w,col in((40,INK),(22,GOLD)) for p in([(1180,330),(1420,330)],[(1370,280),(1424,330),(1370,380)])],inset(c,t,i)),cm),(t,'KEEPS MOVING',1180,170,130,GOLD,mv+.1,INF))
@shot(cut(16))
def notree(t,i,a,b): wh=W_(16,'WHERE')-.15; cm=cam(t,a,b,(980,540,1.14),(1010,520,1.28)); return labs(fdraw(gard(t,cm),lambda c:(C(c,t,i,640,930,.88,[(0,'cheer'),(wh-.3,'rest')],(.9,-.1)),P(c,t,i,1150,500,1.55,(-.8,-.1) if t<wh else (.2,.5),shadow=935)),cm,rim=RM),(t,'NO TREE!',880,150,140,GR,W_(16,'TREE')-.1,wh-.1),(t,'WHERE NEXT?',900,150,130,GOLD,wh,INF))
# ---------- 9: the wiggly tunnel
@shot(cut(17))
def wig(t,i,a,b):
    g=W_(17,'GOOD')-.2; u=lerp(.06,.93,(t-a)/(b-a)); cm=cam(t,a,b,(960,590,1.02),(960,610,1.1)); f=over(plate(INB,cm,.3),plate(COIL,cm,1.,cv2.BORDER_CONSTANT))
    def d(c):
        x,y,an=at(u); [chunk(c,*at(u-.012*q)[:2],.30,q,(1,.62,.42)) for q in(2,3.4,4.6)]; seed(c,x,y-4,.46,t,z=False)
        if t>g:
            for q in range(34): v=.04+q*.0282; p=((t-g)*.9+q*.37)%1; X,Y,A=at(v); e=1 if q%2 else -1; r=lerp(6,62,p); X-=e*r*math.sin(A); Y+=e*r*math.cos(A); s=15*math.sin(math.pi*p); col=((1,.92,.35),(.55,1,.55),(.60,.90,1))[q%3]; line(c,[(X-s,Y),(X+s,Y)],7,col); line(c,[(X,Y-s),(X,Y+s)],7,col)
        inset(c,t,i,y=165)
    return labs(fdraw(f,d,cm),(t,'INTESTINE',1200,140,120,WHT,W_(17,'INTESTINE')-.1,g),(t,'GOOD THINGS',1200,140,120,GOLD,g,INF))
@shot(cut(18))
def longer(t,i,a,b):
    lo=W_(18,'LONGER')-.35; k=sm(a,lo+.45,t); cm=cam(t,a,b,(960,540,1.0),(960,540,1.07)); f=gard(t,cm); ln=lerp(200,1290,k)
    return labs(fdraw(f,lambda c:(car(c,740,905,1.4),tube(c,[(320+q*ln/60,390+(1-k)*70*math.sin(q*.75)+6*math.sin(q*.4+t*3)) for q in range(61)],1.15),P(c,t,i,1610,640,1.2,(-.8,-.5),shadow=935),[line(c,[(320+z,500),(320+z,560)],9,WHT) for z in(0,840)] if t>lo else None),cm,rim=RM),(t,'LONGER THAN A CAR!',960,190,120,GOLD,lo,INF))
@shot(cut(19))
def folded(t,i,a,b): hw=W_(19,'HOW')-.15; cm=cam(t,a,b,(960,560,1.12),(920,590,1.34)); return labs(fdraw(gard(t,cm),lambda c:(P(c,t,i,1160,540,1.5,(-.9,.3) if t<hw else (-.4,-.1),shadow=935),lens(c,t,i,700,930,.98,lambda c:minicoil(c,0,0,.165),a-1,[(0,'tummy')],(.6,.4) if t<hw else (.9,0))),cm,rim=RM),(t,'HOW DOES IT GET OUT?',960,100,96,GOLD,hw,INF))
# ---------- 10-11: the way out, and not yet
@shot(cut(20))
def out(t,i,a,b):
    dy=W_(20,'ONE')-.2; to=W_(20,'TOILET')-.45; pl=W_(20,'PLOP')-.05
    if t<to:
        cm=cam(t,a,to,(960,560,1.08),(980,550,1.18)); D=['1','2','3']
        return labs(fdraw(gard(t,cm),lambda c:(C(c,t,i,520,930,.88,[(0,'open'),(dy,'point')],(.2,0) if t<dy else (.9,-.1)),P(c,t,i,820,400,1.05,(.1,.2) if t<dy else (.9,.1),shadow=935),[(c.save(),c.translate(1080+q*230,560),c.scale(pop(t,dy+.22*q)+.001,pop(t,dy+.22*q)+.001),rrect(c,-98,-120,196,240,26),c.set_source_rgb(1,1,1),c.fill_preserve(),c.set_source_rgb(*INK),c.set_line_width(11),c.stroke(),rrect(c,-98,-120,196,66,26),c.set_source_rgb(.95,.35,.38),c.fill_preserve(),c.set_source_rgb(*INK),c.stroke(),text(c,n,0,42,150,(.25,.32,.5),1,0),c.restore()) for q,n in enumerate(D)] if t>dy else None),cm,rim=RM),(t,'1 TO 3 DAYS',1310,270,120,GOLD,dy,INF))
    q=t-pl; sh=9*math.sin(q*40)*math.exp(-5*q) if q>0 else 0; cm=Cam(960+sh,560+sh,1.02+.05*(t-to)); f=plate(BATH,cm,1.)
    return labs(fdraw(f,lambda c:(P(c,t,i,460,620,1.4,(.9,0),shadow=950,eyes='auto'),[ (lambda p,x:drop(c,x,lerp(880,760,p)-0,20*math.sin(math.pi*min(1,p+.05)),a=.9))(cl(q*1.6-z*.12),830+z*65) for z in range(5) if 0<q*1.6-z*.12<1] if q>0 else None),cm),(t,'PLOP!',1610,420,150,(.6,.9,1),pl,INF))
@shot(cut(21))
def bye1(t,i,a,b):
    cc=W_(21,'CASE')-.15; cm=cam(t,a,b,(900,560,1.14),(880,560,1.24)); f=plate(BATH,cm,1.); return labs(fdraw(f,lambda c:(P(c,t,i,520,560,1.6,(.3,.1),shadow=950,rot=7*math.sin(t*12) if t<cc else 0,eyes='shut' if t<W_(21,'BYE')-.1 else 'auto'),),cm),(t,'CASE',1600,340,112,GR,cc,INF),(t,'CLOSED!',1600,460,112,GR,W_(21,'CLOSED')-.12,INF))
@shot(cut(22))
def notyet(t,i,a,b):
    on=W_(22,'ONE')-.15; cm=cam(t,a,b,(980,540,1.1),(1010,530,1.22)); return fdraw(gard(t,cm),lambda c:(C(c,t,i,520,930,.88,[(0,'open'),(on,'point')],(.9,-.1)),P(c,t,i,860,430,1.1,(-.8,.2) if t<on else (.9,.1),shadow=935),book(c,1340,540,.98,.05,lambda c:(babytree(c,-20,232,.80*pop(t,on)+.001,t),text(c,'?',150,140,150*pop(t,on+.3),(.92,.35,.35),1,0)),('WHO CAN','PLANT A TREE?'))),cm,rim=RM)
@shot(cut(23))
def notyou(t,i,a,b): so=W_(23,'SO')-.12; cm=cam(t,a,b,(980,530,1.25),(1040,520,1.4)); return labs(fdraw(gard(t,cm),lambda c:(C(c,t,i,660,930,.90,[(0,'rest'),(a+.7,'shrug')],(.9,-.1)),P(c,t,i,1140,510,1.55,(-.9,0) if t<so else (.1,-.6),shadow=935)),cm,rim=RM),(t,'SO WHO?',930,140,140,GOLD,so,INF))
# ---------- 12-13: the clue
@shot(cut(24))
def clue(t,i,a,b):
    no=W_(24,'NOBODY')-.12; ho=W_(24,'HOW')-.15; cm=cam(t,a,b,(900,560,1.05),(1080,480,1.22)); return labs(fdraw(gard(t,cm),lambda c:(wall(c,1010,1900,520,420),babytree(c,1330,524,1.15,t),C(c,t,i,430,930,.80,[(0,'open'),(no,'pointup')],(.2,0) if t<no else (.9,-.7)),P(c,t,i,760,420,1.05,(.9,-.2),shadow=935)),cm,rim=RM),(t,'A CLUE!',560,170,130,GR,W_(24,'CLUE')-.1,no),(t,'HOW DID IT GET UP?',590,130,84,GOLD,ho,INF))
@shot(cut(25))
def berry(t,i,a,b): e=W_(25,'EATS'); pk=sm(e-.25,e,t)*(1-sm(e+.1,e+.35,t)); cm=cam(t,a,b,(900,560,1.2),(880,540,1.34)); return labs(fdraw(gard(t,cm),lambda c:(bush(c,1190,870,1.35,miss=(0,) if t>e+.05 else ()),bird(c,800,750,1.12,t,1,peck=pk,berry=1 if e+.05<t<e+.5 else 0)),cm,rim=RM),(t,'A BERRY',760,220,130,(1,.65,.65),W_(25,'BERRY')-.1,INF))
@shot(W_(25,'IT')-.12)
def flyf(t,i,a,b):
    pl=W_(25,'PLOP')-.1; u=(t-a)/(pl-a); x=lerp(200,1180,u); cm=Cam(960,540,1.05); f=gard(t,Cam(960+(t-a)*150,480,1.05)); q=t-pl; y=300-60*math.sin(u*3.1); X=1170; Y=min(520-30,310+1500*max(0,q)**2+120*max(0,q))
    return labs(fdraw(f,lambda c:(wall(c,840,2000,540,460),seed(c,X,Y,.34,t,.5,z=False) if q>0 else None,bird(c,x,y,.95,t,1,fly=1)),cm,rim=RM),(t,'FAR AWAY',480,470,120,WHT,W_(25,'FAR')-.1,pl),(t,'PLOP!',760,420,150,(.7,.95,1),pl,INF))
@shot(W_(25,'THE')-.12)
def lands(t,i,a,b):
    ti=[W_(25,w)-.12 for w in('WATER','WARMTH','AIR','TIME')]; so=W_(25,'SOMETIMES')-.1; wk=W_(25,'WAKES')-.15; cm=cam(t,a,b,(960,560,1.04),(960,590,1.24)); f=gard(t,Cam(1200,430,1.35)); k=back(cl((t-wk-.25)/.9),1.2) if t>wk+.25 else 0
    def d(c):
        wall(c,-300,2300,760,500); c.save(); c.translate(960,770); c.scale(1,.3); disc(c,0,0,240,(.42,.27,.17),13); disc(c,-30,-30,170,(.55,.37,.24)); c.restore(); seed(c,960,690,1.15,t,awake=sm(wk,wk+.25,t),sprout_=.72*max(0,k)); c.save(); c.translate(960,790); c.scale(1,.3); c.new_path(); c.arc(0,0,240,0,math.pi); c.close_path(); c.set_source_rgb(.42,.27,.17); c.fill(); c.restore()
        if ti[0]<t<wk+9: [(c.save(),c.translate(X,Y),c.scale(pop(t,z)+.001,pop(t,z)+.001),disc(c,0,0,118,(1,1,1),11),icon(c,q,0,0,.88,t),tick(c,84,-78,.8),c.restore()) for q,(X,Y,z) in enumerate(((390,640,ti[0]),(450,370,ti[1]),(1470,370,ti[2]),(1530,640,ti[3]))) if t>z]
        if ti[0]<t<so: [line(c,[(700+q*70,(t*900+q*217)%700-60),(696+q*70,(t*900+q*217)%700-10)],7,(.55,.85,1,.8)) for q in range(8)] if t<ti[1] else None
    return labs(fdraw(f,d,cm,rim=RM),(t,'IT WAKES UP!',960,110,104,GR,wk,INF))
@shot(cut(26))
def itsme(t,i,a,b):
    am=W_(26,'I')-.12; me=W_(26,'ME')-.15; cn=W_(26,'CAN')-.2; q=max(0,t-me); cm=cam(t,a,b,(980,520,1.3),(970,530,1.1)); return labs(fdraw(gard(t,cm),lambda c:(C(c,t,i,520,930,.86,[(0,'rest'),(me,'cheer')],(.9,-.1)),P(c,t,i,1010,520-70*abs(math.sin(q*6))*math.exp(-q*.6),1.6,(-.9,.7) if a+.5<t<a+1.0 else (.9,.7) if a+1.0<=t<am else (0,0),shadow=935,flap=1 if t<me else 1.6),babytree(c,1480,935,1.25*pop(t,cn)+.001,t)),cm,rim=RM),(t,'A BIRD!',1010,150,140,GOLD,W_(26,'BIRD',1)-.15,me),(t,'IT IS ME!',1010,150,150,GR,me,INF))
# ---------- 14: the answer
@shot(cut(27))
def ask(t,i,a,b): cm=cam(t,a,b,(980,540,1.14),(1010,530,1.26)); return labs(fdraw(gard(t,cm),lambda c:(C(c,t,i,650,930,.92,[(0,'rest'),(a+.9,'think')],(.9,-.1)),P(c,t,i,1160,510,1.5,(-.6,0),hat='garden',shadow=935)),cm,rim=RM),(t,'IF YOU SWALLOW A SEED?',960,140,104,GOLD,W_(27,'SWALLOW')-.15,INF))
@shot(cut(28))
def a1(t,i,a,b): wv=wave(t,a+.1,.9); cm=cam(t,a,b,(960,540,1.05),(960,540,1.15)); return labs(fdraw(plate(INB,cm,.2),lambda c:(pipe(c,t,(t-a)*350,wv),ride(c,960,620,1.1,t,.5*math.exp(-((wv-450)/120)**2))),cm),(t,'SQUEEZE',1440,220,130,GOLD,W_(28,'SQUEEZE')-.15,INF))
@shot(W_(28,'A',1)-.12)
def a2(t,i,a,b): cm=cam(t,a,b,(960,540,1.05),(960,560,1.15)); return labs(fdraw(plate(INB,cm,.2),lambda c:soup(c,t,.9,sk=1.4,churn=1.6),cm),(t,'SWIM',960,190,150,(1,.85,.5),W_(28,'SWIM')-.1,INF))
@shot(W_(28,'AND')-.1)
def a3(t,i,a,b): u=lerp(.10,.62,(t-a)/(b-a)); cm=cam(t,a,b,(960,600,1.05),(960,620,1.14)); f=over(plate(INB,cm,.3),plate(COIL,cm,1.,cv2.BORDER_CONSTANT)); return labs(fdraw(f,lambda c:seed(c,*at(u)[:2],.5,t,z=False),cm),(t,'WIGGLY RIDE',960,125,120,WHT,W_(28,'WIGGLY')-.1,INF))
@shot(W_(28,'THEN')-.12)
def a4(t,i,a,b): sa=W_(28,'STILL')-.15; q=t-W_(28,'OUT'); cm=cam(t,a,b,(960,540,1.0),(960,560,1.12)); return labs(fdraw(plate(BATH,cm,1.),lambda c:(P(c,t,i,470,600,1.35,(.9,.1),hat='garden',shadow=950),(disc(c,1500,560,215*pop(t,sa),WHT,12),seed(c,1490,575,1.25*pop(t,sa)+.001,t)) if t>sa else None),cm),(t,'OUT!',1500,300,150,(.6,.9,1),W_(28,'OUT')-.1,sa),(t,'STILL ASLEEP',1590,215,80,(.75,.88,1),sa,INF))
@shot(W_(28,'NO')-.15)
def a5(t,i,a,b): cm=cam(t,a,b,(960,560,1.05),(960,550,1.15)); return labs(fdraw(gard(t,cm),lambda c:(C(c,t,i,720,930,.95,[(0,'open'),(W_(28,'TUMMY')-.2,'cheer')],(.2,0)),P(c,t,i,1200,500,1.35,(-.7,.1),hat='garden',shadow=935)),cm,rim=RM),(t,'NO TREE IN YOUR TUMMY!',960,140,104,GR,W_(28,'TREE')-.15,INF))
# ---------- 15-17: challenge, words, goodbye
@shot(cut(29))
def chal(t,i,a,b):
    pu=W_(29,'PUT')-.2; we=W_(29,'WET')-.15; dr=W_(29,'DRY')-.15; wt=W_(29,'WAIT')-.12; wh=W_(29,'WHICH')-.1; lo=W_(29,'BEANS')-.2
    if t<pu: cm=cam(t,a,pu,(940,560,1.08),(980,550,1.2)); return labs(fdraw(gard(t,cm),lambda c:(C(c,t,i,700,930,.92,[(0,'open'),(W_(29,'GROWN')-.2,'pointup')],(.1,0)),P(c,t,i,1210,480,1.25,(-.8,.1),hat='garden',shadow=935)),cm,rim=RM),(t,'YOUR CHALLENGE',960,150,130,GOLD,W_(29,'CHALLENGE')-.2,W_(29,'WITH')-.15),(t,'WITH A GROWN UP',960,150,124,WHT,W_(29,'WITH')-.1,INF))
    cm=cam(t,pu,b,(960,540,1.0),(960,560,1.1)); f=plate(KIT,cm,1.); n=int(cl((t-wt)/.42,0,3)) if t>wt else 0; _=0
    def d(c):
        kw,kd=pop(t,we),pop(t,dr)
        for X,k,w in((560,kw,1),(1360,kd,0)):
            if k>.01: c.save(); c.translate(X,730); c.scale(k,k); paper(c,0,0,560,260,w); bean(c,0,10-160*(1-sm(0,.4,t-(we if w else dr)-.12)),1.45,t,w); c.restore()
        if t>wh: [text(c,'?',X,520,150*pop(t,wh+.1*q),GOLD,1,.16) for q,X in enumerate((560,1360))]
        if wt<t<wh: k=pop(t,wt); c.save(); c.translate(960,425); c.scale(k,k); disc(c,0,0,118,WHT,12); icon(c,3,0,0,1.15,t*5); c.restore()
    f=fdraw(f,d,cm); return labs(f,(t,'WET',560,250,130,(.6,.88,1),we,wt),(t,'DRY',1360,250,130,(1,.88,.65),dr,wt),(t,'WAIT A FEW DAYS',960,190,124,WHT,wt,wh),(t,'WHICH ONE WAKES UP?',960,190,116,GOLD,wh,lo),(t,'LOOK, DO NOT EAT',960,190,124,(1,.68,.62),lo,INF))
@shot(cut(30))
def bet(t,i,a,b): cm=cam(t,a,b,(1000,530,1.3),(1030,520,1.42)); return fdraw(gard(t,cm),lambda c:(C(c,t,i,650,930,.92,R0,(.9,-.1)),P(c,t,i,1090,540,1.4,(-.2,0) if t<W_(30,'WET')-.2 else (.7,-.4),hat='garden',shadow=935),[disc(c,1235+k_*38,430-k_*20,(10+7*k_),WHT,8) for k_ in range(2)] if t>W_(30,'WET')-.1 else None,(c.save(),c.translate(1430,330),c.scale(pop(t,W_(30,'WET')-.15),pop(t,W_(30,'WET')-.15)),disc(c,0,0,150,WHT,12),bean(c,-22,-22,1.05,t,1,1),c.restore()) if t>W_(30,'WET')-.1 else None),cm,rim=RM)
@shot(cut(31))
def words(t,i,a,b):
    cm=cam(t,a,b,(930,530,1.),(990,545,1.05)); f=cv2.resize(cv2.GaussianBlur(cv2.resize(gard(t,cm),(960,540)),(0,0),5),(W,H)); c=LA.clear()
    def draw(c,j,p,t):
        if j==0: c.set_source(lin(0,-195,0,195,(0,PL),(1,(.88,.42,.48)))); c.paint(); c.save(); c.scale(.40,.40); c.translate(-960,-540); pipe(c,t,t*200,wave(t,a,1.4)); ride(c,960,600,1.1,t); c.restore()
        elif j==1: c.set_source(lin(0,-195,0,195,(0,hx('ffe9c8')),(1,hx('ffc68a')))); c.paint(); bag(c,18,22,1.02+.05*math.sin(t*5),t); disc(c,60,40,11,(1,.86,.6)); disc(c,20,62,8,(1,.86,.6)); disc(c,70,-10,8,(1,.86,.6))
        else: c.set_source(lin(0,-195,0,195,(0,hx('bfeaf6')),(1,hx('8fd070')))); c.paint(); seed(c,0,96,.74,t,awake=1,sprout_=max(.35,p))
    vocab(c,t,a,[('SWALLOW','food goes down','d9485f',W_(31,'SWALLOW')),('STOMACH','mixes your food','e8841b',W_(31,'STOMACH')),('SPROUT','a baby plant','3c9a3f',W_(31,'SPROUT'))],draw); return over(f,LA.arr())
@shot(cut(32))
def bye(t,i,a,b):
    cm=cam(t,a,b,(900,560,1.22),(960,540,1.0)); f=wood(t,cm,0,.6,(1500,430)); w=sm(a+.3,a+.7,t); mo,ta=moth(i,t,'cap'); ar=poses(t,[(0,'open'),(a+.3,'wave')]); ar=[ar[0],[ar[1][0],ar[1][1]+24*math.sin(t*10)*w]]; u=(t-a)*1.7; k=sm(a+.2,a+.8,t)
    return labs(fdraw(f,lambda c:(sprout(c,1130,935,.9,cl((t-a-1.2)/1.2),t),boy(c,700,930,.92,t,ar,mo,(.15,0),talk=ta*.4),P(c,t,i,1320+150*math.sin(u)*k,560-60*(1-math.cos(u))*k,1.1,(0,0),hat='garden')),cm,tint=(.92,.86,.94),rim=((.4,.7,1),6,3)),(t,'See you next time!',960,150,116,WHT,W_(32,'SEE')-.1,INF))
SH.sort(key=lambda q:q[0]); BR_=(four,guess,noair,words,out,bye1,chal,a4)
CUTS=[]; bright=[]
for _k,(_a,_f) in enumerate(SH):
    _b=SH[_k+1][0] if _k+1<len(SH) else TOTAL
    def _w(t,i,_f=_f,_a=_a,_b=_b):
        INSQ.clear(); f=_f(t,i,_a,_b); return fdraw(f,lambda c:_inset(c,*INSQ[0][0],**INSQ[0][1]),None) if INSQ else f
    CUTS.append((_a,_w)); bright.append(_w) if _f in BR_ else None
P1='pop'; SFX=[(P1,W_(l,w)+o,.28) for l,w,o in((0,'WILL',0),(0,'TREE',-.2),(1,'COME',-.1),(2,'SECRET',-.15),(2,'PLANT',-.1),(2,'WHO',-.1),(3,'DETECTIVE',-.1),(4,'MAGIC',-.3),(6,'FOOD',-.1),(6,'SOMETHING',-.1),(7,'MUSCLES',0),(7,'LIKE',-.15),(9,'STOMACH',-.1),(11,'HARD',-.1),(11,'RAINCOAT',-.35),(12,'WARM',-.1),(12,'WET',-.1),(13,'WATER',-.05),(13,'WARMTH',-.05),(13,'AIR',-.05),(13,'TIME',-.05),(13,'DOES',-.1),(14,'AIR',-.1),(16,'WHERE',-.1),(17,'INTESTINE',-.1),(18,'LONGER',-.3),(19,'HOW',-.1),(20,'ONE',-.15),(20,'ONE',.07),(20,'ONE',.29),(22,'ONE',-.1),(23,'SO',-.1),(24,'CLUE',-.1),(24,'HOW',-.1),(25,'WATER',-.1),(25,'WARMTH',-.1),(25,'AIR',-.1),(25,'TIME',-.1),(26,'BIRD',0),(27,'SWALLOW',-.1),(28,'SQUEEZE',-.1),(28,'SWIM',-.1),(28,'WIGGLY',-.1),(29,'WET',-.1),(29,'DRY',-.1),(29,'WAIT',-.1),(29,'WHICH',-.1),(31,'SWALLOW',-.1),(31,'STOMACH',-.1),(31,'SPROUT',-.1))]
SFX+=[('gulp',W_(0,'GULP')+.42,.45),('drip',W_(8,'PLOP')-.05,.4),('rumble',W_(8,'RUMBLE')-.5,.4),('rumble',W_(9,'MIXES')-.2,.16),('shim',W_(17,'GOOD')-.15,.16),('ding',MK[0][1],.22),('ding',MK[1][1],.22),('click',MK[2][1],.5),('click',MK[3][1],.5),('drip',W_(20,'PLOP')-.05,.45),('flush',W_(20,'PLOP')+.35,.2),('ding',W_(21,'CASE')-.1,.2),('drip',W_(25,'PLOP')-.1,.4),('shim',W_(25,'WAKES')-.1,.18),('ding',W_(26,'ME')-.1,.24),('ding',W_(28,'NO')-.05,.2),('gulp',W_(28,'SQUEEZE')-.05,.25)]+[('gulp',W_(8,'SQUEEZE',q)-.05,.3) for q in range(3)]
if __name__=='__main__': ep.main(CUTS,SFX,bright=tuple(bright))
