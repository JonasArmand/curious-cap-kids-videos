"""LOOPS: 0 MAIN what would you do with a tail? | 1 which one? the wheel | 2 monkey: holds on | 3 kangaroo: an extra leg | 4 dog: talks; do you already have a bit of a tail? | 5 who has it? | 6 the tailbone | 7 which one would you pick? (back to line 0).
Facts: Live Science (some monkeys grip branches with the tail and it holds their weight; the kangaroo uses it like a tripod), University of Melbourne (the tailbone is what is left of a tail)."""
import os; os.environ['CCK_V']='1'
from shots import *; from short_common import top,WH
L=[('cap',"What if you had a tail? What would you do with it?"),('pip',"First, you need to pick one. Spin the wheel!"),('cap',"A monkey tail! Some monkeys can hang from a branch with it. Look, no hands!"),('pip',"Now a kangaroo tail! It holds you up, like an extra leg."),('cap',"And a dog tail can say, I am happy! But wait. You already have a tiny bit of a tail."),('pip',"What? Where is it?"),('cap',"At the very bottom of your back is a little bone. It is called the tailbone!"),('pip',"So, which tail would you pick?")]
S,E,TOTAL=load('what_if_you_had_a_tail_v7',L,lead=.35,gap=.4,tail=1.5)
PUR=props.macro([(.80,.62,1.),(.42,.26,.74),(.95,.8,1),(.7,.5,.95),(1,.7,.85)],91); JUN=props.macro([(.55,.85,.40),(.12,.42,.26),(.8,.95,.5),(.35,.7,.35),(.95,.95,.6)],92); OUT=sets.sky((0,hx('ff9d5c')),(.6,hx('ffd48a')),(1,hx('fff0c0'))); ROS=props.macro([(1,.74,.80),(.86,.40,.56),(1,.9,.9),(1,.6,.7),(1,.85,.6)],93); RS=((1,.95,.82),-4,3)
TC=dict(monkey=((.62,.40,.26),),kanga=((.86,.58,.36),),dog=((1,.80,.48),))
def scr(f,*q): c=LA.clear(); [top(c,a,b,y,WH,col,t,t0) for t,a,b,y,col,t0 in q]; return over(f,LA.arr())
def tail(c,pts,w0,w1,col):
    """tapered tail through points (smooth)"""
    P_=[]; n=len(pts)
    for q in range((n-1)*12+1):
        u=q/12; k=min(int(u),n-2); f=u-k; g=lambda z:pts[max(0,min(n-1,z))]; p0,p1,p2,p3=g(k-1),g(k),g(k+1),g(k+2); P_.append(tuple(.5*((2*p1[z])+(-p0[z]+p2[z])*f+(2*p0[z]-5*p1[z]+4*p2[z]-p3[z])*f*f+(-p0[z]+3*p1[z]-3*p2[z]+p3[z])*f**3) for z in(0,1)))
    m=len(P_)-1; [disc(c,x,y,lerp(w0,w1,q/m)/2+8,INK) for q,(x,y) in enumerate(P_)]; [disc(c,x,y,lerp(w0,w1,q/m)/2,col) for q,(x,y) in enumerate(P_)]; [disc(c,x-w0*.08,y-lerp(w0,w1,q/m)*.18,lerp(w0,w1,q/m)*.18,mix3(col,WHT,.35)) for q,(x,y) in enumerate(P_)]
def tboy(c,t,i,x,y,k,kind,keys=R0,look=(0,0),wag=0.,**kw):
    s=k; hx_,hy=x-40*k,y-195*k
    if kind=='monkey': tail(c,[(hx_,hy),(x-190*s,y-120*s),(x-270*s,y-240*s),(x-220*s,y-370*s+14*math.sin(t*3)),(x-150*s,y-330*s)],40*s,26*s,TC[kind][0])
    elif kind=='kanga': tail(c,[(hx_,hy),(x-150*s,y-110*s),(x-260*s,y-30*s),(x-370*s,y-22*s)],96*s,34*s,TC[kind][0])
    elif kind=='dog': a=.9*math.sin(t*13)*wag; tail(c,[(hx_,hy),(x-120*s,y-240*s),(x-(185-50*a)*s,y-330*s),(x-(200-120*a)*s,y-430*s)],52*s,30*s,TC[kind][0])
    C(c,t,i,x,y,k,keys,look,**kw)
def wheel(c,x,y,s,a,t):
    c.save(); c.translate(x,y); c.scale(s,s); disc(c,8,18,312,(0,0,.1,.3)); disc(c,0,0,304,(1,.83,.32),14); K=('monkey','kanga','dog'); BG=[hx('9be08a'),hx('ffd08a'),hx('ffa8c0')]
    for q in range(6): c.new_path(); c.move_to(0,0); c.arc(0,0,268,a+q*math.pi/3-math.pi/6-math.pi/2,a+q*math.pi/3+math.pi/6-math.pi/2); c.close_path(); c.set_source_rgba(*BG[q%3]); c.fill_preserve(); st(c,9)
    for q in range(6):
        c.save(); c.rotate(a+q*math.pi/3); c.translate(0,-175); k=K[q%3]
        if k=='monkey': tail(c,[(-30,50),(-40,-10),(0,-55),(40,-20),(12,6)],22,16,TC[k][0])
        elif k=='kanga': tail(c,[(-44,-46),(-20,10),(50,40)],52,18,TC[k][0])
        else: tail(c,[(-10,52),(-16,-4),(20,-52)],38,24,TC[k][0])
        c.restore()
    disc(c,0,0,44,(1,.42,.48),12); star5_(c,0,0,26,WHT); [disc(c,286*math.cos(q*.524),286*math.sin(q*.524),11,WHT if (q+int(t*5))%2 else (1,.5,.4),4) for q in range(12)]; poly(c,[(-34,-345),(34,-345),(0,-262)],(1,.35,.42),11); c.restore()
from raisin_props import star5_
@shot(0)
def ask(t,i,a,b):
    w=W_(0,'WHAT',1)-.1; cm=cam(t,a,b,(960,600,1.0),(960,580,1.10)); q=int(max(0,t-a)/.95)%3; kd=('dog','monkey','kanga')[q]; return scr(fdraw(plate(PUR,cm,.3),lambda c:(shade(c,960,1130,300),tboy(c,t,i,985,1130,1.0,kd,[(0,'open'),(w,'shrug')],(-.7,.4) if t<w else (.1,0),wag=1),P(c,t,i,1200,400,1.0,(-.8,.6))),cm,rim=RS),(t,'what if you','HAD A TAIL?',190,GOLD,a) if t<w else (t,'what would you','DO WITH IT?',190,(.65,.95,1),w))
@shot(cut(1))
def spin(t,i,a,b): sp=W_(1,'SPIN')-.1; u=max(0,t-sp); d=b-sp-.1; ang=.5+12.566*2*(1-(1-cl(u/d))**3) -.5*sm(sp,b-.1,t); cm=cam(t,a,b,(960,600,1.0),(960,580,1.08)); return scr(fdraw(plate(PUR,cm,.3),lambda c:(wheel(c,960,520,1.0,ang,t),P(c,t,i,1130,980,1.25,(-.5,-.8))),cm,rim=RS),(t,'pick','ONE!',150,GOLD,W_(1,'PICK')-.2) if t<sp else (t,'spin','THE WHEEL!',150,GOLD,sp))
@shot(cut(2))
def monkey(t,i,a,b):
    h=W_(2,'HANG')-.35; lo=W_(2,'LOOK')-.1; cm=cam(t,a,b,(960,600,1.0),(960,600,1.08)); f=plate(JUN,cm,.3)
    def d(c):
        if t<h: shade(c,960,1130,300); tboy(c,t,i,985,1130,1.0,'monkey',[(0,'cheer')],(-.6,.3)); return
        line(c,[(380,225),(1560,205)],92,INK); line(c,[(380,225),(1560,205)],68,(.60,.40,.26)); [oval(c,x,y,60,30,(.42,.78,.35),9) for x,y in((640,160),(720,290),(1290,140),(1230,285))]; sw=.16*math.sin(t*2.6); c.save(); c.translate(960,215); c.rotate(sw)
        k=.88; c.save(); c.translate(0,190); c.rotate(math.pi); c.translate(0,195*k); C(c,t,i,0,0,k,[(0,'open'),(lo,'cheer')],(0,0),shadow=0); c.restore()
        tail(c,[(0,205),(24,110),(46,10),(20,-52),(-34,-46),(-46,14),(-8,56)],42,26,TC['monkey'][0]); c.restore(); P(c,t,i,1190,1010,.95,(-.7,-.3))
    return scr(fdraw(f,d,cm,rim=RS),(t,'a','MONKEY TAIL!',170,GOLD,a+.05) if t<h else (t,'hang','ON!',150,GOLD,h) if t<lo else (t,'look,','NO HANDS!',150,(.65,.95,1),lo))
@shot(cut(3))
def kanga(t,i,a,b):
    hd=W_(3,'HOLDS')-.2; k=sm(hd,hd+.4,t); cm=cam(t,a,b,(960,600,1.0),(940,610,1.08)); f=plate(OUT,cm,.2)
    def d(c):
        disc(c,1180,330,110,(1,.96,.7)); c.set_source(lin(0,1090,0,1300,(0,hx('d9824a')),(1,hx('9a4a2c')))); c.rectangle(300,1090,1400,700); c.fill(); line(c,[(300,1090),(1700,1090)],10,INK); c.save(); c.translate(1010,1130); c.rotate(-.20*k); c.translate(-1010,-1130-70*k*0); 
        C2=[(0,'cheer'),(hd,'open')]; c.restore(); L_=70*k; x=1010; y=1130-L_
        tail(c,[(x-40,y-195),(x-150,y-120),(x-235,1090),(x-330,1112)],104,38,TC['kanga'][0]); shade(c,x,1130,200,.3); C(c,t,i,x,y,1.0,C2,(-.4,.3),tilt=-6*k,shadow=0); P(c,t,i,1190,480,1.0,(-.7,.6)); [line(c,[(960+e*100+40,1125),(960+e*100+40,1090)],0.01,WHT) for e in(0,)]
    return scr(fdraw(f,d,cm,rim=((.7,.95,1),-4,3)),(t,'a','KANGAROO TAIL!',170,WH,a+.05) if t<W_(3,'EXTRA')-.2 else (t,'like an','EXTRA LEG!',170,WH,W_(3,'EXTRA')-.2))
@shot(cut(4))
def dog(t,i,a,b):
    hp=W_(4,'HAPPY')-.3; bt=W_(4,'BUT')-.15; ty=W_(4,'TINY')-.2; cm=cam(t,a,b,(960,600,1.0),(960,590,1.10)); f=plate(ROS,cm,.3)
    def d(c):
        shade(c,980,1130,300)
        if t<bt: tboy(c,t,i,985,1130,1.0,'dog',[(0,'open'),(hp,'cheer')],(-.6,.2),wag=1 if t>hp-.6 else .3); [text(c,'♥',0,0,1) if 0 else heart(c,700+q*180,lerp(620,250,((t*.6+q*.3)%1)),.6*math.sin(math.pi*((t*.6+q*.3)%1))+.01) for q in range(3)] if t>hp else None
        else: C(c,t,i,960,1130,1.05,[(0,'cheer'),(bt,'pointup'),(ty,'point')],(.2,0)); P(c,t,i,1200,540,1.0,(-.8,.2),mouth=.5)
    return scr(fdraw(f,d,cm,rim=RS),(t,'a dog tail says','I AM HAPPY!',170,WH,hp) if t<bt else (t,'you already have','A TINY BIT!',170,GOLD,ty))
def heart(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(0,60); c.curve_to(-120,-20,-60,-96,0,-36); c.curve_to(60,-96,120,-20,0,60); c.close_path(); c.set_source_rgb(1,.35,.5); c.fill_preserve(); st(c,12); c.restore()
@shot(cut(5))
def whereq(t,i,a,b): cm=cam(t,a,b,(960,600,1.0),(960,590,1.12)); a_=math.sin((t-a)*7)*20; return scr(fdraw(plate(PUR,cm,.3),lambda c:P(c,t,i,960,640,2.5,(math.sin((t-a)*5),.5),rot=a_),cm,rim=RS),(t,'where','IS IT?',210,GOLD,W_(5,'WHERE')-.1))
@shot(cut(6))
def bone(t,i,a,b):
    bo=W_(6,'BONE')-.4; tb=W_(6,'TAILBONE')-.2; k=sm(a+.2,bo+.3,t); cm=Cam(960,lerp(560,680,k),lerp(1.0,1.28,k)+.03*(t-a)); f=plate(PUR,cm,.3); f=cv2.addWeighted(f,.45,np.full_like(f,(90,40,20)),.55,0)
    def d(c):
        c.new_path(); c.move_to(700,420); c.curve_to(690,560,640,820,700,1300); c.line_to(1220,1300); c.curve_to(1280,820,1230,600,1220,420); c.curve_to(1120,360,800,360,700,420); c.close_path(); c.set_source(lin(0,250,0,1250,(0,(.35,.75,.95,.55)),(1,(.15,.40,.75,.6)))); c.fill_preserve(); c.set_source_rgba(.75,.95,1,.9); c.set_line_width(9); c.stroke()
        for q in range(2,9): y=330+q*62; w=44+q*4; [oval(c,960+e*(w+16),y,20,11,(.93,.96,1),7) for e in(-1,1)]; rrect(c,960-w/1.4,y-23,w*1.43,46,16); c.set_source(lin(0,y-23,0,y+23,(0,WHT),(1,(.80,.88,.96)))); c.fill_preserve(); st(c,8)
        poly(c,[(880,880),(1040,880),(1000,985),(920,985)],(.90,.94,1),9); g=pop(t,bo)*(1+.05*math.sin(t*6)); 
        if g>0: disc(c,960,1030,120*g,(1,.85,.3,.35)); disc(c,960,1030,86*g,(1,.85,.3,.35))
        for q in range(4): r_=26-q*5; oval(c,960+4*math.sin(q),1006+q*30,r_+4,16,GOLD if t>bo else (.90,.94,1),7)
        if t>bo: line(c,[(1190,900),(1035,1010)],30,INK); line(c,[(1190,900),(1035,1010)],15,GOLD); poly(c,[(1010,1030),(1065,955),(1085,1030)],GOLD,8)
    return scr(fdraw(f,d,cm),(t,'at the bottom','OF YOUR BACK',170,WH,W_(6,'BOTTOM')-.2) if t<tb else (t,'the','TAILBONE',170,GOLD,tb))
@shot(cut(7))
def pick(t,i,a,b):
    cm=cam(t,a,b,(960,600,1.0),(960,590,1.06)); f=plate(PUR,cm,.3)
    def d(c):
        for q,(kd,x,y) in enumerate((('monkey',830,700),('kanga',1190,720),('dog',810,1200))): shade(c,x,y,130); tboy(c,t+q,i,x,y,.52,kd,[(0,'cheer' if int(t*2)%3==q else 'open')],(0,0),wag=1,mouth=0,talk=0)
        P(c,t,i,1150,1050,1.3,(-.1,-.1))
    return scr(fdraw(f,d,cm,rim=RS),(t,'which tail','WOULD YOU PICK?',190,GOLD,W_(7,'WHICH')-.1))
Q=SFXN; SFX=[Q('boing',0,'TAIL',-.1,.25),Q('pop',0,'WHAT',-.1,.25,1),Q('pop',2,'MONKEY',-.2),Q('up',2,'HANG',-.3,.14),Q('pop',2,'LOOK',-.1),Q('pop',3,'KANGAROO',-.2),Q('boing',3,'HOLDS',-.1,.25),Q('pop',4,'HAPPY',-.2),Q('pop',4,'TINY',-.2),Q('pop',5,'WHERE',-.1),Q('pop',6,'BOTTOM',-.2),Q('shim',6,'BONE',-.3,.18),Q('ding',6,'TAILBONE',-.1,.25),Q('pop',7,'WHICH',-.1)]+[('click',W_(1,'SPIN')+.11*q*(1+.05*q),.25) for q in range(9)]
if __name__=='__main__': run(SFX,())
