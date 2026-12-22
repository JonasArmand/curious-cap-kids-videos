"""Seed detective: the sleeping seed, melon, inside views (food pipe, stomach, intestine), detective hat, notebook, bird, sprout."""
from props import *
from props_ant import car, drop
PK,PD,PL=(.96,.58,.60),(.66,.25,.33),(1,.80,.78)
def glass(c,x,y,R,hd=1):
    line(c,[(x+hd*R*.72,y+R*.72),(x+hd*R*1.5,y+R*1.5)],R*.26,INK); line(c,[(x+hd*R*.80,y+R*.80),(x+hd*R*1.48,y+R*1.48)],R*.15,(.85,.32,.30)); c.new_path(); c.arc(x,y,R,0,7); c.set_source_rgb(*INK); c.set_line_width(R*.166); c.stroke_preserve(); c.set_source_rgb(1,.82,.25); c.set_line_width(R*.08); c.stroke(); c.new_path(); c.arc(x,y,R*.82,1.08*math.pi,1.36*math.pi); c.set_line_cap(1); c.set_source_rgba(1,1,1,.7); c.set_line_width(R*.06); c.stroke()
def seed(c,x,y,s,t,rot=0.,awake=0.,coat=0.,sprout_=0.,z=True):
    """watermelon seed, point up. awake 0..1 opens the eyes, coat 0..1 = the shine of the hard coat"""
    c.save(); c.translate(x,y); c.rotate(rot+.05*math.sin(t*2)); c.scale(s,s*(1+.02*math.sin(t*2.4)))
    if sprout_>0: sprout(c,0,-92,.9,sprout_,t)
    shp=lambda:(c.new_path(),c.move_to(0,-112),c.curve_to(34,-96,82,-30,82,28),c.curve_to(82,84,44,112,0,112),c.curve_to(-44,112,-82,84,-82,28),c.curve_to(-82,-30,-34,-96,0,-112),c.close_path())
    if coat>0: shp(); c.set_line_join(1); c.set_source_rgba(1,.92,.35,.95*coat); c.set_line_width(44); c.stroke()
    shp(); c.set_source(rad(-28,-30,8,0,10,125,(0,(.62,.42,.30)),(.45,(.40,.25,.18)),(1,(.20,.11,.09)))); c.fill_preserve(); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    c.save(); c.translate(-36,-34); c.rotate(.5); c.scale(.42,1); disc(c,0,0,28,(1,1,1,.45)); c.restore(); CR=(1,.93,.80)
    for e in(-1,1):
        if awake>.4: disc(c,e*30,14,17*awake,(1,1,1),5); disc(c,e*30+2,15,8*awake,INK); disc(c,e*30+5,11,3*awake,(1,1,1))
        else: c.new_path(); c.arc(e*30,8,15,.12*math.pi,.88*math.pi); c.set_line_cap(1); c.set_source_rgb(*CR); c.set_line_width(7); c.stroke()
        disc(c,e*50,42,11,(1,.5,.45,.55))
    c.new_path(); c.arc(0,34,16,.15*math.pi,.85*math.pi); c.set_line_cap(1); c.set_source_rgb(*CR); c.set_line_width(7); c.stroke(); c.restore()
    if z and awake<.4:
        for q in range(3): u=(t*.45+q/3)%1; text(c,'z',x+s*(70+60*u+14*math.sin(u*7)),y-s*(80+110*u),s*(34+34*u),(1,1,1),math.sin(math.pi*u),.16)
def sprout(c,x,y,s,k,t):
    if k<=0: return
    h=170*k; b=14*math.sin(t*1.6)*k; c.save(); c.translate(x,y); c.scale(s,s); c.set_line_cap(1)
    for w,col in((26,INK),(13,(.45,.78,.30))): c.new_path(); c.move_to(0,8); c.curve_to(-14,-h*.4,12,-h*.7,b,-h); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    q=cl(k*1.6-.6)
    if q>0: [(c.save(),c.translate(b,-h),c.rotate(e*(.95+.06*math.sin(t*2))),c.scale(q,q),c.new_path(),c.move_to(0,0),c.curve_to(-46,-34,-40,-96,0,-128),c.curve_to(40,-96,46,-34,0,0),c.close_path(),c.set_source(lin(-40,0,40,0,(0,(.66,.93,.42)),(1,(.25,.62,.24)))),c.fill_preserve(),c.set_source_rgb(*INK),c.set_line_width(10),c.stroke(),line(c,[(0,-12),(0,-96)],5,(.85,1,.65)),c.restore()) for e in(-1,1)]
    c.restore()
def melon(c,x,y,s,rot=0.,bite=0,hot=None):
    """slice: rind down, tip up. hot = index of the seed that glows"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); A=.62
    def w(R): c.new_path(); c.move_to(0,-190); c.arc_negative(0,-190,R,math.pi/2+A*-1,math.pi/2+A) if 0 else c.arc(0,-190,R,math.pi/2-A,math.pi/2+A); c.close_path()
    c.push_group(); w(330); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(26); c.stroke_preserve(); c.set_source_rgb(.16,.52,.24); c.fill(); w(306); c.set_source_rgb(.90,1,.78); c.fill(); w(286); c.set_source(lin(0,-190,0,110,(0,(1,.42,.42)),(1,(.90,.20,.27)))); c.fill()
    for q,(X,Y) in enumerate(((0,-70),(-46,-10),(42,-14),(-78,46),(0,42),(80,44))):
        if q==0 and bite: continue
        c.save(); c.translate(X,Y); c.rotate(-X*.004); c.scale(.6,1); disc(c,0,0,14,(.18,.10,.09),4); disc(c,-4,-4,4,(.7,.55,.5)); c.restore()
    if bite:
        c.set_operator(0)
        for X,Y in((-42,-128),(0,-104),(42,-128),(0,-170)): c.new_path(); c.arc(X,Y,44,0,7); c.fill()
        c.set_operator(2); c.new_path(); c.arc_negative(-42,-128,44,1.75,.75); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.new_path(); c.arc_negative(0,-104,44,2.55,.6); c.stroke(); c.new_path(); c.arc_negative(42,-128,44,2.4,1.4); c.stroke()
    c.pop_group_to_source(); c.paint(); c.restore()
def chunk(c,x,y,s,rot,col=(1,.36,.38)):
    if s<.03: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.new_path(); c.move_to(-70,30); c.curve_to(-80,-30,-40,-62,10,-58); c.curve_to(64,-54,84,-14,72,30); c.curve_to(54,62,-50,66,-70,30); c.close_path(); c.set_source(lin(0,-60,0,60,(0,mix(col,(1,1,1),.3)),(1,mix(col,(.5,0,.1),.3)))); c.fill_preserve(); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke(); disc(c,-22,-24,10,(1,1,1,.5)); c.restore()
# ---------- detective kit
def dpip(c,x,y,k,t,mouth=0.,look=(0,0),talk=0.,shadow=None,flap=1.,rot=0.,eyes='auto',hat='det'):
    pip(c,x,y,k,t,mouth,look,talk,shadow=shadow,flap=flap,rot=rot,eyes=eyes)
    if not hat: return
    fy=14*math.sin(t*3.2)*flap; c.save(); c.translate(x,y+fy-8*talk*abs(math.sin(t*7))); sq=1+.03*math.sin(t*6.4)+.04*talk*math.sin(t*14); c.scale(k/sq,k*sq); c.rotate(math.radians(rot+4*math.sin(t*2.3)+5*talk*math.sin(t*5))); c.translate(0,-42)
    if hat=='det':
        c.set_line_join(1)
        for e in(-1,1): c.new_path(); c.move_to(e*44,2); c.curve_to(e*78,-6,e*108,4,e*112,18); c.curve_to(e*84,20,e*60,18,e*40,14); c.close_path(); c.set_source_rgb(.62,.42,.24); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        c.new_path(); c.arc(0,4,62,math.pi,0); c.close_path(); c.set_source(lin(0,-60,0,6,(0,(.86,.64,.40)),(1,(.62,.42,.24)))); c.fill_preserve(); c.save(); c.clip(); [line(c,[(q,-70),(q,10)],5,(.45,.28,.15,.7)) for q in(-36,-12,12,36)]; [line(c,[(-70,q),(70,q)],5,(.45,.28,.15,.7)) for q in(-40,-18)]; c.restore(); c.new_path(); c.arc(0,4,62,math.pi,0); c.close_path(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); disc(c,0,-60,11,(.95,.35,.35),6)
    else:   # straw gardener hat
        c.translate(0,-20); c.save(); c.scale(1,.17); disc(c,0,20,104,(1,.86,.48),8); c.restore(); c.new_path(); c.arc(0,4,56,math.pi,0); c.close_path(); c.set_source(lin(0,-55,0,6,(0,(1,.93,.62)),(1,(.92,.72,.34)))); c.fill_preserve(); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); line(c,[(-53,-7),(53,-7)],13,(.95,.35,.40)); sprout(c,34,-20,.22,1,t)
    c.restore()
def book(c,x,y,s,rot,draw=None,title=None):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); rrect(c,-262,-302,524,604,34); c.set_source_rgb(.20,.42,.70); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); rrect(c,-232,-272,464,544,18); c.set_source(lin(0,-272,0,272,(0,(1,.99,.93)),(1,(.95,.90,.78)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    [line(c,[(q*66,-290),(q*66,-250)],11,(.5,.52,.58)) for q in(-3,-2,-1,0,1,2,3)]
    if title: [text(c,q,0,-196+j*62,54,(.20,.30,.45),1,0) for j,q in enumerate(title)]
    if draw: draw(c)
    c.restore()
def tick(c,x,y,s): disc(c,x,y,50*s,(.20,.80,.40),8*s); line(c,[(x-22*s,y+2*s),(x-6*s,y+19*s),(x+25*s,y-17*s)],14*s,(1,1,1))
def cross(c,x,y,s): disc(c,x,y,50*s,(.95,.32,.32),8*s); line(c,[(x-19*s,y-19*s),(x+19*s,y+19*s)],14*s,(1,1,1)); line(c,[(x+19*s,y-19*s),(x-19*s,y+19*s)],14*s,(1,1,1))
def icon(c,q,x,y,s,t):
    c.save(); c.translate(x,y); c.scale(s,s)
    if q==0: c.rotate(.06*math.sin(t*3)); c.new_path(); c.move_to(0,-88); c.curve_to(18,-44,62,-10,62,30); c.curve_to(62,66,34,90,0,90); c.curve_to(-34,90,-62,66,-62,30); c.curve_to(-62,-10,-18,-44,0,-88); c.close_path(); c.set_source(lin(0,-80,0,90,(0,(.62,.88,1)),(1,(.16,.50,.95)))); c.fill_preserve(); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); c.new_path(); c.arc(-4,32,38,.55*math.pi,1.0*math.pi); c.set_line_cap(1); c.set_source_rgba(1,1,1,.85); c.set_line_width(10); c.stroke()
    elif q==1:
        [line(c,[(76*math.cos(u*.785+t*.5),76*math.sin(u*.785+t*.5)),(100*math.cos(u*.785+t*.5),100*math.sin(u*.785+t*.5))],14,(1,.72,.15)) for u in range(8)]; disc(c,0,0,56,(1,.84,.25),9); [disc(c,e*20,-6,7,INK) for e in(-1,1)]; c.new_path(); c.arc(0,6,20,.15*math.pi,.85*math.pi); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    elif q==2:
        for y_,w,r in((-34,70,20),(4,96,26),(42,58,18)):
            o=8*math.sin(t*3+y_)
            for lw,col in((24,INK),(12,(.75,.93,1))): c.new_path(); c.move_to(-w+o,y_); c.line_to(w-22+o,y_); c.arc_negative(w-22+o,y_-r,r,math.pi/2,-math.pi*.8); c.set_line_cap(1); c.set_source_rgb(*col); c.set_line_width(lw); c.stroke()
    else:
        disc(c,0,0,78,(1,1,1),13,(.30,.42,.75)); disc(c,0,0,70,(1,1,1),4); [line(c,[(56*math.cos(u*.5236),56*math.sin(u*.5236)),(64*math.cos(u*.5236),64*math.sin(u*.5236))],6,INK) for u in range(12)]; line(c,[(0,0),(46*math.sin(t*2.4),-46*math.cos(t*2.4))],8,INK); line(c,[(0,0),(32*math.sin(t*.3),-32*math.cos(t*.3))],11,INK); disc(c,0,0,8,(.95,.3,.3))
    c.restore()
# ---------- inside views
INB=macro([PK,PD,PL,(.98,.68,.62),(.86,.42,.48),(1,.86,.80)],23)
INB=cv2.addWeighted(INB,.55,np.full_like(INB,(120,95,205)),.45,0)
def pipe(c,t,off,wv,open_=0.,amp=205):
    """food pipe from the side: walls left and right, wv = y of the squeeze, off = how far we have moved down"""
    R=lambda y:300-amp*math.exp(-((y-wv)/125)**2)+9*math.sin((y+off)*.021)+open_*max(0,(y-520)/420)**2*700
    ys=range(-160,1260,20); c.new_path(); c.rectangle(-300,-300,2520,1700); c.set_source(lin(620,0,1300,0,(0,(.52,.16,.26)),(.5,(.80,.38,.44)),(1,(.52,.16,.26)))); c.fill()
    for q in range(-1,14):   # soft rings
        y=(q*120-off)%1680-200; r=R(y)
        c.new_path(); c.move_to(960-r,y-26); c.curve_to(960-r*.4,y+26,960+r*.4,y+26,960+r,y-26); c.set_source_rgba(.40,.10,.20,.35); c.set_line_width(15); c.stroke()
    for e in(-1,1):
        P=[(960+e*R(y),y) for y in ys]; c.new_path(); c.move_to(960+e*1500,-160); [c.line_to(*p) for p in P]; c.line_to(960+e*1500,1260); c.close_path(); c.set_source(lin(960+e*230,0,960+e*1050,0,(0,PL),(.10,PK),(.55,(.88,.44,.50)),(1,(.70,.28,.38)))); c.fill()
        for o,w,col in((0,15,INK),(26,16,(1,.90,.86,.8))): c.new_path(); [c.line_to(x+e*o,y) for x,y in P]; c.set_line_join(1); c.set_source_rgba(*(col if len(col)>3 else (*col,1))); c.set_line_width(w); c.stroke()
        for q in range(-1,14):
            y=(q*120-off)%1680-200; r=R(y); c.new_path(); c.move_to(960+e*(r+70),y); c.curve_to(960+e*(r+170),y+22,960+e*(r+260),y+14,960+e*(r+340),y-14); c.set_line_cap(1); c.set_source_rgba(.62,.22,.32,.55); c.set_line_width(13); c.stroke()
def squeeze_arrows(c,wv,k,t):
    for e in(-1,1):
        c.save(); c.translate(960+e*(330+18*math.sin(t*8)),wv); c.scale(-e*k,k); [line(c,p,w,col) for w,col in((44,INK),(24,(1,.90,.35))) for p in([(-95,0),(60,0)],[(16,-46),(64,0),(16,46)])]; c.restore()
def stomach(c,t,lev,front):
    """call twice: front=False draws the bag and the soup behind the food, True the soup in front and the wall"""
    wv=lambda x,p,a:lev+a*math.sin(x*.0085+t*2.6+p)+a*.5*math.sin(x*.019-t*3.7+p)
    if not front:
        c.new_path(); c.rectangle(-300,-300,2520,1700); c.set_source(lin(0,60,0,lev+80,(0,(.62,.24,.32)),(1,(.86,.46,.46)))); c.fill()
        for q in range(7): x=260+q*230; c.new_path(); c.move_to(x,40); c.curve_to(x-40,200,x+40,320,x+10*math.sin(t+q),lev+40); c.set_line_cap(1); c.set_source_rgba(.48,.15,.24,.35); c.set_line_width(30); c.stroke()
    c.new_path(); c.move_to(-300,1400); [c.line_to(x,wv(x,0 if front else 1.7,22)+(44 if front else 0)) for x in range(-300,2260,24)]; c.line_to(2220,1400); c.close_path(); c.set_source(lin(0,lev,0,1100,(0,(1,.70,.42,.80 if front else 1)),(1,(.92,.40,.30,.97 if front else 1)))); c.fill_preserve(); c.set_source_rgba(1,.92,.70,.9); c.set_line_width(9); c.stroke()
    if front:
        for q in range(16): u=(t*.35+q*.137)%1; x=230+(q*397)%1500; y=1000-u*(1000-lev-70); r=9+(q%4)*7; disc(c,x+12*math.sin(t*3+q),y,r,(1,.90,.70,.55*(1-u*.4)),4,(1,.97,.88))
        N=72; P=[]
        for q in range(N): u=q/N*2*math.pi; k=1+.022*math.sin(3*u+t*2.1)+.022*math.sin(5*u-t*2.9); P.append((960+900*k*math.copysign(abs(math.cos(u))**.8,math.cos(u)),540+500*k*math.copysign(abs(math.sin(u))**.8,math.sin(u))))
        c.new_path(); c.rectangle(-400,-400,2720,1900); c.move_to(*P[-1]); [c.line_to(*p) for p in P[::-1]]; c.close_path(); c.set_fill_rule(1); c.set_source(rad(960,540,700,960,540,1250,(0,PL),(.18,PK),(1,(.70,.28,.38)))); c.fill(); c.set_fill_rule(0); c.new_path(); [c.line_to(*p) for p in P]; c.close_path(); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(15); c.stroke()
ROW=(400,555,710,865)
def _coil():
    P=[]; r=77.5
    for q,y in enumerate(ROW):
        xs=np.arange(420,1500,12.); xs=xs if q%2==0 else xs[::-1]; P+=[(x,y+13*math.sin(x*.016+q)) for x in xs]
        if q<3: e=1 if q%2==0 else -1; x0=1500 if e>0 else 420; P+=[(x0+e*r*1.25*math.sin(u),y+r-r*math.cos(u)) for u in np.linspace(0,math.pi,22)[1:-1]]
    P=[(-260,400)]+[(x,400.) for x in range(-248,420,12)]+P+[(x,865.) for x in range(408,-280,-12)]; return P
CO=_coil()
def at(u): f=cl(u)*(len(CO)-1.001); q=int(f); a,b=CO[q],CO[q+1]; return lerp(a[0],b[0],f-q),lerp(a[1],b[1],f-q),math.atan2(b[1]-a[1],b[0]-a[0])
def tube(c,P,s=1.):
    c.set_line_cap(1); c.set_line_join(1)
    for w,col in((146,INK),(122,PK),(108,PL),(92,PK),(78,INK),(66,(.72,.32,.40)),(40,(.82,.42,.47))): c.new_path(); [c.line_to(*p) for p in P]; c.set_source_rgb(*col); c.set_line_width(w*s); c.stroke()
_l=L2(); tube(_l.c,CO); 
for _q in range(8,len(CO)-8,7):
    _x,_y=CO[_q]; _a=math.atan2(CO[_q+1][1]-_y,CO[_q+1][0]-_x)+math.pi/2; [line(_l.c,[(_x+e*37*math.cos(_a),_y+e*37*math.sin(_a)),(_x+e*56*math.cos(_a),_y+e*56*math.sin(_a))],6,(.80,.38,.46,.8)) for e in(-1,1)]
COIL=_l.arr().copy()
def minicoil(c,x,y,s,u=None,t=0.):
    c.save(); c.translate(x,y); c.scale(s,s); c.translate(-960,-632); tube(c,[p for p in CO if 300<p[0]<1630]) ; 
    if u is not None: X,Y,_=at(u); seed(c,X,Y,.42,t,z=False)
    c.restore()
def bag(c,x,y,s,t,full=True):   # small stomach for the magic glass
    c.save(); c.translate(x,y); c.scale(s,s); c.new_path(); c.move_to(-26,-190); c.curve_to(-24,-110,-40,-70,-30,-40); c.curve_to(-20,-120,100,-130,120,-20); c.curve_to(136,90,20,140,-60,110); c.curve_to(-120,90,-130,120,-170,120); c.line_to(-170,70); c.curve_to(-120,70,-90,40,-76,-10); c.curve_to(-70,-60,-80,-120,-76,-190); c.close_path(); c.set_source(lin(0,-190,0,130,(0,PL),(1,(.88,.42,.48)))); c.fill_preserve(); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); c.restore()
# ---------- outside
def bird(c,x,y,s,t,d=1,fly=0.,peck=0.,berry=0.):
    c.save(); c.translate(x,y); c.scale(s*d,s); c.rotate(-.12*fly); c.set_line_join(1); BL,BD=(.30,.26,.30),(.13,.11,.15)
    if not fly: [line(c,[(q,60),(q+4,112),(q+26,112)],8,(.75,.48,.18)) for q in(-14,16)]
    c.new_path(); c.move_to(-90,10); c.line_to(-216,40); c.line_to(-206,74); c.line_to(-70,60); c.close_path(); c.set_source_rgb(*BD); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.save(); c.scale(1,.66); disc(c,-10,24,108,BL,10); disc(c,20,60,70,(.46,.38,.38)); c.restore()
    c.save(); c.translate(82,-48+peck*40); c.rotate(peck*.6); c.new_path(); c.move_to(44,-10); c.line_to(106,4); c.line_to(44,18); c.close_path(); c.set_source_rgb(1,.68,.16); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); disc(c,0,0,56,BL,10); disc(c,18,-10,16,(1,.80,.25),3); disc(c,20,-10,11,INK); disc(c,24,-14,4,(1,1,1)); disc(c,112,6,23*berry,(.92,.16,.20),6) if berry>0 else None; c.restore()
    a=.9*math.sin(t*15)*fly-.35*fly; c.save(); c.translate(6,-2); c.rotate(a*-1); c.new_path(); c.move_to(20,-12)
    if fly: c.curve_to(-10,-120,-70,-190,-130,-220); c.curve_to(-140,-120,-110,-20,-60,16)
    else: c.curve_to(-30,-46,-110,-10,-170,44); c.curve_to(-90,60,-20,52,20,20)
    c.close_path(); c.set_source(lin(0,-150,0,40,(0,BD),(1,(.38,.33,.38)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.restore(); c.restore()
def bush(c,x,y,s,seed_=2,berries=True,miss=()):
    r=random.Random(seed_); c.save(); c.translate(x,y); c.scale(s,s); P=[(r.uniform(-190,190),-r.uniform(20,250)) for _ in range(34)]; P=[(X*(1-abs(Y+110)/420),Y) for X,Y in P]; [disc(c,X,Y,71,INK) for X,Y in P]
    for X,Y in sorted(P,key=lambda p:p[1]): c.set_source(rad(X-20,Y-34,2,X,Y,62,(0,(.55,.85,.38)),(1,(.13,.44,.22)))); c.new_path(); c.arc(X,Y,62,0,7); c.fill()
    if berries: [(line(c,[(X,Y-26),(X+3,Y-10)],5,(.25,.45,.2)),disc(c,X,Y,21,(.92,.16,.20),6),disc(c,X-6,Y-7,5,(1,.8,.8))) for q,(X,Y) in enumerate(((-150,-90),(-90,-200),(-30,-110),(40,-240),(70,-150),(150,-110),(190,-190),(-10,-40),(110,-50))) if q not in miss]
    c.restore()
def wall(c,x0,x1,y,h):
    r=random.Random(4); bh=78; c.new_path(); c.rectangle(x0-8,y-8,x1-x0+16,h+16); c.set_source_rgb(*INK); c.fill()
    for q in range(int(h/bh)+1):
        x=x0-(q%2)*70
        while x<x1:
            w=r.uniform(120,190); a,b=max(x,x0),min(x+w,x1); k=r.uniform(-.07,.07)
            if b-a>14: rrect(c,a+4,y+q*bh+4,b-a-8,min(bh,h-q*bh)-8 if h-q*bh>16 else 8,18); c.set_source(lin(0,y+q*bh,0,y+q*bh+bh,(0,(.80+k,.78+k,.76+k)),(1,(.56+k,.54+k,.56+k)))); c.fill()
            x+=w
def babytree(c,x,y,s,t):
    b=10*math.sin(t*1.3); c.save(); c.translate(x,y); c.scale(s,s)
    for w,col in((36,INK),(21,(.55,.36,.22))): c.new_path(); c.move_to(0,6); c.curve_to(-14,-90,12,-150,b,-230); c.move_to(-2,-110); c.line_to(-62,-170); c.move_to(2,-140); c.line_to(60,-196); c.set_line_cap(1); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    r=random.Random(8); P=[(r.uniform(-105,105)+b,-r.uniform(180,330)) for _ in range(17)]; [disc(c,X,Y,51,INK) for X,Y in P]
    for X,Y in sorted(P,key=lambda p:-p[1]): c.set_source(rad(X-14,Y-22,2,X,Y,44,(0,(.68,.92,.42)),(1,(.22,.58,.26)))); c.new_path(); c.arc(X,Y,44,0,7); c.fill()
    [disc(c,X+b,Y,13,(.92,.16,.2),5) for X,Y in((-60,-240),(20,-290),(70,-220),(-10,-200))]; c.restore()
def bean(c,x,y,s,t,wet=0.,root=0.):
    c.save(); c.translate(x,y); c.scale(s,s)
    if root>0:
        for w,col in((30,INK),(17,(1,.98,.88))): c.new_path(); c.move_to(52,20); c.curve_to(100,30,120*root,60+40*root,70+110*root,30+80*root); c.set_line_cap(1); c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    c.new_path(); c.move_to(-90,-4); c.curve_to(-92,-58,-40,-68,2,-64); c.curve_to(50,-68,96,-52,90,2); c.curve_to(84,46,42,46,18,33); c.curve_to(6,26,-6,26,-18,33); c.curve_to(-42,46,-86,46,-90,-4); c.close_path(); c.set_source(rad(-30,-34,6,0,0,110,(0,(1,.94,.82)),(.5,(.86,.66,.46)),(1,(.60,.38,.24)))); c.fill_preserve(); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke(); disc(c,-36,-30,10,(1,1,1,.8))
    e_=root>.5
    for e in(-1,1): (disc(c,e*20+4,-16,8,INK),disc(c,e*20+6,-19,3,(1,1,1))) if e_ else (c.new_path(),c.arc(e*20+4,-20,10,.12*math.pi,.88*math.pi),c.set_line_cap(1),c.set_source_rgb(*INK),c.set_line_width(5),c.stroke())
    c.new_path(); c.arc(4,-6,10,.15*math.pi,.85*math.pi); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke(); c.restore()
def paper(c,x,y,w,h,wet):
    c.save(); c.translate(x,y); rrect(c,-w/2,-h/2,w,h,20); c.set_source(lin(0,-h/2,0,h/2,(0,(1,1,1)),(1,(.90,.92,.96))) if not wet else lin(0,-h/2,0,h/2,(0,(.80,.92,1)),(1,(.60,.80,.96)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    for q in range(int(w/64)): [disc(c,-w/2+48+q*64,-h/2+34+j*54,5,(.72,.80,.90,.8)) for j in range(int((h-30)/54))]
    if wet: [drop(c,X,Y,R) for X,Y,R in((-w*.40,h*.28,20),(w*.38,-h*.30,24),(-w*.30,-h*.32,15),(w*.42,h*.28,14))]
    c.restore()
def kitchen():
    b=macro([(1,.90,.72),(.98,.80,.60),(.75,.90,.92),(1,.96,.86),(.90,.72,.55),(.62,.84,.84)],31); b=cv2.addWeighted(b,.6,np.full_like(b,(205,228,250)),.4,0); l=L2(); c=l.c; c.new_path(); c.rectangle(-240,560,2400,700); c.set_source(lin(0,560,0,1215,(0,hx('dba066')),(1,hx('9a6236')))); c.fill(); line(c,[(-240,560),(2160,560)],14,INK); line(c,[(-240,576),(2160,576)],8,(1,.86,.62))
    r=random.Random(2)
    for _ in range(26): X,Y=r.uniform(-240,2000),r.uniform(610,1200); line(c,[(X,Y),(X+r.uniform(120,420),Y+r.uniform(-6,6))],r.uniform(3,7),(.55,.33,.16,.35))
    return sets.comp(b,l,0)
KIT=kitchen()
def bath():
    l=L2(); c=l.c; c.set_source(lin(0,-135,0,950,(0,hx('bfe6ee')),(1,hx('8fc9d8')))); c.paint()
    for q in range(-2,19): line(c,[(q*130,-135),(q*130,900)],5,(1,1,1,.45))
    for q in range(-1,8): line(c,[(-240,q*130),(2160,q*130)],5,(1,1,1,.45))
    c.new_path(); c.rectangle(-240,905,2400,400); c.set_source(lin(0,905,0,1215,(0,hx('e8b98a')),(1,hx('b07c50')))); c.fill(); line(c,[(-240,905),(2160,905)],22,INK); line(c,[(-240,905),(2160,905)],9,(1,1,1))
    rrect(c,700,120,520,790,16); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke(); rrect(c,740,160,440,750,10); c.set_source(lin(740,0,1180,0,(0,hx('5fc3b4')),(1,hx('3b9a92')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    for y,h in((500,170),(710,170)): rrect(c,790,y,340,h,14); c.set_source_rgba(1,1,1,.18); c.fill_preserve(); c.set_source_rgba(0,.2,.2,.4); c.set_line_width(7); c.stroke()
    c.save(); c.translate(960,330); c.scale(1.5,1.5); c.new_path(); c.move_to(0,56); c.curve_to(-92,-8,-58,-70,0,-26); c.curve_to(58,-70,92,-8,0,56); c.close_path(); c.set_source_rgb(1,.45,.50); c.fill_preserve(); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.restore(); disc(c,1140,585,24,(1,.84,.30),9)
    c.save(); c.translate(960,948); c.scale(1,.2); disc(c,0,0,250,(.95,.45,.50),9); disc(c,0,0,200,(1,.72,.72)); c.restore(); return solid(l)
BATH=bath()
