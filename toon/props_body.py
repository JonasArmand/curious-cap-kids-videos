"""Props for body and animal shorts: cat, brain, giant eye, dust friends."""
from short_common import *
def st(c,w=10): c.set_source_rgb(*INK); c.set_line_width(w); c.set_line_join(1); c.set_line_cap(1); c.stroke()
def dust(c,x,y,s,t,z=0,mood='happy',col=(.72,.68,.78),a=1.,rot=0.,arms=0.):
    if s<=.02 or a<=.01: return
    c.save(); c.translate(x,y); c.rotate(rot+.1*math.sin(t*2+z)); c.scale(s,s); c.new_path()
    for q in range(28): r=(50 if q%2 else 38)+4*math.sin(t*4+q*1.7+z); u=q*math.pi/14; c.line_to(r*math.cos(u),r*math.sin(u))
    c.close_path(); c.set_line_join(1); c.set_source(rad(-14,-16,4,0,0,52,(0,mix(col,(1,1,1),.55)+(a,)),(1,mix(col,(.1,.1,.25),.25)+(a,)))); c.fill_preserve(); c.set_source_rgba(*INK,a); c.set_line_width(6); c.stroke()
    for e in(-1,1): u=lerp(.6,-1.,arms)+.35*math.sin(t*8+e+z); line(c,[(e*42,6),(e*(42+28*math.cos(u)),6+28*math.sin(u))],9,INK+(a,)); disc(c,e*14,-4,9,(1,1,1,a),4); disc(c,e*14+2,-3,4.5,INK+(a,))
    c.new_path(); c.arc(0,9,10,.1*math.pi,.9*math.pi) if mood=='happy' else c.arc(0,20,9,1.1*math.pi,1.9*math.pi); c.set_source_rgba(*INK,a); c.set_line_width(5); c.set_line_cap(1); c.stroke(); c.restore()
def brain(c,x,y,s,t,mood='happy',heat=0.,arms=0.,talk=0.,look=(0,0),cool=0.,alarm=0.):
    base=mix((1,.62,.72),(1,.34,.26),heat); q=1+.02*math.sin(t*3)+.03*alarm*math.sin(t*26); c.save(); c.translate(x,y+5*math.sin(t*2)); c.rotate(.05*math.sin(t*1.7)); c.scale(s*q,s/q); c.set_line_join(1)
    for e in(-1,1):
        u=lerp(.7,-1.05,arms)+.25*math.sin(t*(8 if arms>.5 else 2)+e); line(c,[(e*128,40),(e*(128+58*math.cos(u)),40+58*math.sin(u))],17,INK); disc(c,e*(128+58*math.cos(u)),40+58*math.sin(u),14,INK); line(c,[(e*42,112),(e*48,168),(e*72,170)],17,INK)
    B=[(-92,-30,62),(-48,-84,60),(20,-98,58),(82,-58,60),(112,4,54),(78,62,58),(8,76,62),(-64,60,60),(-112,18,52),(0,-10,96)]
    for X,Y,r in B: disc(c,X,Y,r+9,INK)
    g=rad(-46,-70,10,0,0,185,(0,mix(base,(1,1,1),.5)),(.5,base),(1,mix(base,(.45,.05,.25),.42)))
    for X,Y,r in B: c.new_path(); c.arc(X,Y,r,0,7); c.set_source(g); c.fill()
    d=mix(base,(.5,.08,.28),.45); c.set_source_rgb(*d); c.set_line_width(9); c.set_line_cap(1)
    for P in(((4,-150),(-14,-118),(16,-92),(0,-62)),((-120,-46),(-92,-62),(-84,-24),(-116,-8)),((-70,-120),(-44,-104),(-74,-84),(-52,-62)),((60,-116),(44,-92),(76,-84),(60,-58)),((126,-34),(100,-30),(108,2),(134,10))): c.move_to(*P[0]); c.curve_to(*P[1],*P[2],*P[3]); c.stroke()
    lx,ly=look
    for e in(-1,1):
        if cool>.5: continue
        X,Y=e*40+lx*10,2+ly*8
        if mood=='sleep' or (t%2.9<.12 and mood!='wow'): line(c,[(X-14,Y),(X+14,Y)],9,INK)
        else: disc(c,X,Y,24,(1,1,1),7); disc(c,X+lx*7,Y+ly*7,12.5,INK); disc(c,X+lx*7+4,Y+ly*7-5,4.4,(1,1,1))
        disc(c,e*78,36,14,(1,.35,.45,.5))
    if cool>.5: [ (rrect(c,e*46-37,-22,74,46,16),c.set_source(lin(0,-22,0,24,(0,(.12,.13,.2)),(1,(.3,.42,.62)))),c.fill_preserve(),st(c,8)) for e in(-1,1)]; line(c,[(-10,-6),(10,-6)],9,INK); [line(c,[(e*46-20,-8),(e*46-6,-8)],6,(1,1,1,.8)) for e in(-1,1)]
    if mood in('wow',) or talk>.2: c.save(); c.translate(lx*8,52); c.scale(1,.9+talk*.5); disc(c,0,0,16,(.4,.05,.1),7); c.restore()
    elif mood=='sleep' or mood=='sad': c.new_path(); c.arc(lx*8,62,15,1.15*math.pi,1.85*math.pi); st(c,8)
    else: c.new_path(); c.arc(lx*8,36,23,.12*math.pi,.88*math.pi); st(c,9)
    if heat>.4: [droplet(c,e*(120+10*math.sin(t*3+e)),-96+((t*70+e*40)%90),1.9,.9) for e in(-1,1)]
    c.restore()
def cat(c,x,y,s,t,eyes='open',purr=0.,mouth=0.,look=(0,0),col=(1,.66,.28),tail=1.,tilt=0.,scared=0.,glass=0.):
    """sitting cat, y = floor. purr makes it hum"""
    j=2.6*purr*math.sin(t*76); c.save(); c.translate(x+j,y); c.scale(s,s); c.set_line_join(1); c.set_line_cap(1); dk=mix(col,(.55,.2,.05),.5); lt=mix(col,(1,1,.95),.78)
    c.save(); c.scale(1,.18); c.set_source(rad(0,0,30,0,0,210,(0,(0,0,0,.45)),(1,(0,0,0,0)))); c.arc(0,0,210,0,7); c.fill(); c.restore()
    w=.35*math.sin(t*(2.2+5*scared))*tail; P=[(120,-30),(215,-20),(250+40*w,-110),(205+80*w,-190)]
    for W_2,cc in((62,INK),(42,col)): c.new_path(); c.move_to(*P[0]); c.curve_to(*P[1],*P[2],*P[3]); c.set_source_rgb(*cc); c.set_line_width(W_2); c.stroke()
    disc(c,P[3][0],P[3][1],19,lt)
    c.new_path(); c.move_to(-60,-290); c.curve_to(-150,-200,-168,-20,-120,0); c.line_to(120,0); c.curve_to(168,-20,150,-200,60,-290); c.close_path(); c.set_source(lin(-150,-280,150,0,(0,mix(col,(1,1,.8),.25)),(1,mix(col,(.6,.2,.05),.35)))); c.fill_preserve(); st(c,12)
    c.save(); c.translate(0,-120); c.scale(.72,1.); c.new_path(); c.arc(0,0,96,0,7); c.restore(); c.set_source_rgb(*lt); c.fill()
    for e in(-1,1): 
        for q in(-190,-150,-110): line(c,[(e*140,q+14),(e*100,q+4)],13,dk)
        c.save(); c.translate(e*48,-14); c.scale(1.35,.72); c.new_path(); c.arc(0,0,36,0,7); c.restore(); c.set_source_rgb(*lt); c.fill_preserve(); st(c,10); [line(c,[(e*48+q,-20),(e*48+q,-4)],6,INK) for q in(-14,14)]
    c.save(); c.translate(0,-350); c.rotate(math.radians(tilt+2*math.sin(t*1.6)))
    for e in(-1,1):
        c.new_path(); c.move_to(e*122,-34); c.curve_to(e*134,-110,e*128,-150,e*(116+26*scared),-172+40*scared); c.curve_to(e*82,-150,e*50,-122,e*34,-108); c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); st(c,12); c.new_path(); c.move_to(e*106,-60); c.line_to(e*(108+18*scared),-138+32*scared); c.line_to(e*60,-104); c.close_path(); c.set_source_rgb(1,.72,.72); c.fill()
    c.save(); c.scale(1.12,.95); c.new_path(); c.arc(0,0,130,0,7); c.restore(); c.set_source(rad(-50,-56,10,0,0,150,(0,mix(col,(1,1,.85),.42)),(.6,col),(1,mix(col,(.6,.2,.05),.35)))); c.fill_preserve(); st(c,12)
    [line(c,[(q,-118),(q*.8,-74)],14,dk) for q in(-32,0,32)]; [line(c,[(e*142,q),(e*104,q+4)],12,dk) for e in(-1,1) for q in(-8,24)]
    c.save(); c.translate(0,46); c.scale(1.25,.9); c.new_path(); c.arc(0,0,54,0,7); c.restore(); c.set_source_rgb(*lt); c.fill()
    lx,ly=look
    for e in(-1,1):
        X=e*56
        if eyes=='shut': c.new_path(); c.arc(X,-2,24,1.1*math.pi,1.9*math.pi) if purr else c.arc(X,-18,24,.1*math.pi,.9*math.pi); st(c,10)
        else: disc(c,X,-10,30,(.72,.92,.35),9); c.save(); c.translate(X+lx*10,-10+ly*8); c.scale(.55 if not scared else .95,1); disc(c,0,0,21,INK); c.restore(); disc(c,X+lx*10+6,-19+ly*8,6.5,(1,1,1))
        [line(c,[(e*58,38+q*12),(e*150,26+q*22)],5,(1,1,1)) for q in(0,1)]; disc(c,e*92,36,16,(1,.42,.38,.45))
    c.new_path(); c.move_to(-15,20); c.line_to(15,20); c.line_to(0,38); c.close_path(); c.set_source_rgb(1,.45,.5); c.fill_preserve(); st(c,7)
    if mouth>.15: c.save(); c.translate(0,64); c.scale(1,.5+mouth); disc(c,0,0,20,(.45,.06,.1),8); c.restore()
    elif scared>.35: c.new_path(); c.move_to(-30,66); c.curve_to(-16,50,-10,50,0,60); c.curve_to(10,70,18,70,30,56); st(c,8)
    else: [(c.new_path(),c.arc(e*17,42,17,.05*math.pi,.95*math.pi),st(c,8)) for e in(-1,1)]
    c.restore(); c.restore()
def eye(c,x,y,s,t,lid=0.,look=(0,0),dry=0.,tear=1.,brow=0.):
    """one giant cartoon eye. lid 0 open .. 1 shut"""
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_join(1); A=lambda k:(c.new_path(),c.move_to(-400,10),c.curve_to(-220,-270*k,220,-270*k,400,10))
    A(1); c.curve_to(220,250,-220,250,-400,10); c.close_path(); P=c.copy_path(); c.set_source(rad(0,-20,40,0,0,420,(0,(1,1,1)),(.7,mix((.97,.98,1),(1,.88,.82),dry)),(1,mix((.76,.84,.96),(1,.62,.56),dry)))); c.fill(); c.save(); c.append_path(P); c.clip()
    if dry>.05:
        r=random.Random(4)
        for q in range(12): u=q*math.pi/6+.2; p=[(400*math.cos(u)*k+r.uniform(-14,14),230*math.sin(u)*k+r.uniform(-12,12)) for k in(1,.86,.74,.62)]; line(c,p,7,(.93,.25,.22,.75*dry))
    X,Y=look[0]*90,look[1]*50; disc(c,X,Y,152,INK); c.new_path(); c.arc(X,Y,140,0,7); c.set_source(rad(X,Y,30,X,Y,140,(0,(.62,.95,1)),(.55,(.16,.66,.88)),(1,(.04,.32,.62)))); c.fill()
    for q in range(28): u=q*math.pi/14; line(c,[(X+72*math.cos(u),Y+72*math.sin(u)),(X+126*math.cos(u+.05),Y+126*math.sin(u+.05))],5,(.85,1,1,.35))
    disc(c,X,Y,64+5*math.sin(t*1.4),INK); disc(c,X-48,Y-54,34,(1,1,1,.95*(1-.55*dry))); disc(c,X+44,Y+48,15,(1,1,1,.7*(1-.6*dry)))
    if tear>.02: 
        c.set_source_rgba(.55,.86,1,.26*tear); c.paint(); c.save(); c.translate(0,20*0); [ (c.new_path(),c.move_to(-420,140+q*26+5*math.sin(t*2+q)),c.curve_to(-140,196+q*20,140,196+q*20,420,140+q*26),c.set_source_rgba(1,1,1,.55*tear),c.set_line_width(9-3*q),c.stroke()) for q in(0,1)]; c.restore()
    c.set_source(lin(0,-230,0,-60,(0,(.2,.2,.45,.42)),(1,(.2,.2,.45,0)))); c.paint()
    if lid>0: y1=lerp(-280,250,lid); c.new_path(); c.rectangle(-460,-400,920,400+y1-60*math.sin(math.pi*lid)*0); c.set_source(lin(0,-250,0,250,(0,(1,.93,.86)),(1,(.95,.80,.72)))); c.fill(); c.new_path(); c.move_to(-440,y1); c.curve_to(-160,y1+46*(1-lid)+20,160,y1+46*(1-lid)+20,440,y1); c.set_source(lin(0,-250,0,250,(0,(1,.93,.86)),(1,(.95,.80,.72)))); c.fill_preserve(); st(c,13)
    c.restore(); c.append_path(P); st(c,20)
    for q in range(7): # lashes ride on the lid
        v=lerp(.14,.86,q/6); w=1-v; K=-270 if lid<.5 else 250; B=lambda p0,p1,p2,p3:w**3*p0+3*w*w*v*p1+3*w*v*v*p2+v**3*p3; X_=B(-400,-220,220,400); Y_=B(10,K,K,10); n_=math.hypot(X_*.55,Y_)+1; line(c,[(X_,Y_),(X_+70*X_*.55/n_*1.1,Y_+70*Y_/n_)],17,INK)
    c.restore()
def room_bg(t,cm,k=1.): import sets as _s; return _s
