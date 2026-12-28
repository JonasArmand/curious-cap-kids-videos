"""Night props: bedroom, bed, clock, blocks, sock, night crew (beans with lamp hats), memory shelves, shower for the brain, koala, penguin, snail."""
from shots import *; from props_body import brain
def bedroom():
    l=L2(); c=l.c; c.set_source(lin(0,-135,0,880,(0,hx('2c2f73')),(1,hx('6a58a8')))); c.paint(); r=random.Random(3)
    for q in range(70): x,y=r.uniform(-230,2150),r.uniform(-120,800); star5(c,x,y,r.uniform(8,17),(1,.92,.6,.20),r.random())
    c.set_source(lin(0,860,0,1215,(0,hx('8d5f55')),(1,hx('55354a')))); c.rectangle(-240,860,2400,400); c.fill(); [line(c,[(x-(960-x)*.0,866),(960+(x-960)*1.35,1215)],4,(.2,.1,.2,.30)) for x in range(-600,2600,170)]
    c.set_source_rgb(*hx('d9cdf5')[:3]); c.rectangle(-240,834,2400,30); c.fill(); line(c,[(-240,864),(2160,864)],6,(.12,.1,.25))
    disc(c,330,330,196,hx('f2e6ff')[:3],12); c.save(); c.arc(330,330,166,0,7); c.clip(); c.set_source(lin(0,160,0,500,(0,hx('0b1240')),(1,hx('33479a')))); c.paint(); [disc(c,r.uniform(170,490),r.uniform(170,470),r.uniform(1.5,4),(1,1,.9)) for _ in range(26)]; disc(c,380,290,62,(1,.95,.72)); disc(c,352,276,56,hx('16205a')[:3]); oval(c,240,520,170,80,(.10,.20,.36)); oval(c,430,530,150,80,(.08,.16,.32)); c.restore(); line(c,[(330,164),(330,496)],12,hx('f2e6ff')[:3]); line(c,[(164,330),(496,330)],12,hx('f2e6ff')[:3]); c.new_path(); c.arc(330,330,166,0,7); st(c,8)
    c.save(); c.translate(930,985); c.scale(1,.2); disc(c,0,0,640,hx('4c79c9')[:3],10); disc(c,0,0,520,hx('78a8ea')[:3]); disc(c,0,0,330,hx('4c79c9')[:3]); c.restore()
    line(c,[(1500,330),(1950,330)],34,INK); line(c,[(1500,330),(1950,330)],18,hx('c98a5a')[:3]); x=1520
    for w,h,q in((40,120,'ff7a6b'),(34,140,'ffd35a'),(46,110,'5ec9b0'),(32,132,'8fa2ff')): rrect(c,x,312-h,w,h,6); c.set_source_rgb(*hx(q)[:3]); c.fill_preserve(); st(c,7); x+=w+6
    disc(c,1840,258,52,(1,.62,.45),8); line(c,[(1770,285),(1910,232)],12,(1,.88,.4)); return solid(l)
def star5(c,x,y,r,col,rot=0.,out=0): poly(c,[(x+(r if q%2==0 else r*.45)*math.sin(rot+q*math.pi/5),y-(r if q%2==0 else r*.45)*math.cos(rot+q*math.pi/5)) for q in range(10)],col,out)
BEDR=bedroom()
def sidebed(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); shade(c,0,4,420,.5); [ (rrect(c,q-18,-70,36,74,8),c.set_source_rgb(.55,.33,.25),c.fill_preserve(),st(c,9)) for q in(-300,300)]; rrect(c,280,-330,56,300,26); c.set_source_rgb(.72,.45,.32); c.fill_preserve(); st(c,11); rrect(c,-330,-160,640,100,30); c.set_source_rgb(1,.96,.9); c.fill_preserve(); st(c,11); rrect(c,110,-230,170,86,36); c.set_source_rgb(1,1,1); c.fill_preserve(); st(c,10)
    c.new_path(); c.move_to(-336,-60); c.line_to(-336,-170); c.curve_to(-300,-215,40,-215,90,-176); c.line_to(100,-60); c.close_path(); c.set_source(lin(0,-210,0,-60,(0,hx('ff9a7a')),(1,hx('e0607a')))); c.fill_preserve(); st(c,11); [star5(c,q,-120,20,(1,.9,.55)) for q in(-260,-160,-60,40)]; c.restore()
def bedfront(c,t,x,y,k,fn,col=('ff9a7a','d9557a')):
    """fn(c) draws the head: boy at (x,y,k). Quilt covers from the chin down"""
    rrect(c,x-330*k,y-690*k,660*k,520*k,70*k); c.set_source(lin(0,y-690*k,0,y-200*k,(0,hx('c88458')),(1,hx('8a5038')))); c.fill_preserve(); st(c,14*k); rrect(c,x-255*k,y-590*k,510*k,300*k,110*k); c.set_source(lin(0,y-590*k,0,y-290*k,(0,WHT),(1,hx('cfd6f5')))); c.fill_preserve(); st(c,12*k); fn(c); b=8*math.sin(t*1.8)*k
    c.new_path(); c.move_to(x-420*k,y+400*k); c.line_to(x-400*k,y-270*k); c.curve_to(x-240*k,y-350*k-b,x+240*k,y-350*k-b,x+400*k,y-270*k); c.line_to(x+420*k,y+400*k); c.close_path(); p=c.copy_path(); c.set_source(lin(0,y-340*k,0,y+200*k,(0,hx(col[0])),(1,hx(col[1])))); c.fill_preserve(); c.save(); c.clip(); [star5(c,x+q*150*k+(75*k if z%2 else 0),y-200*k+z*130*k-b*.6,30*k,(1,.9,.55,.9),q) for q in range(-3,4) for z in range(4)]; c.restore(); c.new_path(); c.append_path(p); st(c,14*k)
    c.new_path(); c.move_to(x-402*k,y-262*k); c.curve_to(x-240*k,y-342*k-b,x+240*k,y-342*k-b,x+402*k,y-262*k); c.set_source_rgb(*INK); c.set_line_width(64*k); c.stroke_preserve(); c.set_source_rgb(1,.97,.92); c.set_line_width(42*k); c.stroke()
def clock(c,x,y,s,h,ring='ffcf4a'):
    """h = hour as a number, 3.5 = half past three"""
    c.save(); c.translate(x,y); c.scale(s,s); disc(c,8,16,166,(0,0,.1,.3)); disc(c,0,0,160,hx(ring)[:3],13); disc(c,0,0,130,(1,.99,.94),8)
    for q in range(1,13): u=q*math.pi/6; text(c,str(q),102*math.sin(u),-102*math.cos(u),34,(.2,.2,.35),1,0)
    for u,L_,w in((h*math.pi/6,58,17),(h*2*math.pi,86,11)): line(c,[(0,0),(L_*math.sin(u),-L_*math.cos(u))],w,INK)
    disc(c,0,0,13,(1,.4,.45),6); c.restore()
BC=['ff6b6b','ffd23f','4ad0c0','6aa5ff','c58cff']
def block(c,x,y,s,z,rot=0.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rrect(c,-55,-55,110,110,16); q=hx(BC[z%5]); c.set_source(lin(-50,-55,50,55,(0,mix3(q,WHT,.35)),(1,mix3(q,(.2,0,.3),.15)))); c.fill_preserve(); st(c,10); text(c,'ABCPZ'[z%5],0,2,70,WHT,1,.14); c.restore()
def sock(c,x,y,k,t):
    """pulled over the cap of a boy at (x,y,k)"""
    c.save(); c.translate(x,y-478*k); c.scale(k,k); c.rotate(.03*math.sin(t*1.9)); w=10*math.sin(t*2.3); path=lambda:(c.new_path(),c.move_to(-122,12),c.curve_to(-130,-120,-60,-178,30,-190),c.curve_to(120,-205,205,-170,226+w,-92),c.curve_to(236+w,-40,170+w,-30,150,-66),c.curve_to(132,-92,118,-70,122,12),c.close_path())
    path(); c.set_source_rgb(1,.96,.9); c.fill(); c.save(); path(); c.clip(); [line(c,[(-160,q),(260,q-60)],24,hx(z)[:3]) for q,z in((-10,'ff6b7a'),(-64,'6aa5ff'),(-118,'ff6b7a'),(-172,'6aa5ff'))]; disc(c,226+w,-70,46,(1,.42,.48)); c.restore(); path(); st(c,12); rrect(c,-132,-14,264,42,20); c.set_source_rgb(1,.85,.35); c.fill_preserve(); st(c,11); c.restore()
CREW=dict(sort=(.35,.62,1.),wash=(1,.60,.78),grow=(.45,.85,.42))
def crew(c,x,y,s,t,kind,arms=(.6,.6),look=(0,0),walk=None,mouth=0.,sad=0,hop=0.,hold=None):
    """bean with a lamp hat, y = feet. arms: -1 up .. 1 down, (left,right). hold(c,x,y) draws in the right hand"""
    q=1+.03*math.sin(t*4+x); col=CREW[kind]; c.save(); shade(c,x,y+4,90*s,.4); c.translate(x,y-hop); c.scale(s*q,s/q); ph=walk or 0
    for e in(-1,1): line(c,[(e*26,-40),(e*28+(20*math.sin(ph+e*1.57) if walk else 0),-4)],15,INK); line(c,[(e*28+(20*math.sin(ph+e*1.57) if walk else 0),-4),(e*28+20+(20*math.sin(ph+e*1.57) if walk else 0),-3)],15,INK)
    pts=[]
    for e,u in((-1,arms[0]),(1,arms[1])): u=u+.10*math.sin(t*3+e); X,Y=e*(66+62*math.cos(u)),-100+62*math.sin(u); line(c,[(e*60,-100),(X,Y)],14,INK); disc(c,X,Y,13,INK); pts.append((X,Y))
    rrect(c,-68,-188,136,160,64); c.set_source(rad(-24,-150,6,0,-105,110,(0,mix3(col,WHT,.6)),(.45,col),(1,mix3(col,(.05,.05,.3),.38)))); c.fill_preserve(); st(c,11); lx,ly=look
    for e in(-1,1):
        X=e*24+lx*9
        if t*1.1%2.9<.12: line(c,[(X-9,-116),(X+9,-116)],7,INK)
        else: disc(c,X,-116+ly*6,15,WHT,5); disc(c,X+lx*4,-115+ly*9,8,INK); disc(c,X+lx*4+3,-118+ly*9,2.6,WHT)
        disc(c,e*46,-92,9,(1,.45,.5,.5))
    if mouth>.12: oval(c,lx*8,-82,13,7+12*mouth,(.4,.05,.1),6)
    else: c.new_path(); c.arc(lx*8,-94 if not sad else -66,15,(.15 if not sad else 1.15)*math.pi,(.85 if not sad else 1.85)*math.pi); st(c,7)
    c.new_path(); c.arc(0,-158,66,math.pi,2*math.pi); c.close_path(); c.set_source(lin(-60,-220,60,-150,(0,(1,.93,.45)),(1,(.95,.62,.1)))); c.fill_preserve(); st(c,10); line(c,[(-84,-156),(84,-156)],24,INK); line(c,[(-82,-156),(82,-156)],10,(1,.78,.2)); disc(c,0,-190,19,(1,1,.85),7)
    if hold: hold(c,*pts[1])
    c.restore()
def inside(a,b,col,sd): return props.macro([a,b]+col,sd)
INP=inside((.62,.42,.86),(.26,.16,.50),[(.85,.6,1),(.55,.45,.95),(1,.72,.9),(.4,.28,.7)],41); INA=inside((.46,.86,.94),(.14,.42,.66),[(.7,1,1),(.45,.8,.95),(.9,.95,1),(.3,.65,.85)],42); ING=inside((1,.80,.45),(.80,.42,.24),[(1,.9,.6),(1,.72,.35),(1,.62,.4),(.95,.85,.45)],43)
def shelves():
    l=L2(); c=l.c
    for x in(-190,1960): rrect(c,x-30,60,60,900,14); c.set_source_rgb(.36,.22,.48); c.fill_preserve(); st(c,12)
    for y in(330,560,790): rrect(c,-240,y,2400,34,8); c.set_source(lin(0,y,0,y+34,(0,hx('b98be0')),(1,hx('6d47a0')))); c.fill_preserve(); st(c,10)
    c.set_source(lin(0,905,0,1215,(0,hx('8a5fc0')),(1,hx('4a2f80')))); c.rectangle(-240,905,2400,400); c.fill(); line(c,[(-240,905),(2160,905)],11,INK); return l.arr().copy()
SHELF=shelves(); ICO=('ball','star','apple','abc','sun','heart')
def memo(c,x,y,s,z,rot=0.,glow_=0.):
    """a memory: a lit glass box, y = bottom"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rrect(c,-62,-124,124,120,20); q=hx(BC[z%5]); c.set_source(rad(0,-64,8,0,-64,100,(0,mix3(q,WHT,.85)),(1,mix3(q,WHT,.12)))); c.fill_preserve(); st(c,10); k=ICO[z%6]
    if k=='ball': disc(c,0,-64,34,(1,.45,.4),7); line(c,[(-30,-72),(30,-56)],8,WHT)
    elif k=='star': star5(c,0,-64,42,(1,.85,.2),0,7)
    elif k=='apple': disc(c,-12,-58,25,(.9,.2,.25),7); disc(c,12,-58,25,(.9,.2,.25),7); disc(c,0,-56,22,(.9,.2,.25)); line(c,[(0,-82),(6,-100)],7,INK)
    elif k=='abc': text(c,'ABC',0,-64,50,WHT,1,.2)
    elif k=='sun': disc(c,0,-64,26,(1,.75,.15),7); [line(c,[(36*math.cos(u),-64+36*math.sin(u)),(48*math.cos(u),-64+48*math.sin(u))],7,(1,.6,.1)) for u in np.arange(0,6.2,.785)]
    else: c.new_path(); c.move_to(0,-34); c.curve_to(-60,-74,-30,-112,0,-82); c.curve_to(30,-112,60,-74,0,-34); c.close_path(); c.set_source_rgb(1,.35,.5); c.fill_preserve(); st(c,7)
    c.restore()
def bubbles(c,t,x0,x1,y0,y1,n=22,sd=2,k=1.):
    r=random.Random(sd)
    for q in range(n): p=(t*r.uniform(.10,.24)+r.random())%1; x=r.uniform(x0,x1)+18*math.sin(t*2+q); y=lerp(y0,y1,p); R=r.uniform(9,30)*k; a=math.sin(math.pi*p); disc(c,x,y,R,(1,1,1,.22*a)); c.new_path(); c.arc(x,y,R,0,7); c.set_source_rgba(1,1,1,.9*a); c.set_line_width(4); c.stroke(); disc(c,x-R*.35,y-R*.35,R*.2,(1,1,1,a))
def mop(c,x,y): line(c,[(x+30,y-150),(x-10,y+95)],20,INK); line(c,[(x+30,y-150),(x-10,y+95)],9,(.95,.75,.45)); [line(c,[(x-10,y+88),(x-10+q*16,y+132)],20,INK) for q in range(-3,4)]; [line(c,[(x-10,y+88),(x-10+q*16,y+130)],10,(1,1,1)) for q in range(-3,4)]
def ruler(c,x,y): c.save(); c.translate(x,y); c.rotate(.12); rrect(c,-20,-190,40,230,8); c.set_source_rgb(1,.85,.35); c.fill_preserve(); st(c,8); [line(c,[(-16,-170+q*30),(0,-170+q*30)],5,INK) for q in range(7)]; c.restore()
def snail(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); shade(c,0,4,130,.35); b=8*math.sin(t*2.2)
    c.new_path(); c.move_to(-120-b,0); c.curve_to(-60,-34,20,-40,70,-38); c.curve_to(84,-90,96,-120,124,-118); c.curve_to(160,-112,152,-60,140,-30); c.curve_to(134,0,120,0,100,0); c.close_path(); c.set_source(lin(0,-110,0,0,(0,(1,.86,.62)),(1,(.92,.62,.42)))); c.fill_preserve(); st(c,10)
    for e in(0,1): X=112+e*26; line(c,[(X,-112),(X+6+3*math.sin(t*2+e),-158)],9,INK); disc(c,X+6+3*math.sin(t*2+e),-164,15,WHT,6); disc(c,X+10,-162,6,INK)
    c.new_path(); c.arc(126,-78,13,.15*math.pi,.85*math.pi); st(c,6); disc(c,-10,-92,74,(.62,.45,.95),11); c.new_path()
    for q in range(40): u=q*.36; r=60-1.45*q; c.line_to(-10+r*math.cos(u),-92+r*math.sin(u))
    c.set_source_rgb(.36,.22,.65); c.set_line_width(9); c.stroke(); c.restore()
def storm(c,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s); r=random.Random(2); c.new_path(); [c.line_to(95*math.cos(q*.9+t*.8)*r.uniform(.5,1.1),48*math.sin(q*1.27+t*.8)*r.uniform(.6,1.1)) for q in range(34)]; c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke_preserve(); c.set_source_rgb(.62,.55,.75); c.set_line_width(7); c.stroke(); c.restore()
def koala(c,x,y,s,t):
    """asleep, hugging a trunk to its right"""
    g=(.62,.66,.74); d=mix3(g,(.1,.1,.25),.35); b=1+.025*math.sin(t*1.7); c.save(); c.translate(x,y); c.scale(s,s); oval(c,0,0,150*b,185*b,rad(-40,-60,20,0,0,200,(0,mix3(g,WHT,.4)),(1,d)),13); oval(c,-10,30,88,112,(.92,.93,.97))
    for q,w in((-70,-20),(110,30)): line(c,[(40,q),(210,q-w)],74,INK); line(c,[(40,q),(208,q-w)],52,g); [line(c,[(204,q-w+z*14),(222,q-w+z*14)],7,INK) for z in(-1,0,1)]
    c.translate(-20,-215+5*math.sin(t*1.7)); c.rotate(.16+.02*math.sin(t*1.7))
    for e in(-1,1): disc(c,e*138,-62,66,g,12); disc(c,e*138,-58,38,(1,.80,.85)); [line(c,[(e*138+z*20,-112),(e*138+z*27,-134)],9,INK) for z in(-1,0,1)]
    oval(c,0,0,152,126,rad(-40,-50,10,0,0,170,(0,mix3(g,WHT,.45)),(.6,g),(1,d)),13); oval(c,0,22,33,48,(.18,.17,.24),7); oval(c,-9,2,9,14,(1,1,1,.4))
    for e in(-1,1): c.new_path(); c.arc(e*72,-12,22,.12*math.pi,.88*math.pi); st(c,10); disc(c,e*98,36,18,(1,.55,.62,.5))
    c.new_path(); c.arc(0,72,16,.1*math.pi,.9*math.pi); st(c,8); c.restore()
def penguin(c,x,y,s,t,z=0,sleep=0.):
    c.save(); shade(c,x,y,95*s,.35); c.translate(x,y); c.scale(s,s); c.rotate(.04*math.sin(t*1.6+z)+.10*sleep); 
    for e in(-1,1): oval(c,e*34,-4,32,15,(1,.62,.2),7); c.save(); c.translate(e*84,-150); c.rotate(e*(-.35-.1*math.sin(t*2+z)*(1-sleep))); oval(c,0,40,22,66,(.14,.17,.30),8); c.restore()
    rrect(c,-88,-268,176,262,86); c.set_source(lin(-80,-260,80,0,(0,(.30,.35,.55)),(1,(.10,.12,.24)))); c.fill_preserve(); st(c,11); rrect(c,-62,-226,124,208,60); c.set_source_rgb(1,1,1); c.fill()
    c.new_path(); c.arc(0,-196,58,.12*math.pi,.88*math.pi); c.set_source_rgb(.12,.14,.26); c.set_line_width(6); c.stroke()
    for e in(-1,1):
        if sleep>.5 : c.new_path(); c.arc(e*26,-206,12,.12*math.pi,.88*math.pi); st(c,7)
        else: disc(c,e*26,-202,12,INK); disc(c,e*26+4,-206,4,WHT)
        disc(c,e*44,-176,10,(1,.55,.6,.5))
    poly(c,[(-15,-188),(15,-188),(0,-166)],(1,.62,.2),6); c.restore()
def snow():
    l=L2(); c=l.c; c.set_source(lin(0,-135,0,900,(0,hx('6fb6ee')),(1,hx('e6f6ff')))); c.paint()
    for x,h,w in((200,330,330),(700,240,260),(1350,380,380),(1850,260,300)): poly(c,[(x-w,760),(x-w*.55,760-h*.7),(x-w*.1,760-h),(x+w*.35,760-h*.6),(x+w*.6,760-h*.75),(x+w,760)],lin(0,760-h,0,760,(0,hx('ffffff')),(1,hx('8fcdf0')))); poly(c,[(x-w*.1,760-h),(x+w*.35,760-h*.6),(x+w*.1,760),(x-w*.1,760)],(.35,.65,.88,.35))
    c.set_source(lin(0,740,0,1215,(0,WHT),(1,hx('b9dcf2')))); c.new_path(); c.move_to(-240,770); c.curve_to(300,720,900,800,1400,745); c.curve_to(1700,720,1900,760,2160,750); c.line_to(2160,1215); c.line_to(-240,1215); c.close_path(); c.fill(); return solid(l)
def town():
    l=L2(); c=l.c; c.set_source(lin(0,-135,0,950,(0,hx('0d1446')),(1,hx('5a55a8')))); c.paint(); r=random.Random(8); [disc(c,r.uniform(-240,2160),r.uniform(-130,560),r.uniform(1.5,4.5),(1,1,.88,r.uniform(.4,1))) for _ in range(130)]; disc(c,1560,170,92,(1,.96,.76)); [disc(c,1560+x,170+y,q,(.93,.86,.62)) for x,y,q in((-30,-20,17),(24,28,22),(34,-34,11))]
    oval(c,500,1010,1000,240,(.14,.24,.42)); oval(c,1600,1020,900,230,(.11,.20,.38)); c.set_source(lin(0,900,0,1215,(0,hx('2f5d6a')),(1,hx('17324a')))); c.rectangle(-240,900,2400,400); c.fill(); return solid(l)
HOUSES=((170,1.0,'c9605f'),(560,1.25,'5f8fc9'),(980,1.05,'d99a4e'),(1370,1.3,'6fae7c'),(1780,1.05,'a878c9'))
def house(c,x,y,s,col,on,t):
    q=mix3(hx(col),(.1,.1,.4),.30); c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-140,-260,280,264,10); c.set_source(lin(0,-260,0,0,(0,q),(1,mix3(q,(0,0,.2),.35)))); c.fill_preserve(); st(c,11); poly(c,[(-176,-250),(0,-400),(176,-250)],mix3((.75,.3,.3),(.1,.1,.4),.35),11)
    for X in(-66,66): rrect(c,X-38,-206,76,82,8); c.set_source_rgb(*mix3((.12,.14,.32),(1,.86,.42),on)); c.fill_preserve(); st(c,9); line(c,[(X,-204),(X,-126)],7,INK); line(c,[(X-36,-165),(X+36,-165)],7,INK)
    rrect(c,-32,-90,64,94,10); c.set_source_rgb(.35,.2,.22); c.fill_preserve(); st(c,9); disc(c,16,-42,6,(1,.8,.3)); c.restore()
SNOW=snow(); TOWN=town()
