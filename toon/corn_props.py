"""Popcorn: kernel, fluff, the room inside a kernel, water drop that warms up to steam, glass pot, bowl."""
from shots import *
WARM=props.macro([(1,.78,.36),(.86,.40,.20),(1,.90,.55),(1,.65,.30),(1,.50,.35),(1,.95,.7)],61); TEAL=props.macro([(.35,.80,.78),(.10,.42,.52),(.6,.95,.85),(.3,.7,.75),(.95,.95,.7)],62)
def face(c,t,look=(0,0),mood='happy',mouth=0.,k=1.,y=0,blush=True):
    lx,ly=look; c.save(); c.translate(0,y); c.scale(k,k)
    for e in(-1,1):
        X=e*24+lx*7
        if mood in('sleep','yum') or t*1.03%2.9<.12: c.new_path(); (c.arc(X,-8,11,.12*math.pi,.88*math.pi) if mood!='yum' else c.arc(X,4,11,1.12*math.pi,1.88*math.pi)); st(c,7)
        else: disc(c,X,ly*4,17,WHT,5); disc(c,X+lx*5,1+ly*7,9,INK); disc(c,X+lx*5+3,-2+ly*7,3,WHT)
        disc(c,e*48,18,10,(1,.42,.40,.55)) if blush else None
    if mood=='wow' or mouth>.12: oval(c,lx*7,32,12,8+12*max(mouth,.4),(.4,.05,.08),6)
    elif mood=='sad': c.new_path(); c.arc(lx*7,46,15,1.15*math.pi,1.85*math.pi); st(c,7)
    else: c.new_path(); c.arc(lx*7,20,17,.12*math.pi,.88*math.pi); st(c,7)
    c.restore()
def kpath(c): c.new_path(); c.move_to(0,112); c.curve_to(-34,104,-92,30,-90,-34); c.curve_to(-88,-96,-40,-112,0,-100); c.curve_to(40,-112,88,-96,90,-34); c.curve_to(92,30,34,104,0,112); c.close_path()
def kernel(c,x,y,s,t,look=(0,0),mood='happy',hot=0.,rot=0.,crack=0.,mouth=0.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); kpath(c); a,b=mix3((1,.90,.42),(1,.72,.40),hot),mix3((.92,.58,.10),(.90,.28,.12),hot); c.set_source(rad(-30,-50,8,0,0,135,(0,mix3(a,WHT,.45)),(.45,a),(1,b))); c.fill_preserve(); st(c,11); c.save(); kpath(c); c.clip(); oval(c,0,122,44,46,(1,.96,.80)); c.restore(); kpath(c); st(c,11)
    c.save(); c.translate(-46,-58); c.rotate(.6); oval(c,0,0,13,26,(1,1,1,.7)); c.restore(); face(c,t,look,mood,mouth,1,-18)
    if crack>0: line(c,[(62,-88),(50,-62),(66,-48),(48,-26)][:2+int(crack*2)],8,(.40,.18,.06))
    c.restore()
def fluff(c,x,y,s,t,look=(0,0),mood='happy',rot=0.,sd=1,leg=0.,mouth=0.,plain=False):
    if s<=.02: return
    r=random.Random(sd); c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if leg>0: line(c,[(20,60),(34,60+80*leg)],50,INK); line(c,[(20,60),(34,60+80*leg)],30,(1,.95,.82)); oval(c,40,62+80*leg,34,18,(1,.95,.82),9)
    B=[(0,0,78)]+[(80*math.cos(q*.898+r.uniform(-.12,.12)),68*math.sin(q*.898+r.uniform(-.12,.12)),r.uniform(44,60)) for q in range(7)]
    for X,Y,R in B: disc(c,X,Y,R+10,INK)
    for X,Y,R in B[1:]+B[:1]: c.new_path(); c.arc(X,Y,R,0,7); c.set_source(rad(X-R*.3,Y-R*.4,3,X,Y,R*1.05,(0,WHT),(.6,(1,.98,.90)),(1,(.98,.85,.60)))); c.fill()
    for q in range(3): u=r.uniform(0,6); c.new_path(); c.arc(74*math.cos(u),62*math.sin(u),24,u+1,u+3); c.set_line_cap(1); c.set_source_rgba(.93,.72,.40,.8); c.set_line_width(6); c.stroke()
    oval(c,64,58,28,15,(.93,.60,.14),7)
    None if plain else face(c,t,look,mood,mouth,1.05,-6); c.restore()
def dropc(c,x,y,s,t,look=(0,0),mood='happy',heat=0.,mouth=0.):
    c.save(); c.translate(x,y+5*math.sin(t*3)); q=1+.04*math.sin(t*(4+14*heat)); c.scale(s*q,s/q); a,b=mix3((.70,.94,1),(1,.80,.72),heat),mix3((.16,.52,.95),(.95,.36,.36),heat); c.new_path(); c.move_to(0,-132); c.curve_to(22,-82,86,-34,86,24); c.arc(0,24,86,0,math.pi); c.curve_to(-86,-34,-22,-82,0,-132); c.close_path(); c.set_source(rad(-28,-10,8,0,20,110,(0,a),(1,b))); c.fill_preserve(); st(c,11); c.save(); c.translate(-46,-6); c.rotate(.5); oval(c,0,0,11,25,(1,1,1,.8)); c.restore(); face(c,t,look,mood,mouth,1,22); c.restore()
def steam(c,x,y,s,t,look=(0,0),sd=0,mood='wow',a=.93):
    """a puff of steam with a face"""
    c.save(); c.translate(x+7*math.sin(t*5+sd),y+7*math.cos(t*4+sd)); c.scale(s,s); B=[(0,0,64)]+[(62*math.cos(q*1.047+t*.8+sd),46*math.sin(q*1.047+t*.8+sd),40+6*math.sin(q*3+t*4)) for q in range(6)]
    for X,Y,R in B: disc(c,X,Y,R+8,(.30,.42,.62,a))
    for X,Y,R in B: disc(c,X,Y,R,(.93,.98,1,1))
    face(c,t,look,mood); c.restore()
def room_in(c,t,heat=0.,push=0.,soft=0.,gap=0.):
    """inside of a kernel: golden wall all round, starch pillows along it. world 1920x1080"""
    R=lambda u,k:(960+(880+k)*math.cos(u)*(1+.012*push*math.sin(t*26+u*3)),520+(500+k)*math.sin(u)*(1+.02*push*math.sin(t*26+u*2))); pal=lambda q:mix3(q,(1,.45,.30),.30*heat); c.save(); c.set_fill_rule(1); c.rectangle(-400,-400,2800,2000); c.new_sub_path(); [c.line_to(*R(q*.0785,0)) for q in range(80)]; c.close_path(); c.set_source(rad(960,520,560,960,520,1250,(0,pal((1,.86,.36))),(.35,pal((.95,.66,.16))),(1,pal((.70,.36,.08))))); c.fill(); c.restore()
    c.new_path(); [c.line_to(*R(q*.0785,0)) for q in range(80)]; c.close_path(); st(c,18); c.new_path(); [c.line_to(*R(q*.0785,34)) for q in range(80)]; c.close_path(); c.set_source_rgba(1,1,.8,.55); c.set_line_width(9); c.stroke()
    r=random.Random(6)   # two loose rows of cushions with pinched corners (one neat row looked like teeth)
    for row,n,kx in((0,17,850),(1,13,735)):
        for q in range(n):
            u=(q+.5*row)*2*math.pi/n+.1+r.uniform(-.05,.05); k=(1.12-.16*row)*(1+r.uniform(-.13,.13))*(1+.04*math.sin(t*2+q)+soft*.13*math.sin(t*3.4+q*1.9)); X,Y=960+kx*math.cos(u),520+(kx-370)*math.sin(u); a_=r.uniform(-.5,.5)+(u+1.57)*.25; w,h=104*k*(1+.12*soft),74*k*(1+.22*soft); tone=((1,.99,.95),(1,.95,.84),(.99,.92,.80))[(q+row)%3]
            c.save(); c.translate(X,Y); c.rotate(a_+.05*math.sin(t*1.7+q)); g=1.10+.16*soft; c.new_path(); c.move_to(-w,-h); c.curve_to(-w*.76,-h*.80,-w*.45,-h*g,0,-h*g); c.curve_to(w*.45,-h*g,w*.76,-h*.80,w,-h); c.curve_to(w*.84,-h*.72,w*g,-h*.4,w*g,0); c.curve_to(w*g,h*.4,w*.84,h*.72,w,h); c.curve_to(w*.76,h*.80,w*.45,h*g,0,h*g); c.curve_to(-w*.45,h*g,-w*.76,h*.80,-w,h); c.curve_to(-w*.84,h*.72,-w*g,h*.4,-w*g,0); c.curve_to(-w*g,-h*.4,-w*.84,-h*.72,-w,-h); c.close_path(); c.set_line_join(1); c.set_source(rad(-w*.25,-h*.3,5,0,0,w*1.25,(0,mix3(tone,(1,.92,.74),heat)),(1,mix3(mix3(tone,(.88,.72,.60),.30),(1,.66,.40),.5*heat)))); c.fill_preserve(); st(c,9)
            c.new_path(); c.arc(-w*.30,-h*.12,h*.55,math.pi*1.05,math.pi*1.5); c.set_line_cap(1); c.set_source_rgba(1,1,1,.95); c.set_line_width(11); c.stroke(); c.new_path(); c.arc(w*.25,h*.10,h*.60,.08*math.pi,.45*math.pi); c.set_source_rgba(.80,.60,.45,.55); c.set_line_width(7); c.stroke()
            c.restore()
INB_=props.macro([(1,.80,.46),(.90,.50,.24),(1,.90,.62),(1,.70,.36),(.98,.62,.34)],63)
def tilek():
    l=L2(); c=l.c; c.set_source(lin(0,-135,0,880,(0,hx('6fc6c4')),(1,hx('46999f')))); c.paint()
    for y in range(-1,7):
        for x in range(-2,18): X=x*150+(75 if y%2 else 0); rrect(c,X+4,y*130+4,142,122,12); c.set_source_rgba(*((1,1,1,.13) if (x*3+y)%4 else (1,.92,.62,.34))); c.fill()
    c.set_source(lin(0,860,0,1215,(0,hx('6a7a94')),(1,hx('37435c')))); c.rectangle(-240,880,2400,400); c.fill(); c.set_source_rgb(*hx('c5d0de')[:3]); c.rectangle(-240,858,2400,30); c.fill(); line(c,[(-240,858),(2160,858)],10,INK); line(c,[(-240,890),(2160,890)],7,INK)
    line(c,[(-240,210),(560,210)],30,INK); line(c,[(-240,210),(560,210)],16,hx('b8804a')[:3])
    for x,q in((0,'ff7a6b'),(200,'5ec9b0'),(400,'8fa2ff')): line(c,[(x,214),(x,270)],9,INK); rrect(c,x-52,266,104,96,26); c.set_source_rgb(*hx(q)[:3]); c.fill_preserve(); st(c,10); c.new_path(); c.arc(x+62,312,24,-1.4,1.4); st(c,10)
    return solid(l)
TILE=tilek()
def pot(c,x,y,s,t,heat=0.,fn=None,lid=True):
    """glass pot on a hob, y = bottom. fn(c) draws inside, floor at 0, about +-300 wide, 420 high"""
    c.save(); c.translate(x,y); c.scale(s,s); rrect(c,-330,0,660,34,14); c.set_source_rgb(*mix3((.22,.22,.28),(1,.42,.18),heat)); c.fill_preserve(); st(c,11); shp=lambda:(rrect(c,-320,-430,640,430,56)); shp(); c.set_source_rgba(.88,.96,1,.35); c.fill()
    if fn: c.save(); shp(); c.clip(); fn(c); c.restore()
    shp(); st(c,15); line(c,[(-282,-370),(-282,-120)],14,(1,1,1,.7)); [ (line(c,[(e*322,-330),(e*400,-330),(e*400,-260),(e*322,-260)],32,INK),line(c,[(e*326,-330),(e*400,-330),(e*400,-260),(e*326,-260)],15,(.95,.40,.36))) for e in(-1,1)]
    if lid: b=5*abs(math.sin(t*17))*heat; c.new_path(); c.move_to(-345,-432-b); c.curve_to(-250,-520-b,250,-520-b,345,-432-b); c.close_path(); c.set_source_rgba(.80,.92,1,.75); c.fill_preserve(); st(c,13); disc(c,0,-520-b,28,(.95,.40,.36),11)
    c.restore()
def bowl(c,x,y,s,t,n=26,sd=4):
    r=random.Random(sd); c.save(); c.translate(x,y); c.scale(s,s); shade(c,0,4,300,.4); P_=sorted([(r.uniform(-215,215),r.uniform(-330,-205)) for _ in range(n)],key=lambda q:q[1]); [fluff(c,X*(1-(-205-Y)/260),Y,.40,t,sd=q,plain=True,rot=q) for q,(X,Y) in enumerate(P_)]
    c.new_path(); c.move_to(-280,-215); c.curve_to(-250,-60,-190,0,-120,0); c.line_to(120,0); c.curve_to(190,0,250,-60,280,-215); c.close_path(); c.set_source(lin(-280,0,280,0,(0,hx('ff6f7d')),(.5,hx('ff97a0')),(1,hx('d9455c')))); p=c.copy_path(); c.fill(); c.save(); c.append_path(p); c.clip(); [poly(c,[(q*110-24,-230),(q*110+24,-230),(q*80+18,10),(q*80-18,10)],(1,1,1,.85)) for q in range(-2,3)]; c.restore(); c.append_path(p); st(c,13); c.restore()
def burst(c,x,y,t,t0,R=420,n=14):
    u=(t-t0)/.45
    if 0<u<1: [line(c,[(x+R*(.35+.5*u)*math.cos(z),y+R*(.35+.5*u)*math.sin(z)),(x+R*(.5+.6*u)*math.cos(z),y+R*(.5+.6*u)*math.sin(z))],20*(1-u)+3,(1,1,.85,1-u*.6)) for z in np.arange(n)*6.283/n]
