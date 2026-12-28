"""LOOPS. Main loop: what if you never slept? Long loop: who works in your head at night?
line | opens | closes
0 | MAIN: what if you never slept? |            1 | why does everybody go to bed? |      2 | LONG: who works in there in secret? |
6 | why did the tower fall? | 8: a tired brain is slow       10 | why so grumpy? | 11: no sleep       11 | what does sleep do? | 12-20 LONG: the night crew
13 | what is the blue one doing? | 14: sorting    15 | if she never comes? | 16: new things get lost    17 | who has the mop? | 18: washing (scientists think)
19 | why a ruler? | 20: growth hormone in deep sleep     21 | do animals need it too? | 22-24: koala, ant, penguin     26 | can anybody really never sleep? | 27-28: no
29 | reminder of MAIN | 30 MAIN: slow, grumpy, crew cannot work; sleep comes back     31 | how much? | 9-12 hours     32 | the task |    36 | teaser: dancing raisins (planned)
Facts: KidsHealth/Nemours (attention, mood, growth in deep sleep, learning), UPMC (9-12 h for 6-12 y, more for younger), NICHD (hormones, may clear toxins), CBC (koala 18-22 h, ants about 250 one-minute naps), Nature Conservancy (penguin naps of seconds, 10,000 a day)."""
from props_night import *; from props_ant import ant,meadow; import props_seed as PS
c_,p_='cap','pip'
L=[(c_,"What if you never slept? No bedtime. You could play all night long!"),(p_,"Yes! More time to play! But why does everybody else go to bed?"),(c_,"Let us find out. Tonight, we will pretend to stay awake. And listen. Somebody is working in here, in secret."),(p_,"In your head? Who is it?"),
(c_,"We will meet them later. Look at the clock. Nine o'clock, and I feel great!"),(p_,"Midnight! Let us build a tower!"),(c_,"Easy! One block, two blocks, three blocks, and, oops."),(p_,"It fell! But you are so good at towers."),(c_,"When you are tired, your brain gets slow. It is hard to think, and hard to look carefully."),
(p_,"Three o'clock. Cap, that is not your cap. That is a sock!"),(c_,"Hey! It is not funny! Oh. Sorry, Pip. Why am I so grumpy?"),(p_,"Because you did not sleep! Being tired makes your feelings wobbly. So what does sleep do for us?"),(c_,"Time to meet the secret workers. Close your eyes, and come inside. Meet the night crew!"),
(p_,"Ooh! They have little hats! What is the blue one doing?"),(c_,"She is sorting your day. Every new thing you learned goes on a shelf, so you can find it again. That is how sleep helps you remember."),(p_,"And what if she never comes to work?"),(c_,"Then new things get lost more easily. Look, today's new word is still on the floor!"),
(p_,"And who is this, with the mop?"),(c_,"Scientists think that sleep helps your brain wash itself. Splish, splash! Fresh for the morning."),(p_,"One more! Why does the green one have a ruler?"),(c_,"Because sleep helps you grow! When you sleep deeply, your body sends out a message. It says, grow!"),
(p_,"And who makes the dreams?"),(c_,"That is still a mystery! Scientists are not sure why we dream. But in your brightest dreams, your eyes zoom around behind your eyelids!"),
(p_,"So the night crew sorts, washes, and helps us grow. But do animals sleep too?"),(c_,"They do! A koala sleeps about twenty hours a day."),(p_,"Twenty? And what about a tiny ant?"),(c_,"An ant takes lots of little naps. Each one is only about a minute. And some penguins nap for just four seconds, thousands of times a day."),
(p_,"Four seconds? One, two, three, four. Good morning!"),(c_,"So, can anybody really never sleep?"),(p_,"I can! I am not even a little bit, zzz."),(c_,"See? When you are very tired, sleep comes all by itself. You cannot stay awake forever."),
(p_,"Oh! So, what if you never slept?"),(c_,"You would be slow, and grumpy, and your night crew could not do its work. But do not worry. Sleep always comes back."),(c_,"Children from six to twelve need about nine to twelve hours every night. Smaller children need even more."),
(c_,"Here is a challenge for you! At bedtime, tell somebody one new thing you learned today. Do you still know it in the morning?"),(p_,"I learned that ants take naps!"),(c_,"Three words to learn: tired, remember, and grow."),(c_,"Good night, explorers. See you next time!"),(p_,"Next time: what happens if you drop raisins into fizzy water? They start to dance!")]
S,E,TOTAL=load('what_if_you_never_slept_v7',L,lead=.35,extra={6:.5,12:.4,29:.5,37:.4},tail=2.2)
RN=((1,.80,.62),-4,3); NT=(1,.90,.90)
def room(t,cm,fn,lamp=1.): f=plate(BEDR,cm,.6); x,y=cm.pt(1690,560,.8); f=glow(f,x,y,620,(110,190,255),.40*lamp); return fdraw(f,fn,cm,rim=RN,tint=NT)
def bigbed(c): sidebed(c,1640,925,1.0)
@shot(0)
def ask(t,i,a,b):
    pl=W_(0,'PLAY')-.15; n=W_(0,'NEVER')-.1; cm=cam(t,a,b,(980,540,1.14),(960,550,1.03)); r=random.Random(4)
    def d(c):
        bigbed(c)
        for q in range(4):
            u=max(0,t-pl-.12*q); X=[420,1180,1330,300][q]; Y=890-(abs(math.sin(u*4.2))*150 if u>0 else 0); block(c,X,Y,.8,q,.25*math.sin(u*5+q))
        C(c,t,i,800,930,.95,[(0,'open'),(W_(0,'BEDTIME')-.1,'shrug'),(pl,'cheer')],(.1,0),hop=36*abs(math.sin((t-pl)*6)) if t>pl else 0); P(c,t,i,1130,470,1.05,(-.8,.1),shadow=935)
    return labs(room(t,cm,d),(t,'NEVER SLEPT?',960,130,140,GOLD,n,W_(0,'NO')-.1),(t,'NO BEDTIME!',960,130,140,(.6,.95,1),W_(0,'NO')-.1,pl),(t,'PLAY ALL NIGHT!',960,130,130,(1,.65,.8),pl,INF))
@shot(cut(1))
def pipyes(t,i,a,b): cm=cam(t,a,b,(1010,480,1.35),(1040,470,1.45)); return room(t,cm,lambda c:(bigbed(c),C(c,t,i,660,930,.95,[(0,'cheer')],(.9,-.2)),P(c,t,i,1080,480,1.5,(0,-.1),rot=8*math.sin(t*8),shadow=935)))
@shot(W_(1,'BUT')-.12)
def street(t,i,a,b):
    cm=cam(t,a,b,(900,560,1.05),(1040,560,1.12)); f=plate(TOWN,cm,.5)
    return labs(fdraw(f,lambda c:([house(c,x,925,s,q,1-sm(a+.5+.42*z,a+.65+.42*z,t),t) for z,(x,s,q) in enumerate(HOUSES)],P(c,t,i,760,300,.95,(.5,.6)),zzz(c,1370,430,t,1.4) if t>a+2 else None),cm),(t,'WHY GO TO BED?',800,130,120,GOLD,W_(1,'BED')-.4,INF))
@shot(cut(2))
def secret(t,i,a,b):
    li=W_(2,'LISTEN')-.1; se=W_(2,'SOMEBODY')-.1; cm=cam(t,a,b,(940,540,1.10),(960,500,1.32)); k=pop(t,se,.6)
    def d(c):
        bigbed(c); C(c,t,i,700,930,.95,[(0,'open'),(li,'think')],(.2,-.1) if t<li else (.5,-.9)); P(c,t,i,1010,560,1.05,(-.9,-.2),shadow=935)
        if k>.01:
            [disc(c,800+q*55,430-q*45,12+q*7,(1,1,1),6) for q in range(3)]; c.save(); c.translate(1130,235); c.scale(k,k); oval(c,0,0,250,135,(1,.97,.85),11); c.save(); c.scale(250,135); c.new_path(); c.arc(0,0,.97,0,7); c.restore(); c.clip()
            for q,z in enumerate(('sort','wash','grow')): c.push_group(); crew(c,-125+q*125,112,.68,t+q,z,(-.4+.5*math.sin(t*7+q),.3)); g=c.pop_group(); c.set_source_rgb(.16,.14,.34); c.mask(g)
            text(c,'?',0,-72,84,GOLD,1,.2); c.restore()
    return room(t,cm,d)
@shot(cut(3))
def inhead(t,i,a,b): cm=cam(t,a,b,(790,480,1.55),(800,480,1.68)); return room(t,cm,lambda c:(C(c,t,i,700,930,.95,[(0,'shrug')],(.9,-.4)),P(c,t,i,980,420,1.2,(-1,.1),shadow=935)))
@shot(cut(4))
def nine(t,i,a,b):
    n=W_(4,'NINE')-.15; cm=cam(t,a,b,(940,540,1.05),(980,520,1.15)); return labs(room(t,cm,lambda c:(bigbed(c),clock(c,1080,250,1.05*(1+.12*math.exp(-4*max(0,t-n))*(t>n)),21-12),C(c,t,i,720,930,.92,[(0,'rest'),(W_(4,'LOOK')-.1,'pointup'),(W_(4,'GREAT')-.2,'cheer')],(.1,0) if t<W_(4,'LOOK') else (.8,-.8) if t<W_(4,'GREAT')-.2 else (.1,-.1)),P(c,t,i,400,480,1.05,(.9,-.1),shadow=935))),(t,"9 O'CLOCK",1580,200,110,GOLD,n,INF))
TX=1010
@shot(cut(5))
def midnight(t,i,a,b): cm=cam(t,a,b,(980,540,1.12),(990,560,1.2)); return labs(room(t,cm,lambda c:(clock(c,1080,250,1.05,12),[block(c,x,882,.82,q,0) for q,x in enumerate((880,1160,1290))],C(c,t,i,620,930,.92,[(0,'rest'),(a+.7,'open')],(.8,-.2)),P(c,t,i,1420,500,1.25,(-.6,.2),shadow=935)),.8),(t,'MIDNIGHT',1590,190,110,(.7,.85,1),W_(5,'MIDNIGHT')-.1,INF))
@shot(cut(6))
def tower(t,i,a,b):
    T=[W_(6,'BLOCK')-.1,W_(6,'BLOCKS')-.1,W_(6,'BLOCKS',1)-.1]; o=W_(6,'OOPS')-.25; cm=cam(t,a,b,(930,560,1.12),(980,560,1.22))
    def d(c):
        C(c,t,i,700,930,.92,[(0,'open')]+[(q-.25,'point') for q in T]+[(o,'shrug')],(.9,.1) if t<o else (.8,.6),eyes='tired'); P(c,t,i,1420,470,1.1,(-.9,.3),shadow=935)
        for q,t0 in enumerate(T):
            if t<t0-.3: block(c,1180+q*0,882,.01,q)
            else:
                u=cl((t-t0+.3)/.3); x,y=TX+(0,22,-18)[q]+(6*math.sin(t*7)*(q>0) if t>T[2] else 0),lerp(420,872-q*108,u*u); v=max(0,t-o)
                if v>0: x+=(60,190,-60)[q]*min(1,v/.55)*1.4; y=min(872,y-(260*v if q else 60*v)+1500*v*v)
                block(c,x,y,1.0,q,(.4,2.4,-1.7)[q]*min(1,v/.55))
    return labs(room(t,cm,d,.7),(t,'OOPS!',1010,170,160,(1,.6,.55),o+.1,INF))
@shot(cut(7))
def fell(t,i,a,b): cm=cam(t,a,b,(1000,560,1.25),(1020,540,1.34)); return room(t,cm,lambda c:(C(c,t,i,700,930,.92,R0,(.8,.3),eyes='tired',frown=True),block(c,900,872,1,2,-1.7),block(c,1095,872,1,0,.0),block(c,1275,872,1,1,1.57),P(c,t,i,1130,560,1.35,(-.7,0),shadow=935)),.7)
@shot(cut(8))
def slow(t,i,a,b):
    s=W_(8,'SLOW')-.2; l_=W_(8,'LOOK')-.2; cm=cam(t,a,b,(960,540,1.05),(960,550,1.14)); f=plate(INP,cm,.3)
    def d(c):
        c.set_source(lin(0,860,0,1215,(0,hx('5a3f90')),(1,hx('33225c')))); c.rectangle(-300,860,2600,500); c.fill(); line(c,[(-300,860),(2300,860)],11,INK); brain(c,960,560,1.45,t*.6,'sleep' if t%3<1.3 else 'sad',0,-.0,0,(0,.4)); snail(c,lerp(250,560,(t-a)/(b-a)),925,1.15,t); C(c,t,i,1560,960,.80,[(0,'think')],(-.8,-.2),eyes='tired',d=-1)
    return labs(fdraw(f,d,cm,rim=RN),(t,'SLOW BRAIN',960,130,130,GOLD,s,l_),(t,'HARD TO LOOK',960,130,120,(.7,.9,1),l_,INF))
@shot(cut(9))
def three(t,i,a,b):
    n=W_(9,'CAP')-.2; so=W_(9,'SOCK')-.2; k=sm(n-.2,n+.4,t); cm=Cam(lerp(1040,800,k),lerp(500,470,k)+4*math.sin(t),lerp(1.2,1.42,k)); return labs(room(t,cm,lambda c:(clock(c,1080,250,1.05,3),C(c,t,i,700,930,.92,[(0,'rest')],(.3,-.1),eyes='tired'),sock(c,700,930,.92,t),P(c,t,i,1080,560,1.2,(-.9,-.4),shadow=935)),.6),(t,"3 O'CLOCK",1420,180,110,GOLD,W_(9,'THREE')-.1,n),(t,'A SOCK!',1330,190,140,(1,.6,.7),so,INF))
@shot(cut(10))
def grumpy(t,i,a,b):
    so=W_(10,'OH')-.15; w=W_(10,'WHY')-.15; k=1-sm(so,so+.4,t); cm=cam(t,a,b,(820,500,1.40),(850,500,1.25)); sh=7*math.sin(t*40)*(k>.5)
    def d(c): C(c,t,i,700+sh,930,.92,[(0,'both'),(so,'rest'),(w,'shrug')],(.4,0) if t<so else (.8,-.1),eyes='tired',frown=True); sock(c,700+sh,930,.92,t); storm(c,1010,250,1.25*max(.01,pop(t,a+.2)),t) if t<so+.2 or t>w else None; P(c,t,i,1130,lerp(520,600,k),1.1,(-.8,0),shadow=935)
    return labs(room(t,cm,d,.6),(t,'GRUMPY',1180,190,140,(1,.6,.55),W_(10,'GRUMPY')-.15,INF))
FC=[(1,.85,.3),(.55,.8,1),(1,.6,.55)]
@shot(cut(11))
def wobbly(t,i,a,b):
    fe=W_(11,'FEELINGS')-.3; so=W_(11,'SO')-.15; cm=cam(t,a,b,(960,520,1.10),(990,500,1.2))
    def d(c):
        bigbed(c); C(c,t,i,560,930,.90,[(0,'rest'),(so,'think')],(.8,-.1),eyes='tired'); P(c,t,i,890,520,1.35,(-.4,0) if t<so else (.2,-.3),shadow=935)
        for q in range(3):
            k=pop(t,fe+.18*q)
            if k<.02: continue
            x,y=1190+q*200,400+34*math.sin(t*3.5+q*2); c.save(); c.translate(x,y); c.rotate(.35*math.sin(t*4.2+q*1.7)); c.scale(k,k); disc(c,0,0,80,FC[q],11); [disc(c,e*27,-14,10,INK) for e in(-1,1)]; c.new_path(); c.arc(0,12 if q!=1 else 52,30,(.12 if q!=1 else 1.15)*math.pi,(.88 if q!=1 else 1.85)*math.pi) if q!=2 else (c.move_to(-28,36),c.line_to(28,28)); st(c,10); [line(c,[(e*14,-42),(e*44,-56)],9,INK) for e in(-1,1)] if q==2 else None; c.restore()
    return labs(room(t,cm,d,.6),(t,'WOBBLY FEELINGS',1370,140,86,GOLD,fe,so),(t,'WHAT DOES SLEEP DO?',960,130,110,(.7,.9,1),so,INF))
@shot(cut(12))
def tobed(t,i,a,b):
    cl_=W_(12,'CLOSE')-.1; co=W_(12,'COME')-.1; k=sm(co,b,t)**1.5; cm=Cam(960,lerp(540,430,k),lerp(1.12,2.6,k)); f=plate(BEDR,Cam(960,540,1.35),.6)
    f=fdraw(f,lambda c:(bedfront(c,t,960,1130,1.3,lambda c:C(c,t,i,960,1130,1.3,R0,(.0,0),eyes='tired' if t<cl_+.3 else 'shut',shadow=0)),P(c,t,i,1500,360,1.1,(-.8,.3),eyes='auto' if t<cl_+.3 else 'shut')),cm,rim=RN,tint=NT); return glow(f,W/2,cm.pt(960,480)[1],900,(255,190,220),1.1*k)
@shot(W_(12,'MEET',1)-.12)
def crewin(t,i,a,b):
    cm=cam(t,a,b,(960,600,1.3),(960,560,1.12)); f=over(plate(INP,cm,.3),plate(SHELF,cm,.8)); f=fdraw(f,lambda c:[crew(c,560+q*400,930,1.75,t+q,z,(-.9+.4*math.sin(t*8+q),-.9+.4*math.cos(t*8+q)),hop=40*abs(math.sin(t*6+q))) for q,z in enumerate(('sort','wash','grow'))],cm,rim=RN); return labs(f,(t,'THE NIGHT CREW!',960,150,140,GOLD,W_(12,'NIGHT')-.15,INF))
LOW=((560,3),(790,1))
def filled(c,n,rows=((330,0),(560,3),(790,1))):
    for y,z0 in rows: [memo(c,80+q*175,y,.98,q+z0) for q in range(11) if (q*7+z0*5)%11<n]
@shot(cut(13))
def hats(t,i,a,b):
    bl=W_(13,'BLUE')-.2; k=sm(bl-.3,bl+.4,t); cm=Cam(lerp(900,1010,k),lerp(560,580,k),lerp(1.1,1.32,k)); f=over(plate(INP,cm,.3),plate(SHELF,cm,1.)); return fdraw(f,lambda c:(filled(c,6),P(c,t,i,730,520,1.35,(.8,.4)),crew(c,1190,930,1.5,t,'sort',(.5,-.5),(.5,-.3),hold=lambda c,x,y:memo(c,x+18,y+20,.8,1)),crew(c,360,930,1.15,t+1,'wash',(.6,.2),hold=mop),crew(c,1660,930,1.15,t+2,'grow',(.6,-.3),(-.4,0),hold=ruler)),cm,rim=RN)
@shot(cut(14))
def sorting(t,i,a,b):
    T=[W_(14,'DAY')-.1,W_(14,'NEW')-.1,W_(14,'SHELF')-.15]; x0=[620,970,1320]; cm=cam(t,a,b,(900,520,1.12),(1050,540,1.2)); f=over(plate(INP,cm,.3),plate(SHELF,cm,1.)); q=sum(t>z+.35 for z in T); X=[lerp(300,x0[0],sm(a,T[0]-.2,t)),lerp(x0[0],x0[1],sm(T[0]+.5,T[1]-.15,t)),lerp(x0[1],x0[2],sm(T[1]+.5,T[2]-.2,t)),lerp(x0[2],1420,sm(T[2]+.5,T[2]+1.2,t))][q]; z=min(q,2); rt=t>T[2]+.5
    up=max(math.sin(math.pi*cl((t-T[k]+.35)/.8)) for k in range(3)); re=W_(14,'REMEMBER')-.2
    def d(c):
        filled(c,5,((790,1),))
        for k in range(3):
            if t>T[k]+.1: memo(c,x0[k]+20,560-(0 if t>T[k]+.3 else 14),1.12*(1+.25*math.exp(-5*max(0,t-T[k]-.1))),(1,3,5)[k])
        crew(c,X,930-60*up,1.65,t,'sort',(.5,-.3-1.1*up),(.4,-.6*up),walk=t*11 if up<.05 and q<3 else None,mouth=0,hold=(lambda c,x,y:memo(c,x+8,y+4,.72,(1,3,5)[z])) if q<3 and t<T[z]+.1 else None); C(c,t,i,1730,930,.78,[(0,'point' if 0 else 'open')],(-.8,-.1),d=-1)
    return labs(fdraw(f,d,cm,rim=RN),(t,'SORTING YOUR DAY',900,150,116,(.6,.85,1),T[0]-.3,re),(t,'REMEMBER',960,150,140,GOLD,re,INF))
def mess(c,t): [memo(c,x,y,s,z,r) for x,y,s,z,r in((520,940,1.1,0,-.5),(700,925,1.0,2,.3),(1330,935,1.05,1,.8),(1530,925,1.,4,-.3))]
@shot(cut(15))
def nocrew(t,i,a,b): cm=cam(t,a,b,(980,540,1.1),(980,560,1.22)); f=over(plate(INP,cm,.3),plate(SHELF,cm,1.)); f=fdraw(f,lambda c:(filled(c,2,LOW),mess(c,t),P(c,t,i,1000,560,1.4,(-.6,.5),shadow=935)),cm,rim=RN); return cv2.convertScaleAbs(f,alpha=.82)
@shot(cut(16))
def lost(t,i,a,b): lo=W_(16,'LOOK')-.15; k=sm(lo-.1,lo+.5,t); cm=Cam(lerp(940,1010,k),lerp(540,640,k),lerp(1.1,1.28,k)); f=over(plate(INP,cm,.3),plate(SHELF,cm,1.)); return labs(fdraw(f,lambda c:(filled(c,2,LOW),mess(c,t),memo(c,1020,945,1.6,3,.12+.06*math.sin(t*3)),C(c,t,i,760,930,.80,[(0,'shrug'),(lo,'point')],(.2,0) if t<lo else (.8,.8)),P(c,t,i,1530,560,1.,(-.6,.7),shadow=935)),cm,rim=RN),(t,'LOST!',960,150,140,(1,.6,.55),W_(16,'LOST')-.15,lo),(t,'NEW WORD',1100,150,110,GOLD,W_(16,'WORD')-.15,INF))
def washfloor(c): c.set_source(lin(0,880,0,1215,(0,hx('8fe0ee')),(1,hx('3a8fb8')))); c.rectangle(-300,880,2700,500); c.fill(); line(c,[(-300,880),(2400,880)],11,INK); [oval(c,x,960+20*(x%3),150,18,(1,1,1,.35)) for x in(200,700,1250,1700)]
@shot(cut(17))
def mopper(t,i,a,b): cm=cam(t,a,b,(960,560,1.15),(1000,570,1.25)); f=plate(INA,cm,.3); return fdraw(f,lambda c:(washfloor(c),bubbles(c,t,0,1900,980,60),crew(c,1180+70*math.sin(t*5),940,2.1,t,'wash',(.4,.25+.2*math.sin(t*5)),(-.5,-.2),hold=mop),P(c,t,i,680,480,1.3,(.8,.4),shadow=945)),cm,rim=RN)
@shot(cut(18))
def washing(t,i,a,b):
    sp=W_(18,'SPLISH')-.1; fr=W_(18,'FRESH')-.15; cm=cam(t,a,b,(960,540,1.06),(960,560,1.15)); f=plate(INA,cm,.3); on=cl((t-W_(18,'WASH')+.1)/.3)*(1-sm(fr-.2,fr+.1,t))
    def d(c):
        washfloor(c); line(c,[(1130,-200),(1130,150)],44,INK); line(c,[(1130,-200),(1130,150)],24,(.8,.85,.95)); poly(c,[(1090,140),(1170,140),(1290,225),(970,225)],lin(970,0,1290,0,(0,WHT),(1,(.6,.7,.85))),12); brain(c,1130,620,1.25,t,'happy',0,.9 if t>sp else .3,0,(0,-.4)); r=random.Random(5)
        for q in range(46): p=(t*1.5+r.random())%1; x=r.uniform(985,1275); y=235+p*(700+0*q); line(c,[(x+(x-1130)*p*.5,y),(x+(x-1130)*p*.5,y+34)],9,(.80,.97,1,.9*on)) if on>.02 and y<900 else None
        bubbles(c,t,850,1420,900,300,18,4); crew(c,1540+40*math.sin(t*6),940,1.45,t,'wash',(.4,.25+.2*math.sin(t*6)),(-.6,-.3),hold=mop); C(c,t,i,480,930,.88,[(0,'open'),(sp,'cheer'),(fr,'open')],(.8,-.2))
        if t>fr: [star5(c,1130+300*math.cos(q*1.05+.3),600+230*math.sin(q*1.05+.3),34*pop(t,fr+.05*q),(1,.95,.5),t+q,7) for q in range(6)]
    return labs(fdraw(f,d,cm,rim=RN),(t,'SCIENTISTS THINK...',520,140,84,WHT,W_(18,'SCIENTISTS')-.1,W_(18,'WASH')-.15),(t,'WASH!',560,170,150,(.7,.97,1),W_(18,'WASH')-.15,fr),(t,'FRESH!',560,170,150,GOLD,fr,INF))
def chart(c,x): rrect(c,x-70,150,140,790,18); c.set_source_rgb(1,.96,.82); c.fill_preserve(); st(c,12); [ (line(c,[(x-62,930-q*65),(x-(10 if q%2 else -10),930-q*65)],7,INK)) for q in range(1,12)]
def shopfloor(c): c.set_source(lin(0,905,0,1215,(0,hx('d98a4a')),(1,hx('8a4a2c')))); c.rectangle(-300,905,2700,500); c.fill(); line(c,[(-300,905),(2400,905)],11,INK)
@shot(cut(19))
def rulerq(t,i,a,b): cm=cam(t,a,b,(980,560,1.18),(1030,560,1.28)); f=plate(ING,cm,.3); return fdraw(f,lambda c:(shopfloor(c),chart(c,1560),crew(c,1190,935,2.1,t,'grow',(.4,-.6),(-.4,-.1),hold=ruler),P(c,t,i,730,470,1.35,(.8,.3),shadow=940)),cm,rim=RN)
def horn(c,x,y): poly(c,[(x-6,y-16),(x+110,y-66),(x+110,y+50),(x-6,y+6)],(1,.45,.45),9); oval(c,x+110,y-8,17,58,(1,.8,.75),8)
@shot(cut(20))
def growing(t,i,a,b):
    ms=W_(20,'MESSAGE')-.2; g=W_(20,'GROW',1)-.1; k=1+.13*back(cl((t-g)/.6)); cm=cam(t,a,b,(980,540,1.04),(1010,540,1.12)); f=plate(ING,cm,.3)
    def d(c):
        shopfloor(c); chart(c,1420); C(c,t,i,1190,930,.92*k,[(0,'rest'),(g,'cheer')],(-.2,0)); y=930-560*.92*k; line(c,[(1180,y),(1440,y)],16,INK); line(c,[(1180,y),(1440,y)],8,(.95,.3,.35)); crew(c,520,935,1.8,t,'grow',(.4,-.25),(.6,-.2),mouth=.6 if t>g else 0,hold=horn if t>ms else ruler)
        if t>ms: 
            for q in range(4): p=((t-ms)*.8+q*.25)%1; c.new_path(); c.arc(740,740,60+260*p,-.5,.5); c.set_line_cap(1); c.set_source_rgba(1,1,1,.9*(1-p)); c.set_line_width(12); c.stroke()
    return labs(fdraw(f,d,cm,rim=RN),(t,'SLEEP HELPS YOU GROW',830,130,100,WHT,W_(20,'GROW')-.2,ms),(t,'GROW!',700,190,200,(.65,1,.55),g,INF))
DRM=sets.sky((0,hx('6a5fe0')),(.5,hx('ff9ad0')),(1,hx('ffe0a0'))); CLD=sets.cloud_layer(((100,420,1.2,.95),(900,260,1.0,.9),(1700,380,1.3,.95),(400,900,1.6,1.),(1300,960,1.8,1.),(1950,860,1.2,1.)),(1,.97,1.),(.86,.70,.95))
@shot(cut(21))
def whodream(t,i,a,b): cm=cam(t,a,b,(960,540,1.15),(980,530,1.25)); f=over(plate(INP,cm,.3),plate(SHELF,cm,.8)); return labs(fdraw(f,lambda c:([crew(c,1080+q*240,930,1.2,t+q,z,(-.2+.3*math.sin(t*3+q),.5),(-.4,-.3)) for q,z in enumerate(('sort','wash','grow'))],P(c,t,i,640,500,1.5,(.7,.2),shadow=935)),cm,rim=RN),(t,'DREAMS?',1200,190,140,(1,.75,.95),W_(21,'DREAMS')-.2,INF))
@shot(cut(22))
def dream(t,i,a,b):
    ey=W_(22,'EYES')-.3; cm=cam(t,a,b,(940,540,1.02),(980,540,1.12)); f=plate(DRM,cm,.1); f=over(f,plate(CLD,Cam(960+((t-a)*60),540,cm.z),.5))
    def d(c):
        [star5(c,(q*290-(t-a)*90)%2300-150,120+(q*173)%420,20+8*math.sin(t*4+q),(1,.95,.6),t+q,6) for q in range(9)]
        if t<ey:
            y=600+34*math.sin(t*2.2); C(c,t,i,900,y+150,.72,[(0,'open'),(W_(22,'SURE')-.2,'shrug')],(.2,-.1),shadow=0); c.save(); c.translate(930,y+190); c.rotate(.05*math.sin(t*2.2+1)); sidebed(c,0,0,.95); c.restore(); P(c,t,i,1420,y-150,1.05,(-.8,.2))
        else:
            C(c,t,i,960,1240,1.75,R0,(0,0),eyes='shut',shadow=0); X=960+13*math.sin(t*1.7); q=math.sin(t*9)*17
            [oval(c,960+e*77+q,1240-455*1.75-4,15,12,(.80,.70,.78)) for e in(-1,1)]; [line(c,[(960+e*77-24,1240-455*1.75+10),(960+e*77+24,1240-455*1.75+10)],15,INK) for e in(-1,1)]; [ (line(c,[(960+s*(320+z*40),760),(960+s*(350+z*40),785)],12,WHT),line(c,[(960+s*(350+z*40),785),(960+s*(320+z*40),810)],12,WHT)) for s in(-1,1) for z in range(2)]
    f=fdraw(f,d,cm,rim=((1,.85,1.),-4,3)); return labs(f,(t,'STILL A MYSTERY',960,130,120,GOLD,W_(22,'MYSTERY')-.2,ey),(t,'EYES ZOOM AROUND!',960,130,110,GOLD,ey,INF))
@shot(cut(23))
def recap(t,i,a,b):
    an=W_(23,'BUT')-.15; T=[W_(23,'SORTS')-.15,W_(23,'WASHES')-.15,W_(23,'GROW')-.15]; cm=cam(t,a,b,(960,560,1.06),(960,560,1.12)); f=over(plate(INP,cm,.3),plate(SHELF,cm,.8))
    def d(c): [crew(c,480+q*330,930,1.4*(1+.12*math.exp(-3*max(0,t-T[q]))*(t>T[q])),t+q,z,(.4,-.4),(.2,-.1),hop=60*math.sin(math.pi*cl((t-T[q])/.35)),hold=(lambda c,x,y:memo(c,x+10,y+14,.8,1),mop,ruler)[q]) for q,z in enumerate(('sort','wash','grow'))]; P(c,t,i,1500,480,1.4,(-.8,.3) if t<an else (.2,0),shadow=935)
    return labs(fdraw(f,d,cm,rim=RN),(t,'ANIMALS TOO?',960,150,130,GOLD,an+.2,INF))
def trunk(c,x): c.new_path(); c.move_to(x-70,-300); c.curve_to(x-50,300,x-90,700,x-80,1300); c.line_to(x+90,1300); c.curve_to(x+60,700,x+95,300,x+60,-300); c.close_path(); c.set_source(lin(x-80,0,x+90,0,(0,hx('e8d8c4')),(1,hx('9a8270')))); c.fill_preserve(); st(c,13); [line(c,[(x-30+q*17%60,q*130),(x-10+q*17%60,q*130+60)],8,(.55,.45,.38,.7)) for q in range(9)]
def gum(c,x,y,t,s=1): [ (c.save(),c.translate(x+q*46*s,y+20*math.sin(q)),c.rotate(.5*math.sin(q*2)+.06*math.sin(t*1.3+q)),oval(c,0,52*s,19*s,62*s,(.42,.68,.52),8),c.restore()) for q in range(-4,5)]
@shot(cut(24))
def koala_(t,i,a,b):
    tw=W_(24,'TWENTY')-.15; cm=cam(t,a,b,(980,520,1.05),(1020,520,1.16)); f=plate(props.SKS,cm,.1); f=over(f,plate(CL,Cam(cm.cx-t*8,cm.cy,cm.z),.25,cv2.BORDER_CONSTANT)); f=over(f,plate(FS[0],cm,.5)); f=over(f,plate(FS[1],cm,.7))
    f=fdraw(f,lambda c:(trunk(c,1210),line(c,[(1200,830),(760,860)],64,INK),line(c,[(1200,830),(765,860)],42,hx('c4b09c')[:3]),koala(c,1000,640,1.05,t),gum(c,1500,-20,t,1.2),gum(c,560,-40,t,1.1),zzz(c,770,400,t,2.0),clock(c,1570,480,1.15*pop(t,tw)+.001,(t-tw)*5 if t>tw and t<tw+.8 else 4)),cm,rim=((.65,1,.95),-5,3)); return labs(f,(t,'20 HOURS A DAY',1000,130,120,GOLD,tw,INF))
@shot(cut(25))
def tinyant(t,i,a,b): cm=cam(t,a,b,(960,540,1.2),(990,540,1.3)); return meadow(t,cm,lambda c:(P(c,t,i,960,500,1.45,(.2,-.2) if t<W_(25,'WHAT') else (.8,.8),shadow=935),ant(c,1370,934,.5,t,-1,feel=.3)))
@shot(cut(26))
def antnap(t,i,a,b):
    mi=W_(26,'MINUTE')-.2; cm=cam(t,a,b,(980,600,1.2),(1000,600,1.32)); bed=lambda c:(PS_leaf(c,1010,905),ant(c,1000,885,1.05,t*.4,-1,flower=True,shadow=0,feel=-.4))
    def d(c): bed(c); zzz(c,760,560,t,2.1); [line(c,[(x-15,y),(x+15,y)],0.01,INK) for x,y in()]; k=pop(t,mi); clock(c,1380,430,.9*k+.001,(t-mi)*.02,'8fe08a') if k>0 else None
    return labs(meadow(t,cm,d),(t,'NAP',760,170,120,WHT,W_(26,'NAPS')-.2,mi),(t,'1 MINUTE',960,170,130,GOLD,mi,INF))
def PS_leaf(c,x,y): c.new_path(); c.move_to(x-400,y); c.curve_to(x-240,y-110,x+240,y-110,x+420,y-30); c.curve_to(x+260,y+75,x-240,y+85,x-400,y); c.close_path(); c.set_source(lin(0,y-90,0,y+70,(0,hx('9ee05a')),(1,hx('3f9a44')))); c.fill_preserve(); st(c,12); line(c,[(x-390,y),(x+400,y-28)],7,(.2,.5,.25))
@shot(W_(26,'AND')-.12)
def penguins(t,i,a,b):
    fo=W_(26,'FOUR')-.15; th=W_(26,'THOUSANDS')-.15; cm=cam(t,a,b,(960,560,1.06),(980,570,1.18)); f=plate(SNOW,cm,.6); r=random.Random(2); fl=[(r.uniform(-100,2000),r.uniform(0,1100),r.uniform(4,9)) for _ in range(60)]
    f=fdraw(f,lambda c:([penguin(c,360+q*240,890+(q%2)*40,1.0+.12*(q%2),t,q,1. if (t*.9+q*.37)%1.6<1.0 else 0.) for q in range(6)],[text(c,'z',400+q*240,590-50*((t+q*.3)%1),90,WHT,1-((t+q*.3)%1),.16) for q in range(6)],[disc(c,(x+20*math.sin(t+z))%2100-60,(y+t*70)%1150-60,z*.8,(1,1,1,.9)) for x,y,z in fl]),cm,rim=((1,.95,.9),-4,3)); return labs(f,(t,'4 SECONDS',960,140,130,GOLD,fo,th),(t,'THOUSANDS OF NAPS',960,140,116,(.35,.65,1),th,INF))
@shot(cut(27))
def pipnap(t,i,a,b):
    T=[W_(27,w)-.05 for w in('ONE','TWO','THREE')]+[W_(27,'FOUR',1)-.05]; g=W_(27,'GOOD')-.1; cm=cam(t,a,b,(960,540,1.12),(960,530,1.24)); sl=T[0]-.1<t<g
    def d(c): bigbed(c); oval(c,960,700,260,80,lin(0,620,0,780,(0,WHT),(1,hx('b9c4ee'))),12); P(c,t,i,960,560+(0 if t<g else -70*back(cl((t-g)/.4))),1.6,(0,0),eyes='shut' if sl else 'auto',flap=.15 if sl else 1); zzz(c,1120,460,t,1.6) if sl else None
    f=room(t,cm,d,.8); n=sum(t>q for q in T); return labs(f,*[(t,str(q+1),620+q*225,170,190,[(1,.5,.55),GOLD,(.55,1,.6),(.6,.85,1)][q],T[q],g) for q in range(4)],(t,'GOOD MORNING!',960,150,130,GOLD,g,INF))
@shot(cut(28))
def reallyq(t,i,a,b): cm=cam(t,a,b,(880,520,1.2),(900,500,1.32)); return labs(room(t,cm,lambda c:(bigbed(c),C(c,t,i,760,930,.95,[(0,'open'),(W_(28,'REALLY')-.2,'think')],(.4,-.3),eyes='tired'),P(c,t,i,1130,470,1.1,(-.8,0),shadow=935)),.7),(t,'NEVER SLEEP?',1000,130,130,GOLD,W_(28,'NEVER')-.1,INF))
@shot(cut(29))
def dropoff(t,i,a,b):
    no=W_(29,'NOT')-.1; z=W_(29,'ZZZ')-.3; k=sm(z,z+.9,t); cm=cam(t,a,b,(960,520,1.15),(980,580,1.3)); 
    def d(c): bigbed(c); oval(c,980,870,250,74,lin(0,800,0,940,(0,WHT),(1,hx('b9c4ee'))),12); C(c,t,i,560,930,.92,R0,(.8,lerp(-.3,.5,k)),eyes='tired'); P(c,t,i,980,lerp(430,755,k*k)+(24*math.sin(t*2) if k<.1 else 0),1.45,(0,0),eyes='shut' if t>no and ((t-no)%1.1<.5 or t>z-.2) else 'auto',flap=1-.9*k,rot=16*math.sin((t-no)*3)*(t>no)*(1-k),mouth=0 if t>z+.3 else moth(i,t,'pip')[0]); zzz(c,1120,640,t,2.) if k>.8 else None
    return room(t,cm,d,.6)
@shot(cut(30))
def itself(t,i,a,b):
    al=W_(30,'ALL')-.15; cm=cam(t,a,b,(880,560,1.22),(900,560,1.12))
    def d(c): bigbed(c); oval(c,1060,870,250,74,lin(0,800,0,940,(0,WHT),(1,hx('b9c4ee'))),12); P(c,t,i,1060,755,1.45,(0,0),eyes='shut',flap=.1); zzz(c,1200,640,t,2.); C(c,t,i,640,930,.92,[(0,'point'),(W_(30,'CANNOT')-.1,'shrug')],(.7,.4) if t<W_(30,'CANNOT') else (.1,0),eyes='tired')
    return labs(room(t,cm,d,.6),(t,'ALL BY ITSELF',1000,140,130,GOLD,al,INF))
@shot(cut(31))
def again(t,i,a,b): cm=cam(t,a,b,(1000,520,1.35),(1020,500,1.45)); return room(t,cm,lambda c:(bigbed(c),C(c,t,i,640,930,.92,R0,(.8,-.1),eyes='tired'),P(c,t,i,1080,490,1.5,(-.2,-.2),shadow=935)),.7)
P3=[sets.sky((0,hx(x)),(1,hx(y))) for x,y in(('9a7be0','5a3fa8'),('ff9a7a','d9557a'),('5fb8e8','2f6fc0'))]
@shot(cut(32))
def answer(t,i,a,b):
    T=[a-1,W_(32,'GRUMPY')-.15,W_(32,'NIGHT')-.25]; cm=Cam(960,540,1); f=cv2.convertScaleAbs(plate(BEDR,cam(t,a,b,(960,540,1.1),(960,540,1.2)),.6),alpha=.7)
    for q in range(3):
        k=sm(T[q]-.1,T[q]+.25,t); x0,x1=q*640,(q+1)*640; h=int(1080*k)
        if h>2: f[1080-h:1080,x0:x1]=plate(P3[q],cm,.3)[1080-h:1080,x0:x1]
    def d(c):
        for q in range(3):
            if t<T[q]: continue
            c.save(); c.rectangle(q*640,0,640,1080); c.clip(); c.translate(0,(1-back(cl((t-T[q])/.4)))*300); c.set_source_rgba(.1,.05,.25,.35); c.rectangle(q*640,905,640,300); c.fill()
            if q==0: snail(c,270+14*(t-T[0]),920,1.6,t)
            elif q==1: C(c,t,i,960,930,.88,[(0,'both')],(0,0),eyes='tired',frown=True,mouth=0,talk=0); storm(c,960,330,1.35,t)
            else: [crew(c,1430+z*185,930,1.05,t+z,k,(.8,.8),(0,.4),sad=1) for z,k in enumerate(('sort','wash','grow'))]
            c.restore()
        [line(c,[(q,-10),(q,1100)],16,WHT) for q,z in((640,0),(1280,1)) if t>T[z+(z>0)]]
    return labs(fdraw(f,d,cm),(t,'SLOW',320,170,140,WHT,W_(32,'SLOW')-.15,INF),(t,'GRUMPY',960,170,130,WHT,T[1],INF),(t,'NO CREW',1600,170,120,WHT,T[2],INF))
@shot(W_(32,'BUT')-.12)
def noworry(t,i,a,b): cm=cam(t,a,b,(960,560,1.15),(960,540,1.05)); f=plate(BEDR,Cam(960,540,1.35),.6); return labs(fdraw(f,lambda c:(bedfront(c,t,960,1130,1.25,lambda c:C(c,t,i,960,1130,1.25,R0,(0,0),shadow=0)),oval(c,1480,640,200,60,lin(0,580,0,700,(0,WHT),(1,hx('b9c4ee'))),11),P(c,t,i,1480,530,1.2,(-.6,0),flap=.2)),cm,rim=RN,tint=NT),(t,'SLEEP COMES BACK',960,130,120,GOLD,W_(32,'SLEEP')-.15,INF))
@shot(cut(33))
def hours(t,i,a,b):
    n=W_(33,'NINE')-.2; s=W_(33,'SMALLER')-.2; k=sm(n,n+1.2,t); cm=cam(t,a,b,(960,540,1.0),(960,540,1.06)); f=plate(props.SKD if 0 else P3[0],cm,.2); h=20+lerp(0,10.5,k)
    def d(c):
        X,Y,R=1130,500,300; disc(c,X+10,Y+18,R+26,(0,0,.2,.3)); disc(c,X,Y,R+20,(1,.81,.29),14); disc(c,X,Y,R-10,(1,.99,.94),9)
        if k>.01: c.new_path(); c.move_to(X,Y); a0=(20%12)*math.pi/6-math.pi/2; c.arc(X,Y,R-22,a0,a0+k*10.5*math.pi/6); c.close_path(); c.set_source_rgba(.35,.40,.92,.75); c.fill()
        for q in range(1,13): u=q*math.pi/6; text(c,str(q),X+235*math.sin(u),Y-235*math.cos(u),62,(.16,.16,.3),1,.0)
        u=h*math.pi/6; line(c,[(X,Y),(X+150*math.sin(u),Y-150*math.cos(u))],26,INK); u=h*2*math.pi; line(c,[(X,Y),(X+205*math.sin(u),Y-205*math.cos(u))],15,INK); disc(c,X,Y,22,(1,.4,.45),8); C(c,t,i,480,930,.88,[(0,'open'),(n,'point')],(.8,-.2)); P(c,t,i,1650,620,1.05,(-.7,-.1) if t<s else (0,.2),shadow=935)
        if t>s: penguin(c,1660,935,.0001,t)
    return labs(fdraw(f,d,cm,rim=RN),(t,'9 TO 12 HOURS',1130,110,110,GOLD,n+.2,s),(t,'SMALLER? EVEN MORE!',1080,110,100,(.7,1,.75),s,INF))
@shot(cut(34))
def challenge(t,i,a,b):
    te=W_(34,'TELL')-.15; mo=W_(34,'DO')-.15; cm=cam(t,a,b,(930,560,1.10),(990,540,1.2)); f=plate(BEDR,cm,.6) if t<mo else plate(sets_kit,cm,.6)
    def bub(c):
        k=pop(t,te)
        if k>.01 and t<mo: c.save(); c.translate(1010,300); c.scale(k,k); rrect(c,-190,-120,380,220,60); c.set_source_rgb(1,1,1); c.fill_preserve(); st(c,11); poly(c,[(-150,92),(-90,92),(-190,160)],WHT); line(c,[(-150,100),(-190,160),(-88,100)],10,INK); memo(c,0,52,1.05,3); c.restore()
    f=fdraw(f,lambda c:(C(c,t,i,700,930,.95,[(0,'open'),(te,'pointup'),(mo,'think')],(.1,0) if t<te else (.6,-.4)),P(c,t,i,1330,500,1.25,(-.7,0),shadow=935),bub(c)),cm,rim=RN,**({'tint':NT} if t<mo else {})); return labs(f,(t,'YOUR CHALLENGE',960,110,120,GOLD,W_(34,'CHALLENGE')-.2,te),(t,'STILL KNOW IT?',960,120,120,GOLD,W_(34,'STILL')-.1,INF))
sets_kit=sets.room(True)
@shot(cut(35))
def antfact(t,i,a,b): cm=cam(t,a,b,(980,520,1.3),(1010,520,1.42)); return fdraw(plate(sets_kit,cm,.6),lambda c:(C(c,t,i,650,930,.95,[(0,'cheer')],(.9,-.2)),P(c,t,i,1130,500,1.5,(-.2,0),shadow=935),ant(c,1430,330,.32*pop(t,W_(35,'ANTS')-.1)+.001,t,-1,shadow=0)),cm,rim=((1,.95,.8),-4,3))
@shot(cut(36))
def words(t,i,a,b):
    f=blurred(plate(BEDR,Cam(960,540,1.1),.6)); c=LA.clear()
    def draw(c,j,p,t):
        c.set_source(lin(0,-195,0,195,*(((0,hx('5a4fa8')),(1,hx('2c2f73'))),((0,hx('b98be0')),(1,hx('6d47a0'))),((0,hx('ffd27a')),(1,hx('f08a4a'))))[j])); c.paint()
        if j==0: boy(c,0,480,.95,t,POSE['rest'],.8*max(0,math.sin(p*3.1)),(0,.2),eyes='tired' if p<.3 or p>.95 else 'shut',shadow=0); zzz(c,125,-60,t,1.2)
        elif j==1: line(c,[(-220,120),(220,120)],24,hx('5a3790')[:3]); [memo(c,-130+q*130,112,.95*(1+.15*math.sin(math.pi*p)*(q==1)),(1,3,5)[q]) for q in range(3)]
        else: k=lerp(.50,.72,p); boy(c,-30,190,k*.72,t,POSE['cheer' if p>.5 else 'rest'],0,(0,0)); c.save(); c.translate(140,60); ruler(c,0,60); c.restore()
    vocab(c,t,a,[('TIRED','when you need sleep','5a55c0',W_(36,'TIRED')),('REMEMBER','keep it in your head','9a4fc0',W_(36,'REMEMBER')),('GROW','get bigger','e8841b',W_(36,'GROW'))],draw); return over(f,LA.arr())
@shot(cut(37))
def bye(t,i,a,b): cm=cam(t,a,b,(960,560,1.2),(960,530,1.02)); f=plate(BEDR,Cam(960,540,1.35),.6); f=fdraw(f,lambda c:(bedfront(c,t,960,1130,1.25,lambda c:C(c,t,i,960,1130,1.25,R0,(0,0),eyes='tired' if t<W_(37,'SEE') else 'shut',shadow=0),('8fa8ff','5a55c0')),oval(c,1480,640,200,60,lin(0,580,0,700,(0,WHT),(1,hx('b9c4ee'))),11),P(c,t,i,1480,530,1.2,(-.6,0),flap=.15,eyes='shut'),zzz(c,1250,400,t,1.8)),cm,rim=RN,tint=(.92,.84,.84)); return labs(f,(t,'Good night!',960,130,116,WHT,W_(37,'GOOD')-.1,INF))
@shot(cut(38))
def teaser(t,i,a,b):
    import raisin_props as RP; ra=W_(38,'RAISINS')-.2; da=W_(38,'THEY')-.15; cm=cam(t,a,b,(960,560,1.05),(1030,560,1.2)); f=plate(sets_kit,cm,.6)
    def d(c): RP.table_(c); RP.glass_(c,1180,905,1.0,t,1,[(q,.5+.42*math.sin((t-da)*1.7+q*1.9) if t>da else .06) for q in range(4)] if t>ra else ()); P(c,t,i,650,480,1.45,(.7,.2))
    return labs(fdraw(f,d,cm,rim=((1,.95,.8),-4,3)),(t,'NEXT TIME',470,140,110,WHT,a+.1,da),(t,'DANCING RAISINS?',960,140,96,GOLD,da,INF))
Q=SFXN; SFX=[Q('pop',l,w,-.1) for l,w in((0,'NEVER'),(0,'NO'),(0,'PLAY'),(1,'BED'),(2,'SOMEBODY'),(4,'NINE'),(5,'MIDNIGHT'),(9,'THREE'),(9,'SOCK'),(10,'GRUMPY'),(11,'FEELINGS'),(16,'WORD'),(18,'WASH'),(24,'TWENTY'),(26,'MINUTE'),(26,'FOUR'),(28,'NEVER'),(30,'ALL'),(32,'SLOW'),(32,'GRUMPY'),(32,'NIGHT'),(33,'NINE'),(34,'CHALLENGE'),(34,'TELL'),(36,'TIRED'),(36,'REMEMBER'),(36,'GROW'),(38,'THEY'))]
SFX+=[('click',W_(1,'BUT')+.4+.42*q,.2) for q in range(5)]+[Q('click',6,'BLOCK',-.1,.3),Q('click',6,'BLOCKS',-.1,.3),Q('click',6,'BLOCKS',-.1,.3,1),Q('down',6,'OOPS',-.2,.16),('click',W_(6,'OOPS')+.2,.35),('click',W_(6,'OOPS')+.38,.25),Q('shim',12,'MEET',-.1,.2,1),Q('ding',14,'SHELF',-.05,.25),Q('click',14,'DAY',0,.25),Q('click',14,'NEW',0,.25),Q('splash',18,'SPLISH',-.05,.3),Q('ding',18,'FRESH',-.1,.22),Q('up',20,'GROW',-.05,.2,1),Q('note',27,'ONE',0,.2),Q('note',27,'TWO',0,.2),Q('note',27,'THREE',0,.2),Q('note',27,'FOUR',0,.2,1),Q('ding',27,'GOOD',-.05,.25),Q('down',29,'ZZZ',-.2,.14),Q('ding',32,'SLEEP',-.1,.2),Q('drip',38,'RAISINS',-.1,.3)]
if __name__=='__main__': run(SFX,('washing','mopper','penguins','answer','words','koala_'))
