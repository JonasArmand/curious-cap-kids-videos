from props_body import *
L=[('cap',"Why do cats purr? Is there a tiny motor inside?"),('pip',"No motor! Soft folds in the throat flutter when the cat breathes. But how fast?"),('cap',"About twenty five times every second! So, is a purring cat always happy?"),('pip',"Often, yes! But look at this one. It is hurt, and it still purrs. Why?"),('cap',"Purring may help it feel calm. So a purr can say, I feel good, or, please be gentle."),('pip',"Next time a cat purrs, which one do you hear?")]
ep.load('why_do_cats_purr_loops',L,lead=.35,gap=.4,tail=1.6); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
ORC=(1,.66,.28); GRC=(.62,.66,.78); PK=(1,.62,.72)
def bgm(a,b,q,sd): return props.macro([a,b]+q,sd)
IN=bgm((.98,.56,.60),(.52,.14,.26),[(1,.7,.7),(.95,.45,.5),(1,.8,.75),(.8,.3,.4)],4); NV=sets.sky((0,hx('16205c')),(.7,hx('4a4a9c')),(1,hx('7a6ab8')))
RUG=sets.L2(); 
def lounge():
    l=sets.L2(); c=l.c; c.set_source(lin(0,-135,0,900,(0,hx('ffd9a8')),(1,hx('f6a878')))); c.paint(); [ (c.set_source_rgba(1,1,1,.12),c.rectangle(x,-135,60,1000),c.fill()) for x in range(-240,2200,120)]
    c.set_source(lin(0,820,0,1215,(0,hx('c98a5a')),(1,hx('7d4a30')))); c.rectangle(-240,840,2400,400); c.fill(); c.set_source_rgb(*hx('fff3dc')[:3]); c.rectangle(-240,812,2400,30); c.fill()
    c.set_source_rgba(0,0,0,.2); rrect(c,1016,196,300,290,14); c.fill(); c.set_source(lin(0,180,0,470,(0,hx('7cc4f5')),(1,hx('e8f7ff')))); c.rectangle(1000,180,300,290); c.fill(); disc(c,1220,260,38,(1,.93,.5)); c.set_source_rgb(1,.98,.94); c.set_line_width(20); c.rectangle(1000,180,300,290); c.stroke(); c.set_line_width(11); c.move_to(1150,180); c.line_to(1150,470); c.move_to(1000,325); c.line_to(1300,325); c.stroke()
    c.save(); c.translate(960,1010); c.scale(1,.27); [disc(c,0,0,q,hx(k)[:3]) for q,k in((520,'e06a7a'),(440,'ffd98a'),(350,'4fb7b0'),(250,'fff0d0'))]; c.restore(); return sets.solid(l)
LG=lounge()
def hearts(c,t,x,y,n=8):
    for z in range(n):
        p=(t*.45+z/n)%1; X=x+110*math.sin(z*2.4)+30*math.sin(p*7+z); Y=y-420*p; s=(.55+.35*((z*7)%3)/3)*max(.02,math.sin(math.pi*p))**.5; c.save(); c.translate(X,Y); c.scale(s,s); c.new_path(); c.move_to(0,30); c.curve_to(-62,-10,-36,-54,0,-24); c.curve_to(36,-54,62,-10,0,30); c.close_path(); c.set_line_join(1); c.set_source_rgba(1,.36,.48,1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore()
def prr(c,t,x,y,k=1.): [text(c,'prrr',x+d*(70+110*p),y-150*p,(54+26*p),WH,math.sin(math.pi*p)*k,.18) for z in range(4) for p in [((t*.6+z/4)%1)] for d in [(-1,1)[z%2]]]
def motor(c,x,y,s,t,no=0.):
    if s<.02: return
    c.save(); c.translate(x,y); c.scale(s,s); disc(c,0,0,118,(1,1,1,.95),10)
    for X,Y,R,n,d,col in((-26,14,52,8,1,(.60,.66,.80)),(48,-36,32,7,-1.3,(1,.72,.25))):
        c.save(); c.translate(X,Y); c.rotate(t*3*d); c.new_path()
        for q in range(n*4): r=R*(1.24 if q%4 in(1,2) else .96); u=q*math.pi*2/(n*4); c.line_to(r*math.cos(u),r*math.sin(u))
        c.close_path(); c.set_line_join(1); c.set_source_rgb(*col); c.fill_preserve(); st(c,8); disc(c,0,0,R*.34,(1,1,1),7); c.restore()
    if no>.02: line(c,[(-78*no,-78*no),(78*no,78*no)],40,INK); line(c,[(-78*no,78*no),(78*no,-78*no)],40,INK); line(c,[(-78*no,-78*no),(78*no,78*no)],22,(1,.3,.3)); line(c,[(-78*no,78*no),(78*no,-78*no)],22,(1,.3,.3))
    c.restore()
C4=W_(3,'LOOK')-.12
def s0(t,i):
    cm=cam(t,0,cut(1),(960,590,1.16),(960,565,1.0),.10); mo,ta=moth(i,t,'cap'); f=plate(LG,cm,.7); f=fdraw(f,lambda c:(boy(c,770,970,.74,t,poses(t,[(-1,'rest'),(.1,'point')]),mo,(.9,.2),talk=ta*.6),cat(c,1130,1040,.98,t,'shut',1),prr(c,t,1130,560,1-pop(t,W_(0,'TINY')-.1,.2)) if t<W_(0,'TINY')+.2 else None,motor(c,965,505,.72*pop(t,W_(0,'TINY')-.1),t)),cm,rim=((1,.95,.8),-4,3)); return screen(f,lambda c:top(c,'Why do cats','PURR?',240,WH,GOLD,t,0,100,190) if t<W_(0,'TINY')-.1 else top(c,'is it a tiny','MOTOR?',240,WH,GOLD,t,W_(0,'TINY')-.1,100,180))
def folds(c,x,y,s,t,v=1.):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_join(1); g=26*math.sin(t*(26 if v else 3))*(1 if v else .3)
    for p in range(10): u=(t*.9+p/10)%1; X=40*math.sin(p*2.3+u*3)*(1-.6*math.exp(-((u-.5)/.12)**2)); line(c,[(X,430-860*u),(X,390-860*u)],14,(1,1,1,.8*math.sin(math.pi*u)))
    for e in(-1,1):
        c.new_path(); c.move_to(e*600,-1000); c.line_to(e*400,-1000); c.curve_to(e*390,-420,e*190,-170,e*(56+g),-26); c.curve_to(e*(30+g),0,e*(30+g),18,e*(56+g),40); c.curve_to(e*190,170,e*390,420,e*400,1000); c.line_to(e*600,1000); c.close_path(); c.set_source(lin(e*30,0,e*400,0,(0,(1,.80,.80)),(.35,(.97,.52,.58)),(1,(.66,.20,.32)))); c.fill_preserve(); st(c,14); c.new_path(); c.arc(e*(88+g),4,24,0,7); c.set_source_rgba(1,.9,.88,.6); c.fill(); [line(c,[(e*(150+g+q*34),-60),(e*(150+g+q*34),64)],7,(.75,.25,.36,.5)) for q in range(3)]
    c.restore()
def s1(t,i):
    a,b=cut(1),cut(2); z=W_(1,'THROAT')-.2; mo,ta=moth(i,t,'pip')
    if t<z:
        cm=cam(t,a,z,(960,560,1.0),(985,585,1.12)); f=plate(LG,cm,.7); br=sm(a,z,t); return fdraw(f,lambda c:(cat(c,1000,1040,1.2,t,'open',0,look=(0,-.2)),motor(c,800,430,.85,t,back(cl((t-a-.25)/.25))),[line(c,[(1000-260+240*p,650+20*math.sin(p*8+q)),(1000-260+240*p+40,650+20*math.sin(p*8+q+.6))],10,(1,1,1,.8*math.sin(math.pi*p))) for q in range(4) for p in [((t*.9+q/4)%1)]],pip(c,1165,330,.85,t,mo,(-.6,.7),ta)),cm,rim=((1,.95,.8),-4,3))
    f=plate(IN,Cam(960,540,1.05),.3); fl=W_(1,'FLUTTER')-.15; hf=W_(1,'HOW')-.1; f=screen(f,lambda c:(folds(c,540,870,1.15*(1+.04*sm(z,b,t)),t,1 if t>fl else 0),pip(c,850,1260,1.15,t,mo,(-.6,-.8),ta)),rim=((1,.95,.85),-4,3)); return screen(f,lambda c:top(c,'but how','FAST?',200,WH,(.72,.95,1),t,hf,90,190) if t>hf else top(c,'soft folds','FLUTTER!',200,WH,GOLD,t,fl,84,170) if t>fl else text(c,'inside the throat',540,230,96,WH,1,.18,scale=pop(t,z)))
def s2(t,i):
    a,b=cut(2),cut(3); pu=W_(2,'SO')-.2; mo,ta=moth(i,t,'cap')
    if t<pu:
        f=plate(IN,Cam(960,540,1.05),.3); n=int(25*cl((t-a)/(W_(2,'SECOND')-a))); f=screen(f,lambda c:folds(c,540,930,1.15,t,1),rim=((1,.95,.85),-4,3)); return screen(f,lambda c:(text(c,f'{n}',540,290,300,GOLD,1,.14,scale=pop(t,a+.05)),text(c,'times every second!',540,500,86,WH,1,.18,scale=pop(t,W_(2,'TIMES')-.1))))
    cm=cam(t,pu,b,(960,620,1.3),(960,600,1.15)); f=plate(LG,cm,.7); f=fdraw(f,lambda c:(cat(c,960,1040,1.3,t,'shut',1),prr(c,t,960,395)),cm,rim=((1,.95,.8),-4,3)); return screen(f,lambda c:top(c,'is it always','HAPPY?',190,WH,GOLD,t,W_(2,'ALWAYS')-.1,90,170))
def s3(t,i):
    a,b=cut(3),C4; cm=cam(t,a,b,(960,580,1.0),(960,600,1.12)); mo,ta=moth(i,t,'pip'); h=W_(3,'YES')-.12; f=plate(LG,cm,.7); f=fdraw(f,lambda c:(boy(c,760,975,.74,t,[[22,8],[88+6*math.sin(t*5),112+10*math.sin(t*5)]],0,(.9,.2)),cat(c,1085,1040,1.02,t,'shut',1,tilt=-6+3*math.sin(t*5)),hearts(c,t,1060,600),pip(c,1160,400,.85,t,mo,(-.4,.8),ta)),cm,rim=((1,.95,.8),-4,3)); return screen(f,lambda c:top(c,'often,','YES!',190,WH,(1,.62,.72),t,h,90,200))
def s4(t,i):
    a,b=C4,cut(5); ca=W_(4,'HELP')-.2; hu=W_(3,'STILL')-.15; go,ge=W_(4,'GOOD')-.5,W_(4,'GENTLE')-.75; k=sm(ca,ca+.9,t); cm=cam(t,a,b,(960,610,1.18),(960,590,1.0)); f=plate(NV,cm,.1); f=glow(f,540,900,800,(255,190,140),.30+.3*k); sh=(1-k)*5*math.sin(t*40); mo,ta=moth(i,t,'cap')
    def d(c):
        c.save(); c.translate(1000,1050); c.scale(1,.25); disc(c,0,0,400,(.38,.32,.66)); disc(c,0,0,320,(.48,.42,.78)); c.restore(); cat(c,1050+sh,1045,1.0,t,'open' if k<.6 else 'shut',.5+.5*k,look=(.7*math.sin(t*3)*(1-k),0),col=GRC,scared=1-k,tail=1-.5*k)
        c.save(); c.translate(1050+48+sh,1031); c.rotate(-.1); rrect(c,-34,-30,68,30,10); c.set_source_rgb(1,.97,.92); c.fill_preserve(); st(c,6); line(c,[(0,-24),(0,-6)],6,(.95,.35,.4)); line(c,[(-9,-15),(9,-15)],6,(.95,.35,.4)); c.restore()
        boy(c,765,975,.68,t,poses(t,[(0,'rest'),(a+.3,'think'),(ca,'point')]),mo,(.9,.2),talk=ta*.5); m2=moth(i,t,'pip'); pip(c,1150,420,.85,t,m2[0],(-.4,.8),m2[1])
        if k>.3: hearts(c,t,1050,560,5)
    f=fdraw(f,d,cm,rim=((1,.85,.65),-4,3),tint=(1,.92,.92)); return screen(f,lambda c:(top(c,'hurt, but it','STILL PURRS?',190,WH,(.72,.80,1),t,hu,90,140) if t<ca else top(c,'purring may help it','FEEL CALM',190,WH,(.62,1,.80),t,ca,84,160) if t<go else top(c,'a purr can say','I FEEL GOOD',190,WH,(1,.72,.80),t,go,84,140) if t<ge else top(c,'or: please','BE GENTLE',190,WH,(.72,.84,1),t,ge,84,150)))
def s5(t,i):
    a=cut(5); cm=cam(t,a,TOTAL,(960,600,1.2),(960,570,1.0)); mo,ta=moth(i,t,'pip'); f=plate(LG,cm,.7); f=fdraw(f,lambda c:(boy(c,745,975,.72,t,poses(t,[(0,'rest'),(a+.2,'think')]),0,(.9,.3),tilt=9),cat(c,1070,1040,1.02,t,'shut',1),prr(c,t,1070,560),pip(c,1160,400,.9,t,mo,(-.3,.4),ta)),cm,rim=((1,.95,.8),-4,3)); return screen(f,lambda c:top(c,'which one','DO YOU HEAR?',210,WH,GOLD,t,W_(5,'WHICH')-.15,90,140))
P='pop'; SFX=[(P,.05,.3),(P,W_(1,'THROAT')-.2,.28),(P,W_(1,'FLUTTER')-.15,.28),('ding',W_(2,'SECOND'),.22),(P,W_(0,'TINY')-.1,.28),(P,cut(1)+.25,.3),(P,W_(1,'HOW')-.1,.28),(P,W_(2,'ALWAYS')-.1,.28),('shim',W_(3,'YES')-.12,.18),(P,W_(3,'STILL')-.15,.25),(P,W_(4,'GOOD')-.5,.22),(P,W_(4,'GENTLE')-.75,.22),('shim',W_(4,'HELP')-.2,.18),(P,W_(5,'WHICH')-.15,.28)]+[('purr',x,g) for x,g in((.1,.5),(W_(2,'SO')-.2,.6),(C4+.1,.6),(W_(4,'HELP')+.2,.5),(E[5]-.1,.9))]
if __name__=='__main__': ep.main([(0,s0)]+[(C4 if k==4 else cut(k),globals()[f's{k}']) for k in range(1,6)],SFX,bright=(s0,s3,s5))
