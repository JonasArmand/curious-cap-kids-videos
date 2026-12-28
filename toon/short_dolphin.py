"""LOOPS: 0 MAIN sleep with one eye open? | 1 why not both? | 2 half a brain sleeps; what does the other half do? | 3 watches, says breathe | 4 why breathe? comes up for air; then they swap | 5 is Cap asleep? | 6 only half (back to line 0).
Facts: University of Texas Marine Science Institute (one half of the brain sleeps, the opposite eye is closed, the awake half watches and signals when to surface), Scientific American."""
import os; os.environ['CCK_V']='1'
from props_night import *; from short_common import top,WH
L=[('cap',"What if you slept like a dolphin? You would sleep with one eye open!"),('pip',"One eye? But why not close both?"),('cap',"Because only half of a dolphin's brain goes to sleep. So what does the other half do?"),('pip',"It stays awake, and watches the sea! And it says, time to go up and breathe!"),('cap',"Yes! Dolphins need air, just like you. Then the two halves swap, so both get some sleep."),('pip',"Cap? Are you asleep?"),('cap',"Only half!")]
S,E,TOTAL=load('what_if_you_slept_like_a_dolphin_v7',L,lead=.35,gap=.4,tail=1.5)
SEA=props.macro([(.20,.55,.85),(.04,.14,.42),(.35,.75,.95),(.2,.45,.8),(.5,.85,1)],71); SK=sets.sky((0,hx('0e1548')),(.45,hx('3a4a9c')),(1,hx('8a78c8'))); SK=cv2.add(SK,sets.stars(200,9,500)); RS=((1,.92,.75),-4,3)
def bg(t,cm,k=1.): return plate(SEA,cm,.3)
def dolphin(c,x,y,s,t,eye='one',rot=0.,smile=1,mouth=0.):
    """faces right"""
    c.save(); c.translate(x,y+8*math.sin(t*1.7)); c.rotate(rot+.03*math.sin(t*1.7)); c.scale(s,s); w=.22*math.sin(t*2.6); A,B=hx('8fb8e6')[:3],hx('3f6bb0')[:3]
    c.save(); c.translate(-215,20); c.rotate(w); poly(c,[(20,-26),(-60,-20),(-150,-90),(-128,0),(-155,80),(-60,30),(20,30)],lin(0,-90,0,80,(0,A),(1,B)),11); c.restore()
    c.new_path(); c.move_to(-30,-118); c.curve_to(-60,-160,-90,-190,-128,-196); c.curve_to(-120,-160,-124,-130,-112,-88); c.close_path(); c.set_source_rgb(*B); c.fill_preserve(); st(c,11)
    bd=lambda:(c.new_path(),c.move_to(-240,18),c.curve_to(-160,-90,-40,-140,70,-128),c.curve_to(140,-120,180,-84,196,-40),c.curve_to(240,-36,290,-26,296,-4),c.curve_to(298,14,250,22,206,24),c.curve_to(160,90,20,128,-90,84),c.curve_to(-150,64,-200,48,-240,18),c.close_path())
    bd(); c.set_source(lin(0,-130,0,110,(0,mix3(A,WHT,.25)),(.5,mix3(A,B,.4)),(1,B))); c.fill(); c.save(); bd(); c.clip(); oval(c,20,96,240,72,(.93,.97,1)); c.restore(); bd(); st(c,13)
    c.new_path(); c.move_to(288,2); c.curve_to(240,16,200,14,168,-2); st(c,8)
    for ex,ey,sh in((108,-46,eye=='shut' or eye=='one'),(170,-58,eye=='shut' or eye=='other')):
        if ex==170 and 0: continue
        if sh: c.new_path(); c.arc(ex,ey-6,17,.1*math.pi,.9*math.pi); st(c,9)
        else: disc(c,ex,ey,22,WHT,7); disc(c,ex+6,ey+1,12,INK); disc(c,ex+10,ey-4,4,WHT)
    disc(c,96,-4,16,(1,.55,.62,.5)); c.save(); c.translate(20,60); c.rotate(.5+.2*math.sin(t*2.2)); poly(c,[(-26,0),(30,0),(-10,100),(-44,92)],lin(0,0,0,100,(0,A),(1,B)),10); c.restore(); c.restore()
def half(c,x,y,s,t,awake='right'):
    """front view of a brain: one half sleeps (dark), the other is awake"""
    brain(c,x,y,s,3.25+math.sin(t)*.2,'happy',0,.0); 
    for e,side in((-1,'left'),(1,'right')):
        on=side==awake; X=x+e*40*s
        if not on: disc(c,X,y+4*s,33*s,(1,.72,.80)); line(c,[(X-17*s,y+4*s),(X+17*s,y+4*s)],10*s,INK)
        if on: disc(c,X,y+4*s+5*math.sin((3.25+math.sin(t)*.2)*2),27*s,WHT,8*s); disc(c,X+3*s,y+5*s+5*math.sin((3.25+math.sin(t)*.2)*2),13*s,INK); disc(c,X+7*s,y+5*math.sin((3.25+math.sin(t)*.2)*2),5*s,WHT)
def scr(f,*q): c=LA.clear(); [top(c,a,b,y,WH,col,t,t0) for t,a,b,y,col,t0 in q]; return over(f,LA.arr())
@shot(0)
def ask(t,i,a,b):
    e=W_(0,'EYE')-.25; cm=cam(t,a,b,(960,590,1.0),(975,570,1.12)); f=bg(t,cm); f=fdraw(f,lambda c:(bubbles(c,t,600,1330,1250,-100,12,3),dolphin(c,985,540,1.0,t,'one'),C(c,t,i,850,1205,.52,[(0,'open'),(e,'pointup')],(.5,-.8),helmet=True),P(c,t,i,1150,1030,.85,(-.5,-.7),helmet=True)),cm,rim=RS); return scr(f,(t,'sleep like','A DOLPHIN?',230,GOLD,a) if t<e else (t,'with one eye','OPEN!',230,(.65,.95,1),e))
@shot(cut(1))
def why(t,i,a,b):
    bo=W_(1,'BOTH')-.4; cm=cam(t,a,b,(960,590,1.0),(960,580,1.12)); return scr(fdraw(bg(t,cm),lambda c:(bubbles(c,t,600,1330,1250,-100,14,4),P(c,t,i,960,640,2.6,(0,-.1),eyes='one' if t<bo else 'shut' if (t-bo)%1.0<.55 else 'auto')),cm,rim=RS),(t,'why not close','BOTH?',250,GOLD,bo))
@shot(cut(2))
def halfs(t,i,a,b):
    h=W_(2,'HALF')-.2; o=W_(2,'SO')-.15; cm=cam(t,a,b,(960,600,1.02),(960,590,1.12)); f=plate(INP,cm,.3); c=LA.clear(); cm.ctx(c); c.set_source_rgba(.05,.05,.25,.55*sm(h-.1,h+.3,t)); c.rectangle(300,-400,660,2200); c.fill(); f=over(f,LA.arr())
    f=fdraw(f,lambda c:(half(c,960,590,1.45,t),zzz(c,770,420,t,2.0),[line(c,[(1175+z*34,470-z*46),(1205+z*40,440-z*52)],13,GOLD) for z in range(3)] if t>h else None,C(c,t,i,1190,1205,.50,[(0,'open'),(h,'pointup')],(-.5,-.8),d=-1)),cm,rim=RS); return scr(f,(t,'half is','ASLEEP',210,(.75,.8,1),h) if t<o else (t,'and the other','HALF?',210,GOLD,o))
@shot(cut(3))
def watch(t,i,a,b):
    u=W_(3,'TIME')-.15; 
    if t<u: cm=cam(t,a,u,(960,600,1.0),(985,590,1.12)); return scr(fdraw(bg(t,cm),lambda c:(bubbles(c,t,600,1330,1250,-100,10,6),dolphin(c,985,620,1.0,t,'one'),[oval(c,(700+q*170+t*60)%900+520,960+40*math.sin(t+q*2),34,17,((1,.7,.3),(1,.5,.6),(.6,.95,.7))[q%3],6) for q in range(5)],P(c,t,i,1180,330,.95,(-.6,.5),helmet=True)),cm,rim=RS),(t,'one half','WATCHES',200,GOLD,W_(3,'WATCHES')-.2))
    k=sm(u,b-.2,t); y=lerp(1050,300,k); cm=cam(t,u,b,(960,560,1.0),(960,540,1.05)); f=plate(SK,cm,.2)
    def d(c):
        disc(c,1200,40,70,(1,.95,.75)); c.set_source(lin(0,330,0,1300,(0,(.25,.62,.90)),(1,(.04,.14,.42)))); c.rectangle(300,330,1400,1400); c.fill(); pts=[(x,330+12*math.sin(x*.02+t*3)) for x in range(400,1560,15)]; line(c,pts,20,INK); line(c,pts,10,WHT); bubbles(c,t,600,1330,1250,380,12,3); dolphin(c,970,y,1.0,t,'one',rot=-.62*(1-k*.6)); P(c,t,i,1170,1010,.9,(-.6,-.7),helmet=True)
        if k>.93: [disc(c,960+(q-3)*20+10*math.sin(t*4+q),150-150*((t*1.3+q*.14)%1),16*(1-((t*1.3+q*.14)%1))+4,(.85,.97,1),4) for q in range(7)]
    return scr(fdraw(f,d,cm,rim=RS),(t,'time to','BREATHE!',190,(.65,.95,1),W_(3,'BREATHE')-.4))
@shot(cut(4))
def swap(t,i,a,b):
    sw=W_(4,'SWAP')-.1; cm=cam(t,a,b,(960,590,1.0),(960,590,1.08)); th=W_(4,'THEN')-.15
    if t<th: return scr(fdraw(plate(SK,cm,.2),lambda c:(c.set_source(lin(0,600,0,1300,(0,(.25,.62,.90)),(1,(.04,.14,.42)))),c.rectangle(300,620,1400,1400),c.fill(),dolphin(c,975,560,1.0,t,'one',rot=-.12),line(c,[(x,700+12*math.sin(x*.02+t*3)) for x in range(400,1560,15)],18,WHT),C(c,t,i,1150,1205,.52,[(0,'cheer')],(-.6,-.8),d=-1,helmet=True)),cm,rim=RS),(t,'dolphins need','AIR!',200,GOLD,W_(4,'AIR')-.2))
    lf=t<sw; f=plate(INP,cm,.3); c=LA.clear(); cm.ctx(c); c.set_source_rgba(.05,.05,.25,.5); c.rectangle(300 if lf else 960,-400,660,2200); c.fill(); f=over(f,LA.arr()); return scr(fdraw(f,lambda c:(half(c,960,600,1.5*(1+.12*math.exp(-5*max(0,t-sw))*(t>sw)),t,'right' if lf else 'left'),zzz(c,770 if lf else 1130,420,t,2.0)),cm,rim=RS),(t,'then they','SWAP!',200,GOLD,sw))
@shot(cut(5))
def asleep(t,i,a,b):
    o=cut(6)+.2; cm=cam(t,a,TOTAL,(960,600,1.0),(960,560,1.22)); return scr(fdraw(plate(BEDR,Cam(1100,540,1.1),.6),lambda c:(bedfront(c,t,960,1190,1.25,lambda c:C(c,t,i,960,1190,1.25,R0,(0,0),eyes='shut' if t<o else 'one',shadow=0)),P(c,t,i,1130,300,1.15,(-.6,.6)),zzz(c,760,420,t,1.8) if t<o else None),cm,rim=RN_,tint=(1,.9,.9)),(t,'are you','ASLEEP?',170,WH,W_(5,'ASLEEP')-.3) if t<o else (t,'only','HALF!',170,GOLD,W_(6,'HALF')-.2))
RN_=((1,.80,.62),-4,3)
Q=SFXN; SFX=[Q('pop',0,'EYE',-.2),Q('pop',1,'BOTH',-.3),Q('pop',2,'HALF',-.1),Q('pop',2,'SO',-.1),Q('splash',3,'BREATHE',-.2,.35),Q('pop',4,'AIR',-.1),Q('ding',4,'SWAP',-.1,.25),Q('pop',5,'ASLEEP',-.2),Q('boing',6,'HALF',-.15,.2)]
if __name__=='__main__': run(SFX,())
