"""Raisin dance show: theatre, glass of water (still or fizzy), raisin with bubbles, inside the water."""
from shots import *
def theatre():
    b=props.macro([(.20,.55,.62),(.06,.20,.34),(.45,.85,.85),(.25,.6,.75),(.9,.75,.45),(.15,.4,.6)],51); b=cv2.addWeighted(b,.7,np.full_like(b,(90,52,18)),.3,0); l=L2(); c=l.c; r=random.Random(3)
    c.set_source(lin(0,850,0,1215,(0,hx('c47a44')),(1,hx('6d3a28')))); c.rectangle(-240,850,2400,400); c.fill(); [line(c,[(960+(x-960)*.8,856),(960+(x-960)*1.35,1215)],4,(.3,.12,.08,.45)) for x in range(-500,2500,150)]; line(c,[(-240,850),(2160,850)],11,INK)
    def drape(x0,x1,d):
        n=6; w=(x1-x0)/n
        for q in range(n):
            X=x0+q*w; c.new_path(); c.move_to(X,-140); c.line_to(X+w,-140); c.curve_to(X+w+d*30,300,X+w,600,X+w*.9,900+12*(q%2)); c.curve_to(X+w*.6,925,X+w*.3,925,X,900); c.curve_to(X+d*10,600,X+d*30,300,X,-140); c.close_path(); c.set_source(lin(X,0,X+w,0,(0,hx('8f1c34')),(.45,hx('e8475a')),(1,hx('8a1830')))); c.fill_preserve(); st(c,7)
    drape(-240,170,1); drape(1750,2160,-1)
    for q in range(8):
        X=-240+q*300; c.new_path(); c.move_to(X,-140); c.line_to(X,60); c.curve_to(X+40,190,X+260,190,X+300,60); c.line_to(X+300,-140); c.close_path(); c.set_source(lin(0,-60,0,180,(0,hx('a8203a')),(1,hx('ee5563')))); c.fill_preserve(); st(c,10); c.new_path(); c.move_to(X,60); c.curve_to(X+40,190,X+260,190,X+300,60); c.set_source_rgb(1,.80,.30); c.set_line_width(14); c.stroke()
    return sets.comp(b,l)
THE=theatre()
def bulbs(c,t):
    for q in range(16): on=.55+.45*math.sin(t*5+q*math.pi); x=40+q*123; disc(c,x,1046,40,(1,.85,.4,.25*on)); disc(c,x,1046,17,mix3((.8,.5,.2),(1,.95,.65),on),6)
def table_(c): c.set_source(lin(0,880,0,1215,(0,hx('dba066')),(1,hx('8a5530')))); c.rectangle(-300,890,2700,500); c.fill(); line(c,[(-300,890),(2400,890)],12,INK); line(c,[(-300,904),(2400,904)],7,(1,.86,.62))
def stand(c,x,y,col='ffcf4a'): rrect(c,x-188,y,376,100,22); q=hx(col); c.set_source(lin(0,y,0,y+110,(0,mix3(q,WHT,.35)),(1,mix3(q,(.5,.2,.1),.35)))); c.fill_preserve(); st(c,12); [star5_(c,x-130+z*130,y+56,24) for z in range(3)]
def star5_(c,x,y,r,col=(1,1,1),rot=0.,out=0): poly(c,[(x+(r if q%2==0 else r*.45)*math.sin(rot+q*math.pi/5),y-(r if q%2==0 else r*.45)*math.cos(rot+q*math.pi/5)) for q in range(10)],col,out)
def raisin(c,x,y,s,t,z=0,bub=0.,look=(0,0),mood='happy',rot=0.,mouth=0.,acc=True):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); r=random.Random(z+5); col=((.50,.24,.34),(.40,.24,.46),(.55,.30,.26),(.42,.20,.30))[z%4]; pts=[]
    for q in range(22): u=q*math.pi/11; R=1+.075*(1 if q%2 else -1)+r.uniform(-.03,.03); pts.append((82*R*math.cos(u),64*R*math.sin(u)))
    c.new_path(); m=[((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(pts,pts[1:]+pts[:1])]; c.move_to(*m[-1])
    for p_,q in zip(pts,m): c.curve_to(*p_,*p_,*q)
    c.close_path(); c.set_source(rad(-28,-26,6,0,0,96,(0,mix3(col,WHT,.42)),(.55,col),(1,mix3(col,(.08,0,.08),.45)))); c.fill_preserve(); st(c,10)
    for X,Y,w,h in((-52,-24,26,9),(44,-34,30,-9),(-50,30,24,-10),(52,26,26,10),(0,44,34,7),(-6,-48,30,6)): c.new_path(); c.move_to(X-w/2,Y); c.curve_to(X-w*.2,Y-h,X+w*.2,Y+h,X+w/2,Y); c.set_line_cap(1); c.set_source_rgba(.16,.05,.10,.75); c.set_line_width(6); c.stroke()
    lx,ly=look
    for e in(-1,1):
        X=e*23+lx*6
        if mood=='bored' or t*1.05%2.8<.12: line(c,[(X-10,-6),(X+10,-6)],7,INK)
        else: disc(c,X,-6+ly*4,16,WHT,5); disc(c,X+lx*5,-5+ly*7,8.5,INK); disc(c,X+lx*5+3,-8+ly*7,2.8,WHT)
        disc(c,e*46,10,9,(1,.5,.55,.55))
    if mouth>.12 or mood=='wow': oval(c,lx*6,24,11,8+10*max(mouth,.4),(.35,.04,.08),5)
    elif mood=='bored': line(c,[(-11,24),(11,24)],7,INK)
    else: c.new_path(); c.arc(lx*6,14,15,.12*math.pi,.88*math.pi); st(c,7)
    if acc:
        if z%2==0: [disc(c,44+15*math.cos(q*1.257),-58+15*math.sin(q*1.257),11,(1,.55,.78),4) for q in range(5)]; disc(c,44,-58,8,(1,.88,.3),3)
        else: [poly(c,[(0,58),(e*36,42),(e*36,76)],(.35,.7,1),6) for e in(-1,1)]; disc(c,0,58,10,(.35,.7,1),5)
    r=random.Random(z+9)
    for q in range(15):
        u=q*.419+r.uniform(-.1,.1); k=cl(bub*15-q*.9 if 0 else (bub*1.35-(q*7%15)/15)*3)
        if k<=0: continue
        R=(13+r.uniform(-4,9))*k; X,Y=(84+R*.4)*math.cos(u),(66+R*.4)*math.sin(u); disc(c,X,Y,R,(.80,.96,1,.55)); c.new_path(); c.arc(X,Y,R,0,7); c.set_source_rgb(1,1,1); c.set_line_width(4.5); c.stroke(); disc(c,X-R*.35,Y-R*.35,R*.22,WHT)
    c.restore()
def cyc(t,ph=0.,T=4.4):
    """height 0..1 and bubbles 0..1 of a dancing raisin"""
    p=(t/T+ph)%1
    if p<.20: return 0.,.15+.85*p/.20
    if p<.52: return sm(.20,.52,p),1.
    if p<.64: return 1.-.02*math.sin(p*200),1-(p-.52)/.12*.95
    return 1-sm(.64,.92,p),.05
GW,GH=170,600
def glass_(c,x,y,s,t,fizz=1,rs=(),foam=True,acc=True,fn=None):
    """x middle, y bottom. rs = [(kind, height 0..1) or (kind,height,bubbles,mood)]; fn(c,pos) draws more in glass space"""
    c.save(); c.translate(x,y); c.scale(s,s); shade(c,0,0,260,.45); W2=lambda h:GW+34*h; top=-GH; wl=-GH*.84
    shp=lambda h0,h1:(c.new_path(),c.move_to(-W2(h1),-GH*h1),c.line_to(-W2(h0),-GH*h0-14),c.curve_to(-W2(h0)+4,-GH*h0+0,-60,0-GH*h0,0,-GH*h0),c.curve_to(60,-GH*h0,W2(h0)-4,-GH*h0,W2(h0),-GH*h0-14),c.line_to(W2(h1),-GH*h1),c.close_path())
    shp(0,1); c.set_source_rgba(1,1,1,.20); c.fill(); shp(.03,.84); c.set_source(lin(0,wl,0,0,(0,(.62,.90,1,.88)),(1,(.22,.58,.90,.92)))); c.fill(); oval(c,0,wl,W2(.84),20,(.82,.97,1,.95))
    r=random.Random(7)
    if fizz:
        c.save(); shp(.03,.84); c.clip()
        for q in range(46): p=(t*r.uniform(.28,.55)+r.random())%1; X=r.uniform(-165,165)+6*math.sin(t*4+q); R=r.uniform(4,10)*(.6+.6*p); disc(c,X,lerp(-22,wl,p),R,(1,1,1,.40)); c.new_path(); c.arc(X,lerp(-22,wl,p),R,0,7); c.set_source_rgba(1,1,1,.85); c.set_line_width(2.6); c.stroke()
        c.restore()
        if foam: [disc(c,-178+q*24,wl-2+3*math.sin(t*6+q*2),11+4*math.sin(q*1.9),(1,1,1,.85)) for q in range(16)]
    for q,z in enumerate(rs):
        k,h=z[0],z[1]; b=z[2] if len(z)>2 else (.9 if h>.1 else .3); md=z[3] if len(z)>3 else 'happy'; n=len(rs); X=(0 if n==1 else -105+210*q/(n-1)) + (8*math.sin(t*3+q) if .05<h<.98 else 0); sz=1.0 if n==1 else .70 if n==2 else .52; raisin(c,X,lerp(-66*sz-12,wl+30*sz,h) if h<=1 else wl-(h-1)*900,sz,t+q,k,b if fizz else 0,(0,-.2),md,.25*math.sin(t*2.6+q) if .05<h<.98 else 0,acc=acc)
    if fn: fn(c)
    shp(0,1); c.set_line_join(1); c.set_source_rgba(*INK,1); c.set_line_width(13); c.stroke(); line(c,[(-W2(.9)+30,-GH*.9),(-W2(.25)+30,-GH*.25)],15,(1,1,1,.65)); line(c,[(-W2(.18)+30,-GH*.18),(-W2(.13)+30,-GH*.13)],15,(1,1,1,.65)); oval(c,0,-GH,W2(1),16,(1,1,1,.25)); c.save(); c.translate(0,-GH); c.scale(1,16/W2(1)); c.new_path(); c.arc(0,0,W2(1),0,7); c.restore(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.restore()
def under(): b=props.macro([(.30,.72,.95),(.05,.22,.58),(.55,.9,1),(.35,.75,1),(.2,.5,.9),(.7,.95,1)],52); return b
UND=under()
def rising(c,t,n=26,sd=3,x0=-100,x1=2020,k=1.):
    r=random.Random(sd)
    for q in range(n): p=(t*r.uniform(.12,.3)+r.random())%1; X=r.uniform(x0,x1)+20*math.sin(t*2+q); Y=lerp(1150,-60,p); R=r.uniform(8,34)*k; disc(c,X,Y,R,(1,1,1,.18)); c.new_path(); c.arc(X,Y,R,0,7); c.set_source_rgba(1,1,1,.8); c.set_line_width(4); c.stroke(); disc(c,X-R*.35,Y-R*.35,R*.2,(1,1,1,.9))
def balloon(c,x,y,s,t,col,tx,ty): line(c,[(x,y+70*s),((x+tx)/2+10*math.sin(t*2),(y+ty)/2),(tx,ty)],7,INK); oval(c,x,y,56*s,70*s,rad(x-18*s,y-26*s,4,x,y,80*s,(0,mix3(col,WHT,.7)),(1,col)),9); poly(c,[(x-11*s,y+82*s),(x+11*s,y+82*s),(x,y+66*s)],col,6)
