"""Ant-size world: Mrs Ant, crumb, raindrop, grass forest, branch, garden from above."""
from props import *
ALT,ADK=(.86,.42,.24),(.46,.17,.10)
def ant(c,x,y,s,t,d=1,walk=None,feel=0.,look=(0,0),flower=False,carry=None,holes=None,mood='smile',shadow=.3,rot=0.):
    """side view, feet on y. walk = phase, feel 0..1 = antennae stretched forward and tapping, carry = draw fn(c) above the head, holes = list of 0..1 glow"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*d,s)
    if shadow: c.save(); c.scale(1,.12); c.set_source(rad(-20,0,30,-20,0,250,(0,(0,0,0,shadow*1.5)),(1,(0,0,0,0)))); c.arc(-20,0,250,0,7); c.fill(); c.restore()
    bob=4*math.sin(t*3) if walk is None else 5*abs(math.sin(walk)); body=lambda X,Y,R,r2:(c.save(),c.translate(X,Y),c.scale(1,r2),c.new_path(),c.arc(0,0,R,0,7),c.restore())
    def legs(far):
        for q,(hx_,fx) in enumerate(((-52,-120),(-18,-20),(18,82))):
            ph=(walk or 0)+q*math.pi+(math.pi if far else 0); w=(22*math.sin(ph),-20*max(0,math.cos(ph))) if walk is not None else (0,0); o=26 if far else 0
            p=[(hx_+o*.4,-84-bob),(lerp(hx_,fx,.62)+o+w[0]*.4,-122-bob*.5+w[1]*.5),(fx+o+w[0],-4+w[1]),(fx+o+w[0]+15,-3+w[1])]; line(c,p,20,INK); line(c,p,9,mix(ADK,(0,0,0),.25) if far else mix(ALT,ADK,.55))
    legs(True)
    if carry: c.save(); c.translate(70,-228-bob); carry(c); c.restore()
    def feeler(o):
        w=math.sin(t*(9 if feel>.3 else 2.6)+o*1.7); e=(128+o*24+26*feel,-262-bob+10*w-6*o+40*feel); tip=(196+o*22+58*feel,-262-bob+20*w+42*feel-14*o); p=[(104+o*16,-190-bob),e,tip]; line(c,p,17,INK); line(c,p,7,ALT); disc(c,*tip,12,mix(ALT,(1,.8,.5),.4),6)
    feeler(1); feeler(-.3)
    for X,Y,R,r2 in((-152,-98,96,.74),(-76,-86,24,.95),(-18,-92,60,.74)):
        body(X,Y-bob,R,r2); c.set_source(rad(X-R*.3,Y-bob-R*.4,R*.1,X,Y-bob,R,(0,mix(ALT,(1,.85,.7),.45)),(.45,ALT),(1,ADK))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    for z in(-1,0,1): c.new_path(); c.arc(-152+z*36-60,-98-bob,86,-.52,.52); c.set_source_rgba(.25,.07,.03,.45); c.set_line_width(6); c.stroke()
    if holes:
        for (hx_,hy),k in zip(((-214,-88),(-180,-82),(-146,-80),(-112,-84),(-34,-84),(0,-88)),holes):
            if k>0: disc(c,hx_,hy-bob,19*k,(.65,.95,1,.55)); disc(c,hx_,hy-bob,9*k,(.10,.03,.02),4,(.75,.97,1))
    legs(False)
    hx_,hy=96,-140-bob; c.save(); c.translate(hx_,hy); disc(c,0,0,70,ALT,12); c.new_path(); c.arc(0,0,65,0,7); c.set_source(rad(-20,-26,6,0,0,70,(0,mix(ALT,(1,.88,.75),.55)),(.5,mix(ALT,(1,.7,.5),.1)),(1,mix(ALT,ADK,.6)))); c.fill()
    lx,ly=look; bl=(t+x*.01)%3.3<.12
    for e in(-1,1):
        X=16+e*25; 
        if bl: line(c,[(X-12,-12),(X+12,-12)],7,INK)
        else: disc(c,X,-12,20,(1,1,1),6); disc(c,X+7+lx*5,-10+ly*7,9,INK); disc(c,X+10+lx*5,-14+ly*7,3,(1,1,1))
        disc(c,X+e*14,18,9,(1,.45,.45,.6))
    c.new_path(); c.arc(18,14,20,.15*math.pi,.85*math.pi); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if flower: [disc(c,-30+15*math.cos(q*1.257+.3),-60+15*math.sin(q*1.257+.3),12,(1,.55,.75),5) for q in range(5)]; disc(c,-30,-60,10,(1,.85,.2),4)
    c.restore(); c.restore()
def crumb(c,x,y,s,seed=1,rot=0.):
    r=random.Random(seed); n=13; p=[((165+r.uniform(-26,22))*math.cos(q*6.283/n),(118+r.uniform(-20,18))*math.sin(q*6.283/n)) for q in range(n)]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2); c.new_path(); c.move_to(*m(p[-1],p[0]))
    for q in range(n): a=m(p[q],p[(q+1)%n]); c.curve_to(*p[q],*p[q],*a)
    c.close_path(); path=c.copy_path(); c.set_source(rad(-50,-60,10,0,0,190,(0,(1,.86,.55)),(.55,(.92,.66,.32)),(1,(.62,.36,.15)))); c.fill_preserve(); c.save(); c.clip()
    for _ in range(60): X,Y=r.uniform(-170,170),r.uniform(-120,120); disc(c,X,Y,r.uniform(3,8),(.55,.32,.12,.35) if r.random()<.6 else (1,.93,.7,.5))
    for X,Y,R in((-80,-28,27),(46,-52,24),(92,34,28),(-22,44,25))[:4]: disc(c,X+r.uniform(-14,14),Y+r.uniform(-10,10),R,(.30,.15,.09),7,(.16,.07,.04)); disc(c,X-6,Y-8,6,(.6,.38,.28))
    c.restore(); c.new_path(); c.append_path(path); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(12/max(.5,s**.4)); c.stroke(); c.restore()
def drop(c,x,y,R,w=0.,skin=0.,a=1.):
    """ball of water resting around x,y (centre). w = squash, skin 0..1 = the stretchy skin shown"""
    c.save(); c.translate(x,y+R*w*.9); c.scale(1+w,1-w); c.new_path(); c.arc(0,0,R,0,7); c.set_source(rad(-R*.3,-R*.35,R*.05,0,0,R,(0,(.93,.99,1,.62*a)),(.6,(.50,.82,1,.55*a)),(1,(.10,.42,.90,.80*a)))); c.fill_preserve(); c.set_source_rgba(*INK,a); c.set_line_width(11); c.stroke()
    c.new_path(); c.arc(R*.12,R*.2,R*.66,.05*math.pi,.62*math.pi); c.set_line_cap(1); c.set_source_rgba(1,1,1,.55*a); c.set_line_width(R*.07); c.stroke(); c.save(); c.translate(-R*.36,-R*.42); c.rotate(-.7); c.scale(1,.55); disc(c,0,0,R*.24,(1,1,1,.95*a)); c.restore(); disc(c,-R*.62,-R*.08,R*.07,(1,1,1,.8*a))
    if skin>.01: c.new_path(); c.arc(0,0,R*(1+.10*skin),0,7); c.set_source_rgba(1,.95,.35,.95*skin); c.set_line_width(13*skin); c.set_dash([30,16]); c.stroke(); c.set_dash([])
    c.restore()
def feather(c,x,y,s,rot):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.set_line_join(1); c.new_path(); c.move_to(0,-150); c.curve_to(70,-110,72,40,8,110); c.line_to(-8,110); c.curve_to(-72,40,-70,-110,0,-150); c.close_path(); c.set_source(lin(-60,0,60,0,(0,(1,1,1)),(1,(.72,.84,1)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); line(c,[(0,-120),(0,175)],9,INK)
    for q in range(5): [line(c,[(0,-60+q*34),(e*40,-88+q*34)],4,(.45,.6,.85)) for e in(-1,1)]
    c.restore()
def car(c,x,y,s,col='ff6a5a'):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_join(1); P=lambda *a:(c.set_source(lin(0,-260,0,-30,(0,mix(hx(col),(1,1,1),.25)),(1,mix(hx(col),(.2,0,.1),.35)))),c.fill_preserve(),c.set_source_rgb(*INK),c.set_line_width(13),c.stroke())
    c.new_path(); c.move_to(-190,-150); c.curve_to(-150,-270,-110,-285,0,-285); c.curve_to(110,-285,140,-250,190,-150); c.close_path(); P(); c.new_path(); c.move_to(-150,-155); c.curve_to(-125,-240,-100,-255,-14,-255); c.line_to(-14,-155); c.close_path(); c.move_to(14,-155); c.line_to(14,-255); c.curve_to(90,-255,115,-235,148,-155); c.close_path(); c.set_source_rgb(.72,.92,1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    rrect(c,-300,-165,600,125,44); P(); [(disc(c,q,-36,56,(.18,.19,.24),12),disc(c,q,-36,24,(.85,.88,.94),6)) for q in(-170,170)]; disc(c,276,-120,17,(1,.95,.6),7); c.restore()
def blade(c,x,y,h,w,bend,a,b,edge=0):
    """one grass blade from (x,y) up"""
    tx,ty=x+bend,y-h; c.new_path(); c.move_to(x-w/2,y); c.curve_to(x-w*.55,y-h*.45,x+bend*.35-w*.4,y-h*.75,tx,ty); c.curve_to(x+bend*.45+w*.4,y-h*.7,x+w*.55,y-h*.4,x+w/2,y); c.close_path(); c.set_source(lin(x-w*.6,0,x+w*.7,0,(0,mix(a,b,.25)),(.42,b),(.5,mix(b,(1,1,.8),.35)),(.58,b),(1,a))); c.fill_preserve()
    if edge: c.set_source_rgba(*mix(a,(0,.05,.05),.55),.9); c.set_line_width(edge); c.stroke()
    else: c.new_path()
def meadow_plates():
    r=random.Random(21); bg=sky((0,hx('5fb7f2')),(.5,hx('bfeaf6')),(.85,hx('d8f2b0'))); l=L2()
    for _ in range(30): blade(l.c,r.uniform(-260,2180),1000,r.uniform(500,1000),r.uniform(60,130),r.uniform(-190,190),(.42,.72,.42),(.66,.88,.55))
    bg=sets.comp(bg,l,13); m=L2()
    for _ in range(26): blade(m.c,r.uniform(-260,2180),960,r.uniform(620,1080),r.uniform(80,140),r.uniform(-230,230),(.20,.52,.26),(.50,.80,.34))
    m=cv2.GaussianBlur(m.arr(),(0,0),4); n=L2(); c=n.c
    for x,h,w,b in((-150,1150,190,120),(60,960,150,-150),(330,1120,120,190),(1530,1180,150,-190),(1760,1000,200,150),(2050,1140,190,-170),(1290,760,90,120)): blade(c,x,930,h,w,b,(.10,.40,.18),(.40,.76,.26),5)
    f=ridge(c,872,10,.6,hx('a9793f'),hx('5b3a20'))
    for _ in range(900): y=890+(r.random()**.8)*310; k=(y-860)/350; x=r.uniform(-240,2160); R=(4+16*k)*r.uniform(.5,1.3); q=r.random(); col=mix((.80,.62,.40),(.42,.27,.16),q); c.save(); c.translate(x,y); c.scale(1,.62); disc(c,0,0,R,col); disc(c,-R*.25,-R*.3,R*.4,mix(col,(1,1,1),.3)); c.restore()
    for x,y,s in((420,905,.7),(1180,900,.55),(1900,912,.9),(-60,908,.8)):   # clover
        for q in range(3): u=-math.pi/2+(q-1)*1.0; X,Y=x+58*s*math.cos(u),y-120*s+52*s*math.sin(u); disc(c,X,Y,44*s,(.22,.60,.28),5,(.07,.28,.14)); disc(c,X-8*s,Y-8*s,20*s,(.55,.85,.45,.7))
        line(c,[(x,y-110*s),(x,y+8)],11*s,(.16,.46,.22))
    g=L2(); c=g.c
    for x,h,w,b in((-210,1000,230,190),(-60,620,150,-120),(2120,1040,240,-210),(1990,560,140,110)): blade(c,x,1240,h,w,b,(.05,.26,.13),(.18,.52,.22))
    return bg,m,n.arr().copy(),cv2.GaussianBlur(g.arr(),(0,0),7)
MD=meadow_plates()
def meadow(t,cm,fn=None,fg=1,tint=None):
    f=plate(MD[0],cm,.12); f=glow(f,1450,60,1000,(150,235,255),.45); s=lambda a,p:Cam(cm.cx+a*math.sin(t*.8+p),cm.cy,cm.z)
    f=over(f,plate(MD[1],s(14,0),.45,cv2.BORDER_CONSTANT)); f=over(f,plate(MD[2],cm,1.))
    if fn: f=fdraw(f,fn,cm,rim=((.65,1,.95),-5,3))
    if fg: f=over(f,plate(MD[3],s(10,1),1.3,cv2.BORDER_CONSTANT))
    return f
def pebble(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-330,0); c.curve_to(-340,-190,-190,-330,-20,-345); c.curve_to(170,-350,330,-200,340,0); c.close_path(); c.set_source(rad(-120,-260,20,0,-120,420,(0,(.92,.93,.97)),(.5,(.66,.69,.77)),(1,(.36,.39,.50)))); c.fill_preserve(); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); [line(c,p,7,(.36,.39,.50)) for p in([(-150,-210),(-100,-170),(-110,-120)],[(120,-240),(160,-190)],[(40,-90),(100,-110),(150,-80)])]; c.restore()
# ---------- branch high in the tree
def aerial():
    r=random.Random(8); l=L2(); c=l.c; c.set_source(lin(0,-135,0,330,(0,hx('4fa3ee')),(1,hx('dff4ff')))); c.paint(); f=ridge(c,250,20,.7,hx('a5d6a0'),hx('6fb56f')); [sets.tree(c,x,f(x)+6,r.uniform(.6,.9),(.30,.58,.42),(.55,.80,.52),r) for x in range(-220,2160,74)]
    c.new_path(); c.rectangle(-240,320,2400,1000); c.set_source(lin(0,320,0,1215,(0,hx('9fdc78')),(1,hx('57ad4c')))); c.fill()
    for q in range(9): y0=330+q*q*11; c.new_path(); c.rectangle(-240,y0,2400,(q*2+1)*5.5); c.set_source_rgba(1,1,.7,.10); c.fill()
    def E(x,y,rx,ry,col,ed=None): c.save(); c.translate(x,y); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*(ed or mix(col,(0,.1,.1),.45))); c.set_line_width(6); c.stroke()
    c.new_path(); c.move_to(760,330); c.curve_to(900,520,560,640,700,860); c.curve_to(800,1010,1020,1080,980,1230); c.line_to(1260,1230); c.curve_to(1280,1010,960,950,880,800); c.curve_to(800,640,1020,540,810,330); c.close_path(); c.set_source_rgb(.95,.84,.62); c.fill_preserve(); c.set_source_rgb(.75,.60,.38); c.set_line_width(6); c.stroke()
    E(1480,720,330,110,(.40,.76,.98),(.18,.45,.75)); E(1430,700,150,34,(.75,.93,1),(.75,.93,1)); [E(x,y,34,13,(.35,.72,.35)) for x,y in((1610,750),(1680,715),(1560,680))]
    c.set_line_join(1); c.new_path(); c.rectangle(140,430,330,170); c.set_source_rgb(1,.93,.80); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.new_path(); c.move_to(100,440); c.line_to(200,330); c.line_to(420,330); c.line_to(510,440); c.close_path(); c.set_source(lin(0,330,0,440,(0,hx('ff8468')),(1,hx('c9402f')))); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); [(c.new_path(),c.rectangle(x,480,60,56),c.set_source_rgb(.65,.88,1),c.fill_preserve(),c.set_source_rgb(*INK),c.set_line_width(6),c.stroke()) for x in(180,370)]; c.new_path(); c.rectangle(275,500,58,100); c.set_source_rgb(.55,.34,.2); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    for z in range(4): # flower beds
        X,Y=120+z*130,760+z*60; E(X,Y,95,34,(.50,.33,.20)); [disc(c,X+r.uniform(-75,75),Y+r.uniform(-22,14),r.uniform(9,15),hx(r.choice(['ff7ba5','ffe066','ffffff','c58cff']))[:3],4,(.35,.2,.2)) for _ in range(13)]
    for x,y,s in((620,430,.7),(1150,420,.7),(1330,470,.8),(1800,480,.9),(1950,640,1.1),(1180,650,.9),(560,1010,1.4),(1560,1000,1.4),(1920,980,1.6),(-60,650,1.1),(-120,980,1.5),(330,1140,1.5)):
        c.save(); c.translate(x+26*s,y+30*s); c.scale(1,.45); disc(c,0,0,88*s,(.1,.3,.12,.35)); c.restore()
        for _ in range(16): u=r.uniform(0,6.3); q=r.random()**.5; X,Y=x+math.cos(u)*q*56*s,y+math.sin(u)*q*42*s; R=36*s; c.set_source(rad(X+R*.3,Y-R*.4,0,X,Y,R,(0,(.58,.86,.40)),(1,(.13,.45,.22)))); c.new_path(); c.arc(X,Y,R,0,7); c.fill()
    return solid(l)
AER=aerial()
def leaves_layer():
    r=random.Random(31); l=L2(); c=l.c
    for _ in range(70):
        u=r.random(); x,y=r.uniform(-240,2160),(r.uniform(-135,190) if u<.75 else r.uniform(-135,600)); 
        if y>190 and 260<x<1700: continue
        k=r.random(); leafbit(c,x,y,r.uniform(2.6,4.6),r.uniform(1.8,4.4),mix((.18,.52,.24),(.52,.80,.34),k))
    return cv2.GaussianBlur(l.arr(),(0,0),3)
LV=leaves_layer()
def treetop(t,cm,z=1.): f=cv2.GaussianBlur(cv2.resize(plate(AER,Cam(960+(cm.cx-960)*.3,470,z),1.),(960,540)),(0,0),2.2); f=cv2.resize(f,(W,H)); f=glow(f,1500,60,900,(170,235,255),.35); return over(f,plate(LV,Cam(cm.cx+10*math.sin(t),cm.cy,cm.z),.6,cv2.BORDER_CONSTANT))
BR=lambda x:1010-.20*x
def branch(c,off):
    c.new_path(); c.move_to(-400,BR(-400)); [c.line_to(x,BR(x)+7*math.sin((x+off)*.013)) for x in range(-400,2400,20)]; c.line_to(2400,1500); c.line_to(-400,1500); c.close_path(); c.set_source(lin(0,560,110,1200,(0,hx('b98552')),(.45,hx('8a5a34')),(1,hx('4a2c1a')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke()
    for z in range(26):
        x=(z*113-off)%2900-350; q=(z*37)%5; y=BR(x)+50+q*62; l=90+(z*53)%110; line(c,[(x,y),(x+l*.5,y-.1*l+8),(x+l,y-.2*l)],9,(.27,.15,.09,.75)); line(c,[(x+4,y+9),(x+l*.5,y-.1*l+17)],4,(.86,.65,.42,.6))
def bigleaf(c,x,y,s,rot):
    """a leaf to stand on: stalk to the left, tip to the right"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); line(c,[(-760,20),(-420,4)],34,INK); line(c,[(-760,20),(-420,4)],19,(.45,.62,.25)); c.new_path(); c.move_to(-440,0); c.curve_to(-250,-92,220,-84,520,34); c.curve_to(240,120,-240,126,-440,0); c.close_path(); c.set_source(lin(0,-90,0,120,(0,(.66,.90,.42)),(.5,(.36,.72,.28)),(1,(.13,.45,.20)))); c.set_line_join(1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); line(c,[(-430,0),(40,12),(500,34)],8,(.85,1,.65)); [line(c,[(q,6+q*.02),(q+80,-46+abs(q)*.03)],5,(.85,1,.65,.8)) for q in range(-300,330,105)]; [line(c,[(q,8+q*.02),(q+80,62-abs(q)*.03)],5,(.85,1,.65,.6)) for q in range(-300,330,105)]
    [line(c,[(q,-44+abs(q)*.06),(q+46,-42+abs(q)*.06)],8,(1,1,1,.85)) for q in(-210,-60,120)]; c.restore()
def moss(c,x,y,s,sq=0.):
    r=random.Random(5); c.save(); c.translate(x,y); c.scale(s*(1+.25*sq),s*(1-sq)); P=[(r.uniform(-1,1),r.random()) for _ in range(60)]; P=[(X*330,-q*150*(1-X*X)**.5,r.uniform(44,66)) for X,q in P]
    [disc(c,X,Y,R+9,INK) for X,Y,R in P]
    for X,Y,R in sorted(P,key=lambda p:p[1]): c.set_source(rad(X-R*.3,Y-R*.5,2,X,Y,R,(0,(.78,.95,.42)),(1,(.24,.58,.20)))); c.new_path(); c.arc(X,Y,R,0,7); c.fill()
    c.restore()
