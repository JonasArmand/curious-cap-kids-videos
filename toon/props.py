"""Shared props and sets: seasonal forest, macro blur, leaf cells, soil, pines, leaf, helpers, worm."""
import ep; from ep import *; import sets
from sets import L2,solid,sky,cloud_layer,ridge
GRN,YEL,ORG,RED,BRN=(.36,.72,.28),(1,.80,.18),(1,.52,.12),(.90,.20,.16),(.52,.33,.18); mix=lambda a,b,k:tuple(lerp(p,q,cl(k)) for p,q in zip(a,b))
# ---------- sets: the same forest painted in three seasons ----------
AUTP=[((.62,.16,.08),(1,.45,.2)),((.72,.36,.05),(1,.72,.2)),((.70,.48,.05),(1,.88,.35)),((.55,.12,.12),(.95,.32,.25))]; SUMP=[((.10,.36,.20),(.45,.76,.32)),((.13,.42,.20),(.58,.82,.34)),((.08,.33,.22),(.38,.70,.36))]
def bigtree(c,x,y,s,pal,r,bare=0.):
    c.set_line_cap(1); tr=lin(x-30*s,0,x+30*s,0,(0,(.30,.17,.11)),(.55,(.52,.32,.2)),(1,(.72,.47,.28)))
    c.new_path(); c.move_to(x-46*s,y+8); c.curve_to(x-22*s,y-60*s,x-24*s,y-160*s,x-20*s,y-260*s); c.line_to(x+20*s,y-260*s); c.curve_to(x+24*s,y-160*s,x+22*s,y-60*s,x+50*s,y+8); c.close_path(); c.set_source(tr); c.fill()
    for dx,dy,w in((-110,-350,13),(100,-370,13),(-30,-420,15),(45,-430,11)): c.set_source(tr); c.set_line_width(w*s); c.move_to(x,y-225*s); c.curve_to(x+dx*.2*s,y-290*s,x+dx*.7*s,y+(dy+40)*s,x+dx*s,y+dy*s); c.stroke()
    pf=[]
    for _ in range(46): u=r.uniform(0,6.28); q=r.random()**.5; pf.append((x+math.cos(u)*q*178*s,y-(390+math.sin(u)*q*135)*s,r.uniform(44,70)*s))
    pf.sort(key=lambda p:-p[1])
    for X,Y,R in pf: d,l=r.choice(pal); k=cl((Y-(y-520*s))/(280*s)); d2=mix(l,d,.25+.6*k); c.set_source(rad(X+R*.35,Y-R*.4,0,X,Y,R*1.05,(0,mix(l,d,.55*k)),(1,mix(d2,d,.5)))); c.arc(X,Y,R,0,7); c.fill()
    for _ in range(170):
        X,Y,R=r.choice(pf); d,l=r.choice(pal); u=r.uniform(0,6.28); a=r.random(); px,py=X+math.cos(u)*R*a,Y+math.sin(u)*R*a; c.save(); c.translate(px,py); c.rotate(r.uniform(0,3)); c.scale(1,.55); c.set_source_rgba(*mix(l,(1,1,.8),.2),.55); c.arc(0,0,r.uniform(5,11)*s,0,7); c.fill(); c.restore()
def leafbit(c,x,y,s,rot,col,a=1):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.new_path(); c.move_to(0,-26); c.curve_to(20,-12,18,14,0,26); c.curve_to(-18,14,-20,-12,0,-26); c.set_source_rgba(*col,a); c.fill_preserve(); c.set_source_rgba(*mix(col,(.2,.05,.0),.55),a); c.set_line_width(3); c.stroke(); c.move_to(0,-20); c.line_to(0,34); c.stroke(); c.restore()
def forest(season):
    r=random.Random(12); au=season=='autumn'; P=AUTP if au else SUMP; gA,gB=(hx('c9b84e'),hx('6d7d33')) if au else (hx('8fd16a'),hx('2f8a45')); b=L2(); f=ridge(b.c,700,46,1.4,hx('d99a6a') if au else hx('9ccf9a'),hx('a86a55') if au else hx('5ea57c'))
    for _ in range(26): x=r.uniform(-240,2160); d,l=r.choice(P); hz=(.93,.78,.62) if au else (.72,.88,.86); sets.tree(b.c,x,f(x)+8,r.uniform(.8,1.3),mix(d,hz,.45),mix(l,hz,.35),r)
    m=L2(); f=ridge(m.c,790,26,2.2,gA,gB,(1,1,.75,.5))
    for x,s in((-130,1.05),(180,.8),(1240,.72),(1560,1.0),(1990,1.2)): bigtree(m.c,x,f(x)+14,s,[P[r.randrange(len(P))],P[r.randrange(len(P))]],r)
    n=L2(); c=n.c; f=ridge(c,872,12,.4,mix(gA[:3],(1,1,.6),.12),gB)
    for _ in range(4200):
        y=876+(r.random()**.8)*330; x=r.uniform(-240,2160); k=(y-860)/350
        if y<f(x): continue
        l_=(8+34*k)*(.6+.7*r.random()); ln=r.uniform(-.45,.45)*l_; c.set_source_rgb(*mix(gA[:3],gB[:3],r.random())); w=1.4+2.6*k; c.move_to(x-w,y); c.curve_to(x-w*.5,y-l_*.5,x+ln*.4,y-l_*.85,x+ln,y-l_); c.curve_to(x+ln*.6,y-l_*.6,x+w,y-l_*.4,x+w,y); c.fill()
    if au:
        for _ in range(520): y=890+(r.random()**.9)*310; k=(y-860)/350; leafbit(c,r.uniform(-240,2160),y,.35+.75*k,r.uniform(0,6),r.choice([YEL,ORG,RED,(.85,.6,.2),(.8,.36,.12)]))
    else:
        for _ in range(110): x,y=r.uniform(-240,2160),r.uniform(905,1190); R=3+6*(y-860)/350; col=hx(r.choice(['ff7ba5','ffe066','ffffff','c58cff']))[:3]; [disc(c,x+R*1.1*math.cos(q*1.257),y+R*1.1*math.sin(q*1.257),R*.85,col) for q in range(5)]; disc(c,x,y,R*.7,(1,.8,.2))
    return [q.arr().copy() for q in(b,m,n)]
FA,FS=forest('autumn'),forest('summer')
SKA=sky((0,hx('4f8fd8')),(.55,hx('a9d3ee')),(.8,hx('ffe9c0'))); SKS=sky((0,hx('2f7fe0')),(.6,hx('8accf8')),(1,hx('dff5ff'))); SKD=sky((0,hx('1d1f5c')),(.45,hx('6a4390')),(.7,hx('e0706a')),(.85,hx('ffb874'))); CL=cloud_layer(((180,200,1.1,.9),(880,130,.85,.85),(1640,230,1.2,.9)),(1,1,1),(.78,.84,.94))
def macro(cols,seed):   # soft out-of-focus foliage
    r=random.Random(seed); l=L2(); c=l.c; c.set_source(lin(0,-135,0,1215,(0,cols[0]),(1,cols[1]))); c.paint()
    for _ in range(70): R=r.uniform(50,190); x,y=r.uniform(-240,2160),r.uniform(-135,1215); q=r.choice(cols[2:]); c.set_source(rad(x,y,0,x,y,R,(0,q+(.55,)),(.85,q+(.38,)),(1,q+(0,)))); c.arc(x,y,R,0,7); c.fill()
    return cv2.GaussianBlur(solid(l),(0,0),14)
MA=macro([(.80,.42,.16),(.42,.20,.12),(1,.75,.25),(.95,.45,.15),(.85,.25,.15),(1,.9,.5)],1); MG=macro([(.38,.66,.25),(.10,.34,.20),(.75,.92,.4),(.3,.65,.25),(.95,1,.65),(.2,.55,.3)],2)
def cells(a,b,edge):     # inside the leaf: rounded translucent cells
    l=L2(); c=l.c; c.set_source(lin(0,-135,0,1215,(0,a),(1,b))); c.paint(); r=random.Random(4); s=250
    for j in range(-1,7):
        for i in range(-2,11):
            x=i*s+(j%2)*s/2-60+r.uniform(-14,14); y=j*s*.80-20+r.uniform(-12,12); pts=[(x+s*.50*math.cos(q*math.pi/3+.52)*r.uniform(.93,1.02),y+s*.50*math.sin(q*math.pi/3+.52)*r.uniform(.93,1.02)) for q in range(6)]
            c.new_path(); mid=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2); c.move_to(*mid(pts[-1],pts[0]))
            for q in range(6): p=pts[q]; m=mid(p,pts[(q+1)%6]); c.curve_to(p[0],p[1],p[0],p[1],*m)
            c.close_path(); c.set_source(rad(x-50,y-60,10,x,y,s*.62,(0,mix(a[:3],(1,1,.85),.55)),(.7,mix(a[:3],b[:3],.35)),(1,b))); c.fill_preserve(); c.set_source_rgba(*edge,.85); c.set_line_width(13); c.stroke()
    return solid(l)
CG=cells(hx('a8dc62'),hx('4fa03f'),(.86,.98,.62)); CA=cells(hx('ffd77a'),hx('e08a2e'),(1,.95,.72))
def soil():
    l=L2(); c=l.c; f=lambda x:560+10*math.sin(x/260); c.new_path(); c.move_to(-240,1215); [c.line_to(x,f(x)) for x in range(-240,2170,10)]; c.line_to(2160,1215); c.close_path(); c.set_source(lin(0,560,0,1215,(0,hx('7b4a2c')),(.35,hx('5c3522')),(1,hx('38201a')))); c.fill(); r=random.Random(8)
    for _ in range(260): x,y=r.uniform(-240,2160),r.uniform(620,1200); q=r.uniform(4,20); d=r.uniform(-.05,.09); c.save(); c.translate(x,y); c.rotate(r.uniform(0,3)); c.scale(1,.7); disc(c,0,0,q,(.42+d,.27+d,.19+d)); disc(c,q*.25,-q*.3,q*.5,(.5+d,.34+d,.24+d)); c.restore()
    def root(x,y,a,w,n):
        if n==0 or w<2: return
        L_=r.uniform(60,120); X,Y=x+math.cos(a)*L_,max(600,y+math.sin(a)*L_); c.set_line_cap(1); c.set_source_rgb(.80,.62,.42); c.set_line_width(w); c.move_to(x,y); c.curve_to(x+math.cos(a+.4)*L_*.5,y+math.sin(a+.4)*L_*.5,X-math.cos(a)*20,Y-math.sin(a)*20,X,Y); c.stroke(); root(X,Y,a+r.uniform(-.35,.35),w*.76,n-1)
        if r.random()<.75: root(X,Y,a+r.choice((-1,1))*r.uniform(.5,.9),w*.55,n-1)
    for a,w in((.35,26),(.9,30),(1.55,32),(2.2,30),(2.8,26)): root(1660,585,a,w,6)
    bigtree(c,1660,585,1.25,AUTP,random.Random(3))
    for _ in range(1500): x=r.uniform(-240,2160); y=f(x)+r.uniform(-4,26); q=r.uniform(14,34); c.set_source_rgb(*mix((.70,.66,.28),(.38,.48,.2),r.random())); c.move_to(x-3,y); c.line_to(x+r.uniform(-9,9),y-q); c.line_to(x+3,y); c.fill()
    return l.arr().copy()
SOIL=soil()
def pines():
    r=random.Random(6); out=[]
    for base,n,s0,s1,hz in((720,26,.55,.8,.55),(800,11,1.0,1.4,.12)):
        l=L2(); c=l.c; f=ridge(c,base,24,base,mix((.93,.97,1),(.75,.85,.95),hz),(.72,.82,.93),(1,1,1,.8)); xs=[-240+2400*(q+r.random()*.6)/n for q in range(n)]
        for x in xs:
            if hz<.2 and 640<x<1260: continue
            s=r.uniform(s0,s1); y=f(x)+10; c.set_source_rgb(.35,.22,.16); c.rectangle(x-12*s,y-50*s,24*s,54*s); c.fill()
            for j in range(5):
                w=(150-24*j)*s; Y=y-(40+62*j)*s; h=112*s; d=mix((.08,.30,.24),(.7,.82,.9),hz); li=mix((.20,.52,.36),(.78,.88,.94),hz); c.new_path(); c.move_to(x,Y-h); c.curve_to(x+w*.3,Y-h*.4,x+w*.6,Y-h*.1,x+w,Y); c.curve_to(x+w*.4,Y+16*s,x-w*.4,Y+16*s,x-w,Y); c.curve_to(x-w*.6,Y-h*.1,x-w*.3,Y-h*.4,x,Y-h); c.set_source(lin(x-w,0,x+w,0,(0,d),(1,li))); c.fill()
                c.new_path(); c.move_to(x,Y-h); c.curve_to(x+w*.22,Y-h*.55,x+w*.3,Y-h*.45,x+w*.42,Y-h*.32); c.curve_to(x+w*.1,Y-h*.5,x-w*.05,Y-h*.4,x-w*.25,Y-h*.42); c.close_path(); c.set_source_rgba(1,1,1,.92); c.fill()
        out.append(l.arr().copy())
    l=L2(); ridge(l.c,880,12,.2,(.97,.99,1),(.70,.80,.93),(1,1,1,.9)); [disc(l.c,r.uniform(-240,2160),r.uniform(900,1210),r.uniform(1.5,3),(1,1,1,.9)) for _ in range(300)]; out.append(l.arr().copy()); return out
PN=pines(); SKW=sky((0,hx('5d97d6')),(.6,hx('bcdcf4')),(1,hx('f3f8ff')))
# ---------- actors ----------
def leaf(c,x,y,s,rot,col,a=1.,out=True):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.set_line_join(1); c.set_line_cap(1)
    line(c,[(0,150),(6,190),(18,222)],20,INK+(a,)); line(c,[(0,150),(6,190),(18,222)],9,mix(col,(.45,.25,.1),.6)+(a,))
    c.new_path(); c.move_to(0,-190); c.curve_to(46,-140,132,-100,128,10); c.curve_to(124,96,60,142,0,158); c.curve_to(-60,142,-124,96,-128,10); c.curve_to(-132,-100,-46,-140,0,-190); c.close_path()
    c.set_source(lin(-120,-150,120,150,(0,mix(col,(1,1,.75),.38)+(a,)),(.5,col+(a,)),(1,mix(col,(.35,.05,.05),.32)+(a,)))); c.fill_preserve(); p=c.copy_path(); c.save(); c.clip()
    c.new_path(); c.move_to(0,-190); c.curve_to(30,-60,30,60,0,158); c.line_to(140,158); c.line_to(140,-190); c.close_path(); c.set_source_rgba(0,0,0,.09*a); c.fill()
    v=mix(col,(1,1,.8),.55)
    for q in range(5):
        Y=-120+q*54; w=(70,104,116,104,72)[q]
        for d in(-1,1): c.move_to(0,Y+40); c.curve_to(d*w*.4,Y+22,d*w*.8,Y+2,d*w*1.08,Y-26); c.set_source_rgba(*v,.8*a); c.set_line_width(5.5); c.stroke()
    line(c,[(0,-176),(0,158)],8,v+(a,)); c.set_source(rad(-52,-70,4,-52,-70,80,(0,(1,1,1,.38*a)),(1,(1,1,1,0)))); c.paint(); c.restore()
    c.new_path(); c.append_path(p); c.set_source_rgba(*INK,a); c.set_line_width(10); c.stroke(); c.restore()
def falling(c,t,n,seed=3,sc=(.12,.3),cols=(YEL,ORG,RED),vx=60):
    r=random.Random(seed)
    for _ in range(n): sp=r.uniform(90,190); x0=r.uniform(-300,2200); ph=r.random()*1300; y=(ph+t*sp)%1300-120; x=(x0+vx*t+70*math.sin(t*r.uniform(1,2)+ph))%2300-190; leaf(c,x,y,r.uniform(*sc),t*r.uniform(-1.6,1.6)+ph,r.choice(cols))
def helper(c,x,y,s,t,col,seed=0,sleep=0.,a=1.,smile=1.,lx=0,ly=0,hop=0.,happy=0.):
    """little pigment characters"""
    if a<=.01: return
    q=1+.05*math.sin(t*3+seed); c.save(); c.translate(x,y+6*math.sin(t*2.2+seed*1.7)-hop); c.rotate(.07*math.sin(t*1.6+seed)+(.22 if sleep>.5 else 0)); c.scale(s*q,s/q); d=mix(col,(.05,.12,.1),.42)
    for e in(-1,1):
        u=lerp(.5,-1.0,happy)+.35*math.sin(t*(5 if happy else 2)+seed+e); line(c,[(e*50,8),(e*(50+34*math.cos(u)),8+34*math.sin(u))],14,INK+(a,)); 
    c.new_path(); c.save(); c.scale(1,.9); c.arc(0,0,60,0,7); c.restore(); c.set_source(rad(-20,-24,5,0,0,68,(0,mix(col,(1,1,1),.6)+(a,)),(.45,col+(a,)),(1,d+(a,)))); c.fill_preserve(); c.set_source_rgba(*INK,a); c.set_line_width(8); c.stroke()
    for e in(-1,1):
        X=e*20+lx*6
        if sleep>.5: c.new_path(); c.arc(X,-8,9,.15*math.pi,.85*math.pi); c.set_source_rgba(*INK,a); c.set_line_width(5); c.stroke()
        else: disc(c,X,-9+ly*5,8.5,INK+(a,)); disc(c,X+2.5,-12+ly*5,3,(1,1,1,a))
        disc(c,e*36,8,8,(1,.5,.5,.5*a))
    if sleep<=.5:
        if happy>.5: c.new_path(); c.arc(lx*6,6,13,0,math.pi); c.close_path(); c.set_source_rgba(.4,.06,.08,a); c.fill_preserve(); c.set_source_rgba(*INK,a); c.set_line_width(4); c.stroke()
        else: c.new_path(); (c.arc if smile>0 else c.arc_negative)(lx*6,2 if smile>0 else 20,13,(.15 if smile>0 else -.15)*math.pi,(.85 if smile>0 else -.85)*math.pi); c.set_source_rgba(*INK,a); c.set_line_width(5); c.stroke()
    c.restore()
def zzz(c,x,y,t,s=1):
    for q in range(3): p=(t*.45+q/3)%1; text(c,'z',x+30*p*s+8*math.sin(p*7),y-90*p*s,(26+26*p)*s,(1,1,1),math.sin(math.pi*p),.16)
def worm(c,x,y,s,t,ph=0,d=1):
    pts=[(x+d*(q*13-90)*s,y+13*s*math.sin(q*.75+t*4+ph)) for q in range(15)]; line(c,pts,44*s,INK); line(c,pts,29*s,(1,.62,.58)); [line(c,[(px-2,py-11*s),(px+2,py+11*s)],3*s,(.88,.42,.42)) for px,py in pts[2:-3:2]]; X,Y=pts[-1]; disc(c,X+4*d*s,Y,24*s,(1,.68,.63),7*s); [disc(c,X+(4+e*8)*d*s,Y-6*s,4.6*s,INK) for e in(-.6,1.1)]; c.new_path(); c.arc(X+7*d*s,Y+2*s,8*s,.1*math.pi,.9*math.pi); c.set_source_rgb(*INK); c.set_line_width(3.5*s); c.stroke()
def fdraw(f,fn,cm=None,**k):
    c=LA.clear(); 
    if cm: cm.ctx(c,k.pop('d',1.))
    fn(c); return over(f,LA.arr(),**k)
def wood(t,cm,au=1.,dusk=0.,sun=None):
    f=cv2.addWeighted(plate(SKA,cm,.1),au,plate(SKS,cm,.1),1-au,0) if 0<au<1 else plate(SKA if au>=1 else SKS,cm,.1)
    if dusk>0: f=cv2.addWeighted(f,1-dusk,plate(SKD,cm,.1),dusk,0)
    if sun: x,y=cm.pt(*sun,.15); f=glow(f,x,y,560,(150,225,255) if dusk<.5 else (90,160,255),.55); cv2.circle(f,(int(x),int(y)),int(74*cm.z),(200,250,255) if dusk<.5 else (150,215,255),-1,cv2.LINE_AA)
    f=over(f,plate(CL,Cam(cm.cx-t*8,cm.cy,cm.z),.25,cv2.BORDER_CONSTANT),tint=(1-.2*dusk,1-.35*dusk,1-.1*dusk)); T=(1-.35*dusk,1-.48*dusk,1-.38*dusk)
    for q,d in((0,.45),(1,.72),(2,1.)):
        A=plate(FA[q],cm,d) if au>=1 else plate(FS[q],cm,d) if au<=0 else cv2.addWeighted(plate(FA[q],cm,d),au,plate(FS[q],cm,d),1-au,0); f=over(f,A,tint=T)
        if q==1: f=glow(f,1500,120,1100,(150,215,255),.16*(1-dusk))
    return f
RM=((.55,.85,1.),-5,3)
def bug(f,mc,cm=None): return f
