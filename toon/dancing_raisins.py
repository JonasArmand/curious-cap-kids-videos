"""LOOPS. Format: a tiny dance show with an experiment and a guess (new for the channel). Main loop: raisins in fizzy water dance. How, without legs?
line | opens | closes
0 | MAIN: they start to dance |    1 | how, with no legs? |    2 | two glasses: what is the difference? |    4 | plain water: will she dance? | 5: no
5 | why not? | 6: heavier than the same amount of water     6 | guess: will Ray sit still? | 7-8: no, up and down    8 | who is lifting him? | 9: not a string, 11: bubbles
10 | what sits on his skin? | 11       12 | where do the bubbles come from? | 12: gas    14 | why does he not stay up? | 15-16: the bubbles pop
17 | when does the show stop? | 18: when the fizz is gone     19 | reminder of MAIN | 20       21 | the task: which one is first? |     25 | teaser: popcorn (planned)
Facts: SERC/Carleton (raisins denser than soda, bubbles stick to the rough skin, let go at the top, dance over an hour or until flat), Science Foundation Ireland and 4-H versions of the same experiment."""
from raisin_props import *
c_,p_='cap','pip'
L=[(c_,"What happens if you drop raisins into fizzy water? They start to dance!"),(p_,"Raisins? They have no legs! How can they dance?"),(c_,"Let us find out. Welcome to the tiniest dance show in the world! One glass has plain water. The other glass has fizzy water."),(p_,"And here come the dancers! Rosie Raisin, and Ray Raisin!"),
(c_,"First, Rosie jumps into the plain water. Plop!"),(p_,"She sinks. And now she just sits there. Rosie, why do you not dance?"),(c_,"A raisin is heavier than the same amount of water. So it sinks. Now it is Ray's turn, in the fizzy water. Will he sit still too? Take a guess!"),
(p_,"Plop! He sinks too. Oh no. But wait! He is wiggling!"),(c_,"Up, up, up he goes! Then down again. And up again! But who is lifting him?"),(p_,"Is somebody pulling a string?"),(c_,"No strings! Take the magic glass, and look closely. What is that on his skin?"),(p_,"Bubbles! Lots and lots of tiny bubbles!"),
(c_,"Fizzy water is full of a gas, called carbon dioxide. The gas makes bubbles. And the bubbles stick to all the little wrinkles on a raisin."),(p_,"So every bubble is like a tiny balloon!"),(c_,"Exactly! One is too weak. But many together can lift him, all the way to the top. So why does he not stay up there?"),
(p_,"Hmm. Look! At the top, the bubbles go pop, pop, pop!"),(c_,"And without his balloons, down he sinks. Then new bubbles climb on, and the dance starts again!"),(p_,"So wrinkles are his dancing shoes! But when does the show stop?"),(c_,"When the fizz is gone. No more gas, no more bubbles, no more dancing."),
(p_,"So, what happens if you drop raisins into fizzy water?"),(c_,"They sink. Bubbles lift them up. The bubbles pop. And down they go, to dance again!"),(c_,"Here is a challenge for you! With a grown up, drop five raisins into a clear glass of fizzy water. Which one gets to the top first?"),(p_,"Go, Ray, go!"),
(c_,"Three words to learn: bubble, sink, and wrinkle."),(c_,"Thanks for exploring with us. See you next time!"),(p_,"Next time: what happens when popcorn pops? Where does the fluffy cloud come from?")]
S,E,TOTAL=load('what_happens_if_you_drop_raisins_into_fizzy_water_v7',L,lead=.35,extra={4:.8,6:1.9,8:.5,22:.4,24:.4},tail=2.2)
RT=((.70,.88,1.),-4,3); GA,GB=(760,1170); GY=905
def stage(t,cm,fn,lit=1.): f=plate(THE,cm,.7); x,y=cm.pt(960,640,1.); f=glow(f,x,y,900,(150,215,255),.34*lit); return fdraw(f,lambda c:(fn(c),bulbs(c,t)),cm,rim=RT)
def both(c,t,ra=(),rb=(),fa=0,fb=1): glass_(c,GA,GY,.88,t,fa,ra); glass_(c,GB,GY,.88,t,fb,rb)
@shot(0)
def ask(t,i,a,b):
    dr=W_(0,'RAISINS')-.1; da=W_(0,'DANCE')-.3; cm=cam(t,a,b,(960,560,1.22),(960,550,1.06)); f=plate(UND,cm,.4)
    def rr(q): u=t-dr-.2*q; h0,b0=cyc(t,q*.27,3.4); y=lerp(2.0,.0,cl(u/.45)) if u<.45 else 0.; return (q,y if u<.45 else lerp(0,h0,sm(dr+.6+.2*q,dr+1.3+.2*q,t)),b0)
    return labs(fdraw(f,lambda c:(table_(c),glass_(c,960,915,1.12,t,1,[rr(q) for q in range(3)] if t>dr else ()),C(c,t,i,440,930,.90,[(0,'open'),(dr,'point'),(da,'cheer')],(.8,-.1)),P(c,t,i,1490,480,1.25,(-.8,.1))),cm,rim=RT),(t,'FIZZY WATER',960,110,120,WHT,W_(0,'FIZZY')-.1,da),(t,'THEY DANCE!',960,110,140,GOLD,da,INF))
@shot(cut(1))
def nolegs(t,i,a,b):
    n=W_(1,'NO')-.1; h=W_(1,'HOW')-.15; cm=cam(t,a,b,(960,520,1.15),(990,510,1.25)); return labs(fdraw(plate(UND,cm,.4),lambda c:(table_(c),P(c,t,i,620,520,1.6,(.8,.1)),raisin(c,1240,690,2.6,t,2,0,(-.6,-.2),'wow' if t<h else 'happy',.05*math.sin(t*4),acc=False),[text(c,'?',1010+q*230,340-40*(q%2)+14*math.sin(t*3+q),150,GOLD,1,.2,scale=pop(t,h+.15*q)) for q in range(3)]),cm,rim=RT),(t,'NO LEGS!',1240,160,140,WHT,n,h))
def drapes(c,k):
    if k>=1: return
    for e in(-1,1):
        for q in range(6): w=175; X=960+e*(q*w+k*1300); poly(c,[(X,-300),(X+e*(w+6),-300),(X+e*(w+6),1300),(X,1300)],lin(X,0,X+e*w,0,(0,hx('8f1c34')),(.5,hx('ee4d60')),(1,hx('8a1830'))),8)
@shot(cut(2))
def curtain(t,i,a,b):
    w=W_(2,'WELCOME')-.1; k=sm(w,w+1.3,t); pl=W_(2,'PLAIN')-.3; fz=W_(2,'FIZZY')-.3; q=sm(pl-.2,pl+.5,t); cm=Cam(960,lerp(540,560,q),lerp(1.02,1.16,q)); f=stage(t,cm,lambda c:(stand(c,GA,GY,'8fd0ff'),stand(c,GB,GY,'ff9ac0'),both(c,t)))
    f=fdraw(f,lambda c:(drapes(c,k),C(c,t,i,lerp(960,340,k),930,.88,[(0,'open'),(w,'cheer'),(pl,'point')],(.1,0) if t<pl else (.9,-.1)),P(c,t,i,lerp(1240,1610,k),450,1.1,(-.8,.1))),cm,rim=RT); return labs(f,(t,'THE TINIEST DANCE SHOW',960,250,100,GOLD,w+.6,pl),(t,'PLAIN',GA-20,190,96,(.65,.88,1),pl,INF),(t,'FIZZY',GB+40,190,96,(1,.62,.80),fz,INF))
@shot(cut(3))
def dancers(t,i,a,b):
    T=[W_(3,'ROSIE')-.2,W_(3,'RAY')-.2]; cm=cam(t,a,b,(960,560,1.12),(960,580,1.24)); 
    def d(c):
        for q,x in((0,760),(1,1160)):
            u=t-T[q]; X=lerp(x+(-900 if q==0 else 900),x,back(cl(u/.6),1.1)); stand(c,x,880,('ff9ac0','8fd0ff')[q]); raisin(c,X,795-70*abs(math.sin(max(0,u-.6)*5)),1.35,t+q,q,0,(.3-.6*q,-.1),'happy',.2*math.sin(t*5)) if u>0 else None
        P(c,t,i,960,350,1.15,(-.6 if t<T[1] else .6,.6))
    return labs(stage(t,cm,d),(t,'ROSIE',590,470,110,(1,.65,.82),T[0]+.2,INF),(t,'RAY',1340,470,110,(.6,.88,1),T[1]+.2,INF))
def plopf(t,t0): u=(t-t0)/.38; return lerp(1.75,1.,cl(u)) if u<1 else 1-sm(t0+.38,t0+1.5,t)
def splashd(c,x,y,t,t0):
    u=t-t0
    if 0<u<.7: [disc(c,x+(q-3.5)*46*u*2.2,y-420*u+820*u*u-60*abs(math.sin(q)),13*(1-u),(.75,.95,1),4) for q in range(8)]
@shot(cut(4))
def rosie(t,i,a,b):
    pl=W_(4,'PLOP'); j=pl-.38; cm=cam(t,a,b,(900,540,1.12),(880,580,1.28)); h=plopf(t,j)
    def d(c): stand(c,GA,GY,'8fd0ff'); stand(c,GB,GY,'ff9ac0'); both(c,t,[(0,h,0,'wow')] if t>j else ()); raisin(c,GA-10,300-70*abs(math.sin(t*5)),.95,t,0,0,(.2,.6)) if t<=j else None; splashd(c,GA,470,t,pl); C(c,t,i,330,930,.86,[(0,'point')],(.9,-.1)); P(c,t,i,1560,470,1.1,(-.9,.1))
    return labs(stage(t,cm,d),(t,'PLOP!',1130,200,150,(.65,.9,1),pl,INF))
@shot(cut(5))
def sits(t,i,a,b): cm=cam(t,a,b,(1000,620,1.25),(980,650,1.36)); w=W_(5,'ROSIE')-.1; return labs(stage(t,cm,lambda c:(stand(c,GA,GY,'8fd0ff'),both(c,t,[(0,0,0,'bored')]),P(c,t,i,1510,600,1.3,(-.9,.2)))),(t,'NO DANCING',1440,200,110,(1,.65,.6),W_(5,'SITS')-.1,w),(t,'WHY NOT?',1480,200,130,GOLD,w+.3,INF))
PBL=sets.sky((0,hx('3a7bd5')),(1,hx('1d3f93')))
def scale_(c,x,y,tl,left,right):
    line(c,[(x,y),(x,y+430)],36,INK); line(c,[(x,y),(x,y+430)],18,(1,.80,.3)); rrect(c,x-150,y+420,300,40,18); c.set_source_rgb(1,.7,.25); c.fill_preserve(); st(c,11); p=[(x+e*360*math.cos(tl),y+e*360*math.sin(tl)) for e in(-1,1)]; line(c,p,34,INK); line(c,p,16,(1,.80,.3)); disc(c,x,y,24,(1,.5,.45),9)
    for q,fn in zip(p,(left,right)): [line(c,[q,(q[0]+e*130,q[1]+190)],8,INK) for e in(-1,1)]; c.new_path(); c.arc(q[0],q[1]+190,140,0,math.pi); c.close_path(); fn(c,q[0],q[1]+190); c.new_path(); c.arc(q[0],q[1]+190,140,.0,math.pi); c.close_path(); c.set_source_rgb(.95,.96,1); c.fill_preserve(); st(c,11)
@shot(cut(6))
def heavy(t,i,a,b):
    hv=W_(6,'HEAVIER')-.2; k=back(cl((t-hv)/.7)); cm=cam(t,a,b,(980,540,1.05),(1000,550,1.13)); f=plate(PBL,cm,.2)
    def wat(c,x,y): c.save(); c.translate(x,y-58); c.new_path(); [c.line_to(84*(1+.04*math.sin(q*2+t*3))*math.cos(q*.2),66*math.sin(q*.2)) for q in range(32)]; c.close_path(); c.set_source(rad(-20,-20,5,0,0,90,(0,(.88,.98,1)),(1,(.30,.70,.98)))); c.fill_preserve(); st(c,9); oval(c,-30,-26,20,11,(1,1,1,.85)); c.restore()
    return labs(fdraw(f,lambda c:(scale_(c,1080,400,-.20*k,lambda c,x,y:raisin(c,x,y-54,1.02,t,0,0,(.4,.1)),wat),C(c,t,i,320,930,.86,[(0,'open'),(hv,'point')],(.9,-.2)),P(c,t,i,1700,360,1.05,(-.8,.3))),cm,rim=RT),(t,'HEAVIER',560,200,110,GOLD,hv,W_(6,'SO')-.1),(t,'IT SINKS',620,200,120,(.65,.9,1),W_(6,'SO')-.1,INF),(t,'WATER',1560,190,90,(.65,.9,1),hv+.3,INF))
@shot(W_(6,'NOW')-.12)
def guess(t,i,a,b):
    g=W_(6,'TAKE')-.1; e=E[6]+.05; cm=cam(t,a,b,(1040,540,1.12),(1060,560,1.28)); j=4 if t<g else 9
    def d(c): stand(c,GA,GY,'8fd0ff'); stand(c,GB,GY,'ff9ac0'); both(c,t,[(0,0,0,'bored')]); raisin(c,GB,270-50*abs(math.sin(t*j)),.95,t,1,0,(0,.6)); C(c,t,i,340,930,.86,[(0,'point'),(g,'think')],(.9,-.2)); P(c,t,i,1590,520,1.2,(-.8,-.2))
    f=labs(stage(t,cm,d),(t,'SIT STILL?',480,180,110,(.65,.9,1),W_(6,'SIT')-.1,INF),(t,'OR DANCE?',1540,180,110,(1,.65,.82),W_(6,'SIT')+.5,INF))
    if t>e: # guess ring counts down
        c=LA.clear(); u=cl((t-e)/(b-e)); disc(c,1600,850,92,(1,1,1,.95),12); c.new_path(); c.move_to(1600,850); c.arc(1600,850,80,-math.pi/2+6.283*u,1.5*math.pi); c.close_path(); c.set_source_rgb(1,.66,.2); c.fill(); text(c,'?',1600,850,100,WHT,1,.2); f=over(f,LA.arr())
    return f
def rayh(t):
    j=W_(7,'PLOP')-.38; w=W_(7,'WIGGLING')-.3
    if t<w: return plopf(t,j) if t>j else None
    return .05*abs(math.sin((t-w)*9))
@shot(cut(7))
def raysinks(t,i,a,b):
    j=W_(7,'PLOP')-.38; w=W_(7,'WIGGLING')-.3; k=sm(W_(7,'WAIT')-.2,w,t); cm=Cam(lerp(1080,1160,k),lerp(560,700,k),lerp(1.15,1.65,k)); h=rayh(t); bu=sm(j+1.2,w+.6,t)
    return labs(stage(t,cm,lambda c:(stand(c,GB,GY,'ff9ac0'),stand(c,GA,GY,'8fd0ff'),both(c,t,[(0,0,0,'bored')],[(1,h,bu,'wow' if t<w else 'happy')] if h is not None else ()),raisin(c,GB,330,.95,t,1,0,(0,.7)) if h is None else None,splashd(c,GB,470,t,j+.38),P(c,t,i,1480,lerp(480,640,k),1.15,(-.9,.4)))),(t,'WIGGLE!',960,150,130,GOLD,w,INF))
UPT=None
@shot(cut(8))
def updown(t,i,a,b):
    T=[(a,0),(W_(8,'UP')-.1,.02),(W_(8,'GOES')+.1,1),(W_(8,'DOWN')-.1,1),(W_(8,'AGAIN')+.2,0),(W_(8,'UP',3)-.15,0),(W_(8,'AGAIN',1)+.3,1),(W_(8,'WHO'),1),(W_(8,'WHO')+1.4,0),(b+2,.8)]; h=0
    for (x,p),(y,q) in zip(T,T[1:]):
        if x<=t<y: h=lerp(p,q,sm(x,y,t))
    bu=1 if (h<.99 and any(x<=t<y and q>p for (x,p),(y,q) in zip(T,T[1:]))) else .12; who=W_(8,'WHO')-.1; cm=cam(t,a,b,(1080,560,1.12),(1060,560,1.20))
    return labs(stage(t,cm,lambda c:(stand(c,GB,GY,'ff9ac0'),stand(c,GA,GY,'8fd0ff'),both(c,t,[(0,0,0,'wow')],[(1,h,bu)]),C(c,t,i,370,930,.86,[(0,'cheer'),(who,'think')],(.9,lerp(.2,-.5,h))),P(c,t,i,1570,lerp(760,540,h),1.2,(-.9,0)))),(t,'UP!',1500,170,150,(.6,1,.6),T[1][0],T[3][0]),(t,'DOWN!',1500,170,140,(1,.65,.6),T[3][0],T[5][0]),(t,'UP!',1500,170,150,(.6,1,.6),T[5][0],who),(t,'WHO LIFTS HIM?',960,130,120,GOLD,who,INF))
@shot(cut(9))
def string(t,i,a,b):
    cm=cam(t,a,b,(1080,380,1.25),(1080,360,1.35)); h,bu=.93+.03*math.sin(t*3),.2; return stage(t,cm,lambda c:(stand(c,GB,GY,'ff9ac0'),glass_(c,GB,GY,.88,t,1,[(1,h,bu)]),[line(c,[(GB,y),(GB,y+30)],8,(1,1,1,.8)) for y in range(-260,340,60)],text(c,'?',GB+90,200,130,GOLD,1,.2,scale=pop(t,a+.4)),P(c,t,i,870,250,1.35,(.8,-.9 if t%1.4<.8 else .7))))
@shot(cut(10))
def magic(t,i,a,b):
    m=W_(10,'MAGIC')-.2; l_=W_(10,'LOOK')-.1; k=sm(m,l_,t); cm=cam(t,a,b,(1060,560,1.10),(1090,570,1.24)); h=.42; gx,gy=lerp(1750,1230,k),lerp(1000,560,k)
    def d(c):
        stand(c,GB,GY,'ff9ac0'); glass_(c,GB,GY,.88,t,1,[(1,.40+.05*math.sin(t*2),1)]); C(c,t,i,560,930,.90,[(0,'shrug'),(m,'point')],(.1,0) if t<m else (.9,-.1)); P(c,t,i,830,400,1.0,(.9,.3))
        if k>.01:
            c.save(); c.new_path(); c.arc(gx,gy,235,0,7); c.clip(); c.set_source(lin(0,300,0,900,(0,hx('9fe2ff')),(1,hx('2f86d8')))); c.paint(); raisin(c,gx,gy+20,1.75,t,1,sm(l_-.3,W_(10,'WHAT'),t),(0,-.4),'wow'); c.restore(); PS.glass(c,gx,gy,235)
    return labs(stage(t,cm,d),(t,'LOOK CLOSELY',760,150,110,GOLD,l_,INF))
import props_seed as PS
@shot(cut(11))
def bubs(t,i,a,b): cm=cam(t,a,b,(980,540,1.0),(1010,540,1.14)); return labs(fdraw(plate(UND,cm,.3),lambda c:(rising(c,t,18),raisin(c,1180,580,3.3,t,1,1,(-.6,-.3),'happy',.06*math.sin(t*2)),P(c,t,i,470,460,1.5,(.9,.2))),cm,rim=RT),(t,'BUBBLES!',620,170,160,GOLD,a+.1,INF))
@shot(cut(12))
def gas(t,i,a,b):
    g=W_(12,'GAS')-.15; cd=W_(12,'CARBON')-.15; cm=cam(t,a,b,(960,560,1.05),(1000,540,1.15)); f=plate(PBL,cm,.2)
    def d(c): 
        table_(c); glass_(c,1230,915,1.15,t,1); C(c,t,i,520,930,.92,[(0,'open'),(g,'point')],(.8,-.2)); P(c,t,i,1680,420,1.1,(-.8,.3))
        if t>g: [disc(c,1230+(q-3)*50+20*math.sin(t*2+q),300-190*((t*.4+q*.17)%1),20*(1-((t*.4+q*.17)%1))+6,(1,1,1,.5*(1-((t*.4+q*.17)%1)))) for q in range(7)]
    return labs(fdraw(f,d,cm,rim=RT),(t,'A GAS',620,170,140,WHT,g,cd),(t,'CARBON DIOXIDE',530,170,100,GOLD,cd,INF))
def skin(c,t,k):   # raisin skin seen very close: hills and valleys
    pt=lambda x:760+70*math.sin(x*.0125)+34*math.sin(x*.029+1); c.new_path(); c.move_to(-300,1300); [c.line_to(x,pt(x)) for x in range(-300,2300,12)]; c.line_to(2300,1300); c.close_path(); c.set_source(lin(0,660,0,1200,(0,hx('a8607a')),(1,hx('4a1f38')))); c.fill_preserve(); st(c,14)
    r=random.Random(4)
    for q in range(17):
        x=-60+q*126; v=x+0; best=max(range(int(x-60),int(x+61),6),key=pt); kk=back(cl((k-q%6*.12)/.5)); R=(34+r.uniform(-8,18))*max(0,kk); u=1-cl((k-q%6*.12)/.5); 
        if kk<=0: continue
        X,Y=best+90*u*math.sin(q),pt(best)-R*.9-420*u; disc(c,X,Y,R,(.75,.95,1,.45)); c.new_path(); c.arc(X,Y,R,0,7); c.set_source_rgb(1,1,1); c.set_line_width(6); c.stroke(); disc(c,X-R*.35,Y-R*.35,R*.2,WHT)
@shot(W_(12,'AND')-.12)
def wrinkles(t,i,a,b): w=W_(12,'WRINKLES')-.2; cm=cam(t,a,b,(900,600,1.05),(1040,620,1.2)); return labs(fdraw(plate(UND,cm,.3),lambda c:(rising(c,t,14,5),skin(c,t,(t-W_(12,'STICK')+.35)),P(c,t,i,1340,340,1.2,(-.5,.8))),cm,rim=RT),(t,'WRINKLES',620,190,140,GOLD,w,INF))
BCO=[(1,.45,.5),(1,.8,.25),(.4,.85,.65),(.45,.65,1),(.8,.55,1),(1,.6,.75),(.5,.9,.95)]
SKB_=props.SKS
def skyb(t,cm): f=plate(SKB_,cm,.1); return over(f,plate(CL,Cam(cm.cx-t*8,cm.cy,cm.z),.25,cv2.BORDER_CONSTANT))
@shot(cut(13))
def tinyb(t,i,a,b): k=sm(W_(13,'BALLOON')-.5,W_(13,'BALLOON')+.2,t); cm=cam(t,a,b,(960,520,1.08),(980,500,1.18)); return labs(fdraw(skyb(t,cm),lambda c:(balloon(c,1250,330-20*math.sin(t*2),1.7*back(cl(k*1.2))+.001,t,BCO[0],1250,620) if k>.3 else None,raisin(c,1250,690,1.7,t,1,0,(-.2,-.7),'wow'),P(c,t,i,640,480,1.55,(.8,0))),cm,rim=RT),(t,'A TINY BALLOON!',860,120,110,GOLD,W_(13,'BALLOON')-.4,INF))
@shot(cut(14))
def lift(t,i,a,b):
    o=W_(14,'ONE')-.1; m=W_(14,'MANY')-.2; w=W_(14,'WHY')-.3; u=sm(W_(14,'LIFT')-.3,W_(14,'TOP')+.3,t); y=lerp(815,420,u)-(8*math.sin(t*3)); cm=Cam(960,lerp(560,430,u),1.08); n=1+int(cl((t-m)/.7)*6)
    def d(c):
        c.set_source(lin(0,900,0,1215,(0,hx('7ecb5a')),(1,hx('2f7a3f')))); c.rectangle(-300,900,2700,600); c.fill(); line(c,[(-300,900),(2400,900)],10,INK)
        for q in range(n): X=1180+(0,-120,120,-220,220,-62,62)[q]; Y=y-(330,300,300,215,215,430,430)[q]; balloon(c,X,Y,1.05*pop(t,m+.1*q if q else o-.2)+.001,t+q,BCO[q],1180,y-50)
        raisin(c,1180,y,1.25,t,1,0,(-.1,-.7) if u<.9 else (0,.4),'bored' if t<m else 'happy',.06*math.sin(t*3)); C(c,t,i,520,930,.88,[(0,'cheer'),(o,'pointup'),(w,'shrug')],(.8,lerp(-.2,-.8,u)))
        P(c,t,i,820,430-140*u,1.0,(.8,0))
    return labs(fdraw(skyb(t,cm),d,cm,rim=RT),(t,'TOO WEAK',560,170,120,(1,.65,.6),W_(14,'WEAK')-.15,m),(t,'TOGETHER!',560,170,130,(.6,1,.6),W_(14,'TOGETHER')-.1,w),(t,'WHY NOT STAY?',480,150,96,GOLD,w,INF))
def waterline(c,t,y=330): c.save(); c.rectangle(-300,-400,2700,400+y); c.clip(); c.set_source(lin(0,-100,0,y,(0,hx('dff6ff')),(1,hx('a9e2fa')))); c.paint(); c.restore(); pts=[(x,y+8*math.sin(x*.012+t*3)) for x in range(-300,2300,20)]; line(c,pts,20,INK); line(c,pts,10,WHT)
@shot(cut(15))
def popping(t,i,a,b):
    T=[W_(15,'POP')-.05,W_(15,'POP',1)-.05,W_(15,'POP',2)-.05]; n=sum(t>q for q in T); cm=cam(t,a,b,(980,500,1.05),(1010,500,1.18))
    def d(c):
        waterline(c,t); rising(c,t,0); raisin(c,1130,430,2.5,t,1,(1,.66,.33,.0)[n],(-.3,-.8),'happy' if n==0 else 'wow',.05*math.sin(t*3))
        for q,t0 in enumerate(T):
            u=(t-t0)/.35
            if 0<u<1: [line(c,[(X+(40+70*u)*math.cos(z),Y+(40+70*u)*math.sin(z)),(X+(65+100*u)*math.cos(z),Y+(65+100*u)*math.sin(z))],11,(1,1,1,1-u)) for X,Y in(((930,320),(1330,330)),((1040,260),(1290,540)),((1210,250),(900,480)))[q] for z in np.arange(0,6.2,.9)]
        P(c,t,i,480,450,1.45,(.9,0))
    return labs(fdraw(plate(UND,cm,.3),d,cm,rim=RT),*[(t,'POP!',(900,1250,1580)[q],(170,130,210)[q],130,[(1,.55,.6),GOLD,(.6,1,.7)][q],T[q],INF) for q in range(3)])
@shot(cut(16))
def again(t,i,a,b):
    dn=W_(16,'DOWN')-.2; nw=W_(16,'NEW')-.2; st_=W_(16,'DANCE')-.2; y=lerp(330,850,sm(dn-.3,nw,t)); y=lerp(y,300,sm(st_,b+.5,t)); bu=sm(nw,st_,t); cm=cam(t,a,b,(960,540,1.0),(980,560,1.1))
    def d(c): c.set_source(lin(0,920,0,1215,(0,hx('5fb0e8')),(1,hx('1d4f9a')))); c.rectangle(-300,925,2700,500); c.fill(); line(c,[(-300,925),(2400,925)],10,(1,1,1,.5)); rising(c,t,20 if t>nw-.5 else 8,8); raisin(c,1100,y,1.9,t,1,bu,(-.2,.5 if t<nw else -.5),'wow' if t<nw else 'happy',.2*math.sin(t*3)); C(c,t,i,480,930,.86,[(0,'open'),(dn,'point'),(st_,'cheer')],(.8,0),helmet=True); P(c,t,i,1600,430,1.05,(-.8,.3),helmet=True)
    return labs(fdraw(plate(UND,cm,.3),d,cm,rim=RT),(t,'DOWN...',620,150,120,(1,.7,.65),dn,nw),(t,'NEW BUBBLES!',700,150,120,(.65,.92,1),nw,st_),(t,'UP AGAIN!',660,150,130,GOLD,st_,INF))
@shot(cut(17))
def shoes(t,i,a,b):
    s=W_(17,'STOP')-.3; cm=cam(t,a,b,(980,540,1.12),(960,540,1.2)); return labs(stage(t,cm,lambda c:(stand(c,GA+200,880,'ffcf4a'),raisin(c,960,790-80*abs(math.sin(t*5)),1.45,t,1,0,(0,0),'happy',.35*math.sin(t*5)),[c.save() or c.translate(960+e*70,900-80*abs(math.sin(t*5))) or oval(c,0,0,46,22,(1,.35,.4),8) or c.restore() for e in(-1,1)] if 0 else None,P(c,t,i,1390,430,1.35,(-.7,.3)))),(t,'WHEN DOES IT STOP?',960,250,100,GOLD,W_(17,'WHEN')-.1,INF))
@shot(cut(18))
def flat(t,i,a,b):
    T=[W_(18,w)-.12 for w in('GAS','BUBBLES','DANCING')]; g=W_(18,'GONE')-.2; cm=cam(t,a,b,(960,560,1.12),(970,600,1.26)); f=stage(t,cm,lambda c:(stand(c,960,GY,'ff9ac0'),glass_(c,960,GY,.95,t,1 if t<g else 0,[(0,(1-sm(g,g+1.2,t))*.8,.5*(t<g),'happy' if t<g else 'bored'),(1,(1-sm(g+.2,g+1.5,t))*.5,.5*(t<g),'happy' if t<g else 'bored')]),C(c,t,i,460,930,.86,[(0,'open'),(T[0],'shrug')],(.8,0)),P(c,t,i,1460,520,1.15,(-.8,.3))),1-.5*sm(g,b,t)); return labs(f,*[(t,s,x,230,74,(1,.72,.66),T[q],INF) for q,(s,x) in enumerate((('NO GAS',430),('NO BUBBLES',960),('NO DANCE',1510)))])
@shot(cut(19))
def reminder(t,i,a,b): cm=cam(t,a,b,(980,500,1.3),(1010,490,1.4)); return stage(t,cm,lambda c:(C(c,t,i,650,930,.90,R0,(.8,-.2)),P(c,t,i,1100,500,1.5,(-.3,0),shadow=925)))
@shot(cut(20))
def answer(t,i,a,b):
    T=[a]+[W_(20,'BUBBLES')-.15,W_(20,'POP')-.45,W_(20,'DOWN')-.2]; n=sum(t>=q for q in T)-1; cm=Cam(960,540,1.0)
    def d(c):
        for q in range(4):
            x=240+q*480; k=pop(t,T[q]-.05 if q else a-.5)
            if k<=0: continue
            c.save(); c.translate(x,560); c.scale(k,k); rrect(c,-210,-330,420,620,40); c.set_source(lin(0,-330,0,290,(0,hx('bfeeff')),(1,hx('2f86d8')))); c.fill_preserve(); st(c,12); u=t-T[q]; y=(150,150-300*cl(u/1.2),-170,-170+330*cl(u/1.1))[q]; bu=(0,1,max(0,1-u*1.1),0)[q]; raisin(c,0,y,1.15,t+q,1,bu,(0,(.3,-.6,-.4,.6)[q]),('wow','happy','wow','happy')[q],.1*math.sin(t*3+q)); disc(c,-160,-280,42,GOLD,9); text(c,str(q+1),-160,-280,54,WHT,1,.2); c.restore()
    return labs(fdraw(plate(THE,cam(t,a,b,(960,540,1.0),(960,540,1.05)),.3),d,cm),*[(t,s,240+q*480,935 if 0 else 180,84,WHT,T[q],INF) for q,s in enumerate(('SINK','LIFT','POP','SINK'))])
KTB=sets.room(True)
@shot(cut(21))
def challenge(t,i,a,b):
    d_=W_(21,'DROP')-.2; wh=W_(21,'WHICH')-.15; cm=cam(t,a,b,(940,550,1.08),(1000,560,1.18)); f=plate(KTB,cm,.6)
    def d(c):
        C(c,t,i,560,930,.92,[(0,'open'),(d_,'point')],(.1,0) if t<d_ else (.8,0)); table_(c); rs=[]
        for q in range(5): u=(t-d_-.28*q)/.4; h,bu=cyc(t,q*.21,4.2); s_=sm(d_+1.2+.28*q,d_+2.2+.28*q,t); rs.append((q,lerp(2.0,0,cl(u)) if u<1 else h*s_,bu if u>1 else 0)) if u>0 else None
        glass_(c,1190,915,1.05,t,1,rs,acc=False); P(c,t,i,1640,440,1.15,(-.8,.3))
    return labs(fdraw(f,d,cm,rim=((1,.95,.8),-4,3)),(t,'YOUR CHALLENGE',960,110,116,GOLD,W_(21,'CHALLENGE')-.2,W_(21,'WITH')-.1),(t,'WITH A GROWN-UP',960,110,110,WHT,W_(21,'WITH')-.1,wh),(t,'WHO IS FIRST?',960,110,120,(.6,1,.6),wh,INF))
@shot(cut(22))
def goray(t,i,a,b): cm=cam(t,a,b,(1000,540,1.15),(1020,500,1.28)); h=sm(a,b-.2,t); return fdraw(plate(KTB,cm,.6),lambda c:(table_(c),glass_(c,1190,915,1.15,t,1,[(0,h*.55,1),(1,h,1)]),P(c,t,i,690,480,1.6,(.8,-.2),rot=10*math.sin(t*12))),cm,rim=((1,.95,.8),-4,3))
@shot(cut(23))
def words(t,i,a,b):
    f=blurred(plate(THE,Cam(960,540,1.1),.6)); c=LA.clear()
    def draw(c,j,p,t):
        c.set_source(lin(0,-195,0,195,(0,hx('bfeeff')),(1,hx(('2f86d8','3a9ad8','f0a35a')[j])))); c.paint()
        if j==0: [ (disc(c,x+8*math.sin(t*2+x),y-30*p,R*(1+.15*math.sin(3.1*p)),(1,1,1,.3)),c.new_path(),c.arc(x+8*math.sin(t*2+x),y-30*p,R*(1+.15*math.sin(3.1*p)),0,7),c.set_source_rgb(1,1,1),c.set_line_width(8),c.stroke(),disc(c,x-R*.35+8*math.sin(t*2+x),y-30*p-R*.35,R*.2,WHT)) for x,y,R in((-90,60,62),(60,-30,86),(140,110,36),(-110,-90,34))]
        elif j==1: waterline(c,t,-110); raisin(c,0,lerp(-70,115,p),1.0,t,0,0,(0,.5),'wow')
        else: raisin(c,0,10,1.9*(1+.05*math.sin(3.1*p)),t,1,0,(0,0),acc=False)
    vocab(c,t,a,[('BUBBLE','a tiny ball of gas','2f86d8',W_(23,'BUBBLE')),('SINK','go down in water','c0562b',W_(23,'SINK')),('WRINKLE','a small fold','9a4fa0',W_(23,'WRINKLE'))],draw); return over(f,LA.arr())
@shot(cut(24))
def bye(t,i,a,b):
    cm=cam(t,a,b,(960,560,1.18),(960,540,1.02)); w=sm(a+.3,a+.7,t); ar=poses(t,[(0,'open'),(a+.3,'wave')]); ar=[ar[0],[ar[1][0],ar[1][1]+24*math.sin(t*10)*w]]; mo,ta=moth(i,t,'cap')
    return labs(stage(t,cm,lambda c:(boy(c,620,930,.92,t,ar,mo,(.1,0),talk=ta*.4),P(c,t,i,1420,470,1.2,(0,0)),stand(c,1010,880,'ffcf4a'),[raisin(c,910+q*200,800-40*abs(math.sin(t*5+q)),.95,t+q,q,0,(0,0)) for q in(0,1)])),(t,'See you next time!',960,255,100,WHT,W_(24,'SEE')-.1,INF))
@shot(cut(25))
def teaser(t,i,a,b):
    import corn_props as CO; p_=W_(25,'POPS')-.05; cm=cam(t,a,b,(960,540,1.05),(1000,540,1.2)); f=plate(CO.WARM,cm,.3); wh=W_(25,'WHERE')-.1
    def d(c): CO.kernel(c,1180,640,2.1*(1+.03*math.sin(t*30)*(t<p_)),t,look=(-.3,0)) if t<p_ else CO.fluff(c,1180,600,2.0*back(cl((t-p_)/.3)),t,look=(-.3,0)); P(c,t,i,600,480,1.5,(.8,.1))
    return labs(fdraw(f,d,cm,rim=((1,.9,.6),-4,3)),(t,'NEXT TIME',480,140,110,WHT,a+.1,wh),(t,'POP!',1400,210,170,GOLD,p_,INF))
Q=SFXN; SFX=[Q('pop',l,w,-.1) for l,w in((0,'FIZZY'),(1,'HOW'),(2,'PLAIN'),(2,'FIZZY'),(3,'ROSIE'),(3,'RAY'),(5,'SITS'),(6,'HEAVIER'),(6,'SIT'),(8,'WHO'),(10,'LOOK'),(11,'BUBBLES'),(12,'CARBON'),(12,'WRINKLES'),(14,'TOGETHER'),(17,'WHEN'),(18,'GAS'),(18,'BUBBLES'),(18,'DANCING'),(20,'BUBBLES'),(21,'CHALLENGE'),(21,'WHICH'),(23,'BUBBLE'),(23,'SINK'),(23,'WRINKLE'))]
SFX+=[Q('shim',0,'DANCE',-.2,.18),Q('ding',2,'WELCOME',0,.25),Q('splash',4,'PLOP',0,.45),Q('splash',7,'PLOP',0,.45),Q('up',8,'UP',-.05,.16),Q('down',8,'DOWN',-.05,.16),Q('up',8,'UP',-.05,.16,3),Q('up',13,'BALLOON',-.4,.12),Q('up',14,'LIFT',-.1,.14),Q('boing',7,'WIGGLING',-.1,.22),Q('pop',15,'POP',0,.45),Q('pop',15,'POP',0,.45,1),Q('pop',15,'POP',0,.45,2),Q('down',16,'DOWN',-.1,.13),Q('pop',20,'POP',-.1,.4),Q('ding',22,'GO',.4,.25),Q('pop',25,'POPS',-.05,.45)]+[('drip',W_(21,'DROP')+.2+.28*q,.25) for q in range(5)]
if __name__=='__main__': run(SFX,('ask','bubs','popping','words','tinyb','lift'))
