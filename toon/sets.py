"""Painted sets, 2400x1350 plates (world -240..2160 x -135..1215)."""
from toon import *
import random
PW,PH=2400,1350
def L2(): l=Layer(PW,PH); l.c.translate(MX,MY); return l
def solid(l): return l.arr()[...,:3].copy()
def comp(b,l,blur=0):
    a=l.arr().copy() if not blur else cv2.GaussianBlur(l.arr(),(0,0),blur); return cv2.add(cv2.multiply(b,cv2.merge([255-a[...,3]]*3),scale=1/255),a[...,:3])
def sky(*st):
    l=L2(); l.c.set_source(lin(0,-135,0,1000,*st)); l.c.paint(); return solid(l)
def cloud_layer(specs,lit,sh,seed=2):
    l=L2(); c=l.c; r=random.Random(seed)
    for x,y,s,a in specs:
        puffs=[(r.uniform(-1,1),r.uniform(.35,1)) for _ in range(26)]
        for dx,q in puffs:
            R=95*s*q*(1-abs(dx)*.62); px,py=x+dx*230*s,y-R*.62
            c.set_source(rad(px+R*.35,py+R*.1,0,px,py,R,(0,lit+(a,)),(.55,lit+(a*.9,)),(1,sh+(0,)))); c.arc(px,py,R,0,7); c.fill()
        c.save(); c.translate(x,y); c.scale(1,.16); c.set_source(rad(0,0,0,0,0,260*s,(0,sh+(a*.8,)),(1,sh+(0,)))); c.arc(0,0,260*s,0,7); c.fill(); c.restore()
    return cv2.GaussianBlur(l.arr(),(0,0),3)
def ridge(c,base,amp,ph,top,bot,rimc=None):
    f=lambda x:base+amp*math.sin(x/310+ph)+amp*.4*math.sin(x/120+ph*2.1); c.new_path(); c.move_to(-240,1215)
    for x in range(-240,2170,8): c.line_to(x,f(x))
    c.line_to(2160,1215); c.close_path(); c.set_source(lin(0,base-amp,0,base+260,(0,top),(1,bot))); c.fill()
    if rimc: c.new_path(); [c.line_to(x,f(x)+1) for x in range(-240,2170,8)]; c.set_source_rgba(*rimc); c.set_line_width(4); c.stroke()
    return f
def tree(c,x,y,s,dark,lit,r):
    c.set_source_rgb(*[k*.6 for k in dark]); c.rectangle(x-5*s,y-40*s,10*s,46*s); c.fill()
    for dx,dy,q in((-26,-52,34),(24,-50,36),(0,-86,40),(-14,-68,34),(16,-74,32)):
        q*=s; X,Y=x+dx*s,y+dy*s; c.set_source(rad(X+q*.4,Y-q*.35,0,X,Y,q*1.05,(0,lit),(1,dark))); c.arc(X,Y,q,0,7); c.fill()
def garden(night=False):
    r=random.Random(7); C=(lambda a,b:b if night else a)
    back=L2(); f=ridge(back.c,720,46,1.0,C(hx('8d5a86'),hx('26346e')),C(hx('6a4a7a'),hx('18235a')),C((1,.75,.5,.5),(.6,.7,1,.3)))
    for _ in range(16): x=r.uniform(-220,2140); tree(back.c,x,f(x)+6,r.uniform(.45,.7),C((.36,.25,.42),(.09,.13,.32)),C((.72,.42,.45),(.17,.23,.48)),r)
    mid=L2(); f=ridge(mid.c,800,34,2.6,C(hx('4f9a55'),hx('1c3a5c')),C(hx('2a6a44'),hx('102546')),C((1,.85,.5,.75),(.6,.75,1,.4)))
    for x,s in((-60,1.5),(110,1.1),(1010,.9),(1720,1.6),(1900,1.9),(2060,1.4)): tree(mid.c,x,f(x)+8,s,C((.13,.33,.24),(.05,.12,.26)),C((.75,.62,.28),(.16,.28,.46)),r)
    # wooden fence
    for x in range(1130,1660,62):
        y=f(x)+16; mid.c.set_source_rgb(*C((.55,.36,.27),(.13,.15,.32))); rrect(mid.c,x,y-62,22,74,6); mid.c.fill(); mid.c.set_source_rgba(*C((1,.8,.5,.55),(.5,.6,1,.3))); mid.c.rectangle(x+17,y-58,4,66); mid.c.fill()
    for dy in(-46,-20): mid.c.new_path(); [mid.c.line_to(x,f(x)+16+dy) for x in range(1115,1665,10)]; mid.c.set_source_rgb(*C((.48,.31,.24),(.11,.13,.29))); mid.c.set_line_width(10); mid.c.stroke()
    fr=L2(); c=fr.c; f=ridge(c,868,10,.4,C(hx('63b04e'),hx('1f4a5a')),C(hx('23693a'),hx('0c2440')))
    for i in range(7000):
        y=868+(r.random()**.8)*350; x=r.uniform(-240,2160); 
        if y<f(x): continue
        k=(y-860)/350; l=(9+44*k)*(.6+.7*r.random()); ln=r.uniform(-.45,.45)*l; col=r.choice(C(['3f8f3c','57a844','78c04c','9ad157','c9d860'],['16405a','1c4d62','24596a','12344e','2c6676'])); c.set_source_rgb(*hx(col)[:3]); w=1.5+3*k
        c.move_to(x-w,y); c.curve_to(x-w*.5,y-l*.5,x+ln*.4,y-l*.85,x+ln,y-l); c.curve_to(x+ln*.6,y-l*.6,x+w,y-l*.4,x+w,y); c.fill()
    for i in range(90):
        x,y=r.uniform(-240,2160),r.uniform(905,1180); k=(y-860)/350; R=3+6*k; col=hx(r.choice(['ff7ba5','ffe066','ffffff','c58cff']))[:3]; col=tuple(q*C(1,.5) for q in col)
        c.set_source_rgb(*C((.2,.45,.2),(.08,.2,.3))); c.set_line_width(2+2*k); c.move_to(x,y+18+16*k); c.line_to(x,y); c.stroke()
        for q in range(5): a=q*1.257; disc(c,x+R*1.1*math.cos(a),y+R*1.1*math.sin(a),R*.85,col)
        disc(c,x,y,R*.7,(1,.8,.2) if not night else (.5,.45,.3))
    return [l.arr().copy() for l in(back,mid,fr)]
def stars(n,seed,ymax=1215):
    l=L2(); r=random.Random(seed)
    for _ in range(n): x,y=r.uniform(-240,2160),r.uniform(-135,ymax); q=r.random(); disc(l.c,x,y,1+2.4*q**3,r.choice([(1,1,1),(.8,.88,1),(1,.93,.8)])+(.35+.65*q,))
    return l.arr()[...,:3].copy()
def nebula(b,specs):
    l=L2()
    for x,y,R,col,a in specs: l.c.set_source(rad(x,y,0,x,y,R,(0,col+(a,)),(1,col+(0,)))); l.c.arc(x,y,R,0,7); l.c.fill()
    return comp(b,l)
def room(kitchen=False):
    l=L2(); c=l.c; w1,w2=(hx('ffe9bd'),hx('f3c98a')) if kitchen else (hx('8fa7d6'),hx('6a7fb8')); c.set_source(lin(0,-135,0,900,(0,w1),(1,w2))); c.paint()
    for x in range(-240,2200,120): c.set_source_rgba(1,1,1,.05 if not kitchen else .13); c.rectangle(x,-135,60,1000); c.fill()
    c.set_source(lin(0,820,0,1215,(0,hx('b9824f')),(1,hx('7d5230')))); c.rectangle(-240,830,2400,400); c.fill(); c.set_source_rgb(*(hx('fff3dc') if kitchen else hx('dfe6fa'))[:3]); c.rectangle(-240,800,2400,32); c.fill()
    b=solid(l); l=L2(); c=l.c
    def win(x,y,w,h,day):
        c.set_source_rgba(0,0,0,.25); rrect(c,x-16,y-8,w+44,h+44,12); c.fill(); c.set_source(lin(0,y,0,y+h,*(((0,hx('7cc4f5')),(1,hx('e8f7ff'))) if day else ((0,hx('141a4a')),(.7,hx('5a4a8a')),(1,hx('e08a6a')))))); c.rectangle(x,y,w,h); c.fill()
        if day: disc(c,x+w*.68,y+h*.3,38,(1,.93,.5)); 
        c.set_source_rgb(*(hx('74b85a') if day else hx('2a2f5a'))[:3]); c.save(); c.rectangle(x,y,w,h); c.clip(); c.arc(x+w*.25,y+h*1.35,w*.55,0,7); c.fill(); c.arc(x+w*.85,y+h*1.45,w*.55,0,7); c.fill(); c.restore()
        c.set_source_rgb(1,.97,.92); c.set_line_width(20); c.rectangle(x,y,w,h); c.stroke(); c.set_line_width(12); c.move_to(x+w/2,y); c.line_to(x+w/2,y+h); c.move_to(x,y+h/2); c.line_to(x+w,y+h/2); c.stroke(); rrect(c,x-28,y+h+6,w+56,24,6); c.fill()
        cc=hx('ff9a6b') if day else hx('e06a7a')
        for s in(-1,1):
            X=x+w/2+s*(w/2+22); c.new_path(); c.move_to(X-s*70,y-30); c.line_to(X+s*52,y-30); c.line_to(X+s*52,y+h+40); c.line_to(X-s*4,y+h+40); c.curve_to(X-s*4,y+h*.6,X-s*20,y+h*.4,X-s*70,y-30); c.set_source(lin(X-60,0,X+60,0,(0,cc),(.35,tuple(q*.82 for q in cc[:3])),(.6,cc),(1,tuple(q*.8 for q in cc[:3])))); c.fill()
        c.set_source_rgb(.45,.3,.22); rrect(c,x-90,y-44,w+180,16,8); c.fill()
    if kitchen: win(330,170,360,330,True)
    else:
        win(-60,60,330,300,False)
        # shelf with books, poster and lamp-free wall
        c.set_source_rgba(0,0,0,.22); c.rectangle(1500,306,420,16); c.fill(); c.set_source_rgb(.62,.42,.27); rrect(c,1490,280,430,24,5); c.fill(); r=random.Random(5); x=1510
        while x<1760: w=r.randint(20,36); h=r.randint(90,138); c.set_source_rgb(*hx(r.choice(['e76f51','2a9d8f','e9c46a','f4a261','6d7fd6','c77dff']))[:3]); rrect(c,x,280-h,w,h,3); c.fill(); c.set_source_rgba(1,1,1,.35); c.rectangle(x+5,280-h+16,w-10,5); c.fill(); x+=w+4
        disc(c,1835,225,46,(1,.75,.3)); c.save(); c.translate(1835,225); c.rotate(-.35); c.scale(1,.28); c.set_source_rgb(.95,.55,.35); c.set_line_width(14); c.arc(0,0,72,0,7); c.stroke(); c.restore(); c.set_source_rgb(.4,.3,.3); c.rectangle(1828,268,14,14); c.fill()
        c.save(); c.translate(640,150); c.rotate(-.04); c.set_source_rgba(0,0,0,.2); c.rectangle(-112,-72,240,190); c.fill(); c.set_source_rgb(.12,.14,.34); c.rectangle(-120,-80,240,190); c.fill(); disc(c,-40,20,34,(.95,.6,.35)); disc(c,55,-20,18,(.6,.85,.95)); disc(c,60,70,11,(.9,.9,.7)); [disc(c,q,p,2.5,(1,1,1)) for q,p in((-90,-50),(-20,-55),(90,40),(10,75),(-85,80),(95,-60))]; c.set_source_rgb(1,1,1); c.set_line_width(8); c.rectangle(-120,-80,240,190); c.stroke(); c.restore()
    return comp(b,l)
def table(y,col=('c98a52','8f5a32')):
    l=L2(); c=l.c; c.set_source_rgba(0,0,0,.25); c.rectangle(-240,y+70,2400,40); c.fill(); c.set_source(lin(0,y,0,1215,(0,hx(col[0])),(1,hx(col[1])))); c.rectangle(-240,y,2400,1300-y); c.fill(); r=random.Random(3)
    for _ in range(60): yy=r.uniform(y+16,1210); x=r.uniform(-240,2000); c.set_source_rgba(.35,.18,.08,.16); c.set_line_width(r.uniform(2,5)); c.move_to(x,yy); c.curve_to(x+140,yy-8,x+280,yy+8,x+r.uniform(300,600),yy); c.stroke()
    c.set_source_rgba(1,.9,.7,.5); c.rectangle(-240,y,2400,7); c.fill(); return l.arr().copy()
