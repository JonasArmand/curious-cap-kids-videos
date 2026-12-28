"""LOOPS: 0 MAIN what happens? who said that? | 1 the tummy? | 2 the diaphragm jumps | 3 where does the hic come from? | 4 a little gate snaps shut | 5 why do we do it? | 6 scientists are not sure; it goes away by itself | 7 hic! (back to line 0).
Facts: Ask Dr. Universe/Washington State University, Penn State Health, Dartmouth (diaphragm contracts, vocal cords snap shut, purpose unknown, eating or drinking too much can start it)."""
import os; os.environ['CCK_V']='1'
from shots import *; from short_common import top,WH; from props_seed import INB as PINK
L=[('cap',"What happens when you hiccup? Hick! Hey, who said that?"),('pip',"It came from inside you! What is going on in there?"),('cap',"Under my lungs is a big, stretchy muscle, called the diaphragm. It moves down, and I breathe in. But today, it jumped!"),('pip',"It jumped? So where does the hick sound come from?"),('cap',"Air rushes in. Then a little gate in my throat snaps shut. Hick!"),('pip',"But why do we do it?"),('cap',"Scientists are still not sure! But most hiccups go away all by themselves."),('pip',"Good! Mine are all gone. Hick!")]
S,E,TOTAL=load('what_happens_when_you_hiccup_v7',L,lead=.35,gap=.4,tail=1.5)
for k,(a_,b_,ws,li) in enumerate(ep.WORDS): ep.WORDS[k]=(a_,b_,[(x,y,w.replace('HICK','HIC')) for x,y,w in ws],li)
YEL_=props.macro([(1,.86,.42),(.95,.55,.30),(1,.95,.65),(1,.75,.4),(1,.62,.5)],81); MNT=props.macro([(.50,.88,.76),(.16,.52,.56),(.75,1,.88),(.4,.8,.75),(.95,1,.75)],82); RS=((1,.95,.82),-4,3)
H0=W_(0,'HICK')-.03; H4=W_(4,'HICK')-.03; H7=W_(7,'HICK')-.03
def scr(f,*q): c=LA.clear(); [top(c,a,b,y,WH,col,t,t0) for t,a,b,y,col,t0 in q]; return over(f,LA.arr())
def kick(t,t0): u=t-t0; return math.exp(-5*u)*abs(math.cos(u*9)) if u>0 else 0.
def hicb(c,x,y,s,t,t0,txt='HIC!'):
    k=pop(t,t0,.3)
    if k>.01 and t<t0+1.1: c.save(); c.translate(x,y); c.scale(k*s,k*s); c.rotate(-.1); poly(c,[((150 if q%2 else 215)*math.cos(q*math.pi/9),(95 if q%2 else 135)*math.sin(q*math.pi/9)) for q in range(18)],(1,.42,.46),12); text(c,txt,0,0,120,WHT,1,.16); c.restore()
def torso(c,x,y,s,t,dia,gate,air=0.):
    """see-through chest: throat with gate, two lungs, diaphragm. dia -1 (up) .. 1 (down); gate 0 open .. 1 shut"""
    c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-290,-250,580,640,170); c.set_source(lin(0,-250,0,390,(0,hx('5fe0dc')),(1,hx('1a8f9c')))); c.fill_preserve(); st(c,16); rrect(c,-240,-200,480,540,140); c.set_source(lin(0,-200,0,340,(0,hx('fff0e6')),(1,hx('ffc9b8')))); c.fill_preserve(); st(c,10)
    line(c,[(0,-350),(0,-110)],104,INK); line(c,[(0,-350),(0,-110)],80,hx('ffe3dc')[:3]); [line(c,[(0,-110),(e*70,-50)],58,INK) for e in(-1,1)]; [line(c,[(0,-110),(e*70,-50)],36,hx('ffe3dc')[:3]) for e in(-1,1)]; line(c,[(0,-150),(0,-110)],80,hx('ffe3dc')[:3])
    q=1+.10*dia
    for e in(-1,1): c.save(); c.translate(e*112,20); c.scale(q,q*(1+.05*dia)); c.new_path(); c.move_to(-e*36,-110); c.curve_to(e*30,-170,e*96,-60,e*98,60); c.curve_to(e*98,130,e*20,120,-e*50,96); c.curve_to(-e*70,40,-e*66,-60,-e*36,-110); c.close_path(); c.set_source(rad(-10,-20,8,0,0,150,(0,hx('ffc0cc')),(1,hx('ee6f8c')))); c.fill_preserve(); st(c,11); c.restore()
    Y=205+58*dia; c.new_path(); c.move_to(-225,250); c.curve_to(-140,Y-95+40*dia,140,Y-95+40*dia,225,250); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(58); c.stroke_preserve(); c.set_source_rgb(.93,.32,.36); c.set_line_width(36); c.stroke(); yy=250*.25+(Y-95+40*dia)*.75; [disc(c,e*26,yy-4,10,WHT,4) for e in(-1,1)]; [disc(c,e*26,yy-3,5,INK) for e in(-1,1)]
    g=lerp(1.25,0,gate)
    for e in(-1,1): X=e*44; line(c,[(X,-275),(X-e*42*math.cos(g),-275+42*math.sin(g))],25,INK); line(c,[(X,-275),(X-e*42*math.cos(g),-275+42*math.sin(g))],13,(1,.80,.25))
    if air>0:
        for z in range(7): p=(t*1.6+z/7)%1; disc(c,12*math.sin(z*2),lerp(-350,-120,p),13,(.45,.80,1,air*math.sin(math.pi*p)),4)
    c.restore()
@shot(0)
def ask(t,i,a,b): w=W_(0,'WHO')-.15; k=kick(t,H0); cm=cam(t,a,b,(960,600,1.0),(960,560,1.10)); return scr(fdraw(plate(YEL_,cm,.3),lambda c:(C(c,t,i,890,1130,1.25,[(0,'open'),(H0,'cheer'),(w,'shrug')],(.2,0) if t<w else (.7,.1),hop=95*k,eyes='auto'),P(c,t,i,1205,480,1.05,(-.8,.2)),hicb(c,1130,310,.75,t,H0)),cm,rim=RS),(t,'what happens when','YOU HICCUP?',190,GOLD,a) if t<w-.1 else (t,'who','SAID THAT?',190,GOLD,w))
@shot(cut(1))
def inq(t,i,a,b): cm=cam(t,a,b,(960,600,1.05),(950,650,1.25)); return scr(fdraw(plate(YEL_,cm,.3),lambda c:(C(c,t,i,850,1130,1.2,[(0,'shrug')],(.5,.5)),P(c,t,i,1150,690,1.3,(-1,.5))),cm,rim=RS),(t,'what is going on','IN THERE?',190,GOLD,W_(1,'WHAT')-.1))
@shot(cut(2))
def dia(t,i,a,b):
    dn=W_(2,'DOWN')-.2; ju=W_(2,'JUMPED')-.1; di=W_(2,'DIAPHRAGM')-.2; bt=W_(2,'BUT')-.1; v=lerp(-.4,1,sm(dn,dn+.7,t)); v=lerp(v,-.4,sm(bt-.1,ju-.1,t)); 
    if t>ju: v=1.35*math.cos((t-ju)*13)*math.exp(-1.6*(t-ju))
    cm=cam(t,a,b,(960,590,1.0),(960,610,1.10)); q=(t,'a big stretchy','MUSCLE',180,WH,W_(2,'MUSCLE')-.2) if t<di else (t,'the','DIAPHRAGM',180,(1,.62,.60),di) if t<dn else (t,'down =','BREATHE IN',180,(.6,.9,1),dn) if t<bt else (t,'but today it','JUMPED!',180,GOLD,ju)
    return scr(fdraw(plate(MNT,cm,.3),lambda c:(torso(c,960,550,.96,t,v,0,1 if dn<t<bt or t>ju else 0),[line(c,[(960+e*300,730-20*z),(960+e*(325+12*z),700-30*z)],13,WHT) for e in(-1,1) for z in(0,1,2)] if t>ju else None),cm,rim=RS),q)
@shot(cut(3))
def wherehic(t,i,a,b): cm=cam(t,a,b,(960,600,1.0),(960,580,1.12)); return scr(fdraw(plate(YEL_,cm,.3),lambda c:(P(c,t,i,960,660,2.5,(0,-.3)),),cm,rim=RS),(t,'who makes the','HIC SOUND?',220,GOLD,W_(3,'HICK')-.2))
@shot(cut(4))
def gate(t,i,a,b):
    sn=W_(4,'SNAPS')-.05; g=back(cl((t-sn)/.13)); k=kick(t,H4); z=sm(W_(4,'THEN')-.2,W_(4,'THEN')+.4,t); cm=Cam(960,lerp(600,410,z)-20*k,lerp(1.0,1.75,z)); ga=W_(4,'GATE')-.2; q=(t,'air','RUSHES IN',180,(.6,.9,1),W_(4,'RUSHES')-.2) if t<ga else (t,'a little','GATE',180,GOLD,ga) if t<sn else (t,'snaps','SHUT!',180,(1,.62,.60),sn)
    return scr(fdraw(plate(MNT,cm,.3),lambda c:(torso(c,960,640,1.12,t,1.2-.8*g,g,1-g),hicb(c,1140,250,.55,t,H4)),cm,rim=RS),q)
@shot(cut(5))
def whyd(t,i,a,b): cm=cam(t,a,b,(960,600,1.0),(960,590,1.1)); return scr(fdraw(plate(YEL_,cm,.3),lambda c:(C(c,t,i,830,1130,1.1,[(0,'think')],(.7,-.3)),P(c,t,i,1160,640,1.5,(-.7,0))),cm,rim=RS),(t,'but','WHY?',200,GOLD,W_(5,'WHY')-.1))
def sci(c,x,y,s,t,i):
    P(c,t,i,x,y,s,(-.3,.2)); c.save(); c.translate(x,y+14*math.sin(t*3.2)); c.scale(s,s); [ (c.new_path(),c.arc(e*27,-14,25,0,7),st(c,7)) for e in(-1,1)]; c.restore()
@shot(cut(6))
def notsure(t,i,a,b):
    bt=W_(6,'BUT')-.12; cm=cam(t,a,b,(960,600,1.0),(960,590,1.1)); 
    def d(c):
        C(c,t,i,830,1130,1.1,[(0,'shrug'),(bt,'open')],(.3,-.1)); sci(c,1170,700,1.3,t,i)
        if t<bt: [text(c,'?',700+q*175,380+30*math.sin(t*3+q),150,((1,.86,.3),(.6,.95,1),(1,.62,.75),(.7,1,.6))[q],1,.18,scale=pop(t,a+.12*q)) for q in range(4)]
        else: [hicb2(c,800+q*170+60*math.sin(t+q),lerp(560,-60,cl((t-bt-.25*q)/2.2)),.42*(1-.6*cl((t-bt-.25*q)/2.2))) for q in range(3)]
    return scr(fdraw(plate(MNT,cm,.3),d,cm,rim=RS),(t,'scientists are','NOT SURE!',180,GOLD,W_(6,'NOT')-.2) if t<bt else (t,'most hiccups','GO AWAY',180,(.7,1,.7),W_(6,'GO')-.2))
def hicb2(c,x,y,s): c.save(); c.translate(x,y); c.scale(s,s); disc(c,0,0,130,(1,.80,.84,.8),9); text(c,'hic',0,0,110,WHT,1,.16); c.restore()
@shot(cut(7))
def end(t,i,a,b): k=kick(t,H7); cm=cam(t,a,b,(960,600,1.05),(960,580,1.15)); return scr(fdraw(plate(YEL_,cm,.3),lambda c:(C(c,t,i,780,1130,1.0,[(0,'open'),(H7,'cheer')],(.8,-.3)),P(c,t,i,1120,600-120*k,1.7,(-.2,0),eyes='auto'),hicb(c,1000,330,.85,t,H7)),cm,rim=RS),(t,'all','GONE!',190,(.7,1,.7),W_(7,'GONE')-.2) if t<H7 else (t,'oh','NO!',190,GOLD,H7+.45))
Q=SFXN; SFX=[('boing',H0,.35),('boing',H4,.35),('boing',H7,.38),Q('boing',2,'JUMPED',-.05,.3),Q('pop',1,'WHAT',-.1),Q('pop',2,'DIAPHRAGM',-.2),Q('down',2,'DOWN',-.1,.13),Q('pop',3,'HICK',-.2),Q('click',4,'SNAPS',0,.55),Q('pop',5,'WHY',-.1),Q('pop',6,'NOT',-.2),Q('ding',7,'GONE',-.1,.22)]
if __name__=='__main__': run(SFX,())
