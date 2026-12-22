"""Vertical short: Why is the sunset orange? Run with CCK_V=1"""
import os; os.environ['CCK_V']='1'
import ep; from ep import *; import day_night as D
L=[('cap',"Why is the sunset orange?"),('pip',"Sunlight looks white, but it hides every colour of the rainbow!"),('cap',"At midday, light takes a short trip through the air. Blue light bounces everywhere, so the sky looks blue."),('pip',"But in the evening, light has to travel a much longer way."),('cap',"So the blue bounces away before it reaches us. Only orange and red are left!"),('pip',"Look for it tonight!")]
ep.load('why_is_the_sunset_orange_v5',L,lead=.35,gap=.4,tail=1.6); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
RB=[hx(q)[:3] for q in('ff4d4d','ff9a3d','ffe14d','5fd86a','4da6ff','4b5bff','a25bff')]
def big(c,s1,s2,y,col=(1,.72,.2),k=1): text(c,s1,540,y,92,(1,1,1),1,.18,scale=k); text(c,s2,540,y+118,122,col,1,.18,scale=k)
def s0(t,i):
    cm=cam(t,0,cut(1),(990,560,1.12),(1010,555,1.0),.10); mo,ta=moth(i,t,'cap'); f=D.garden(t,i,cm,.25,590+20*t,dict(x=850,y=925,k=.80,t=t,arms=poses(t,[(-1,'rest'),(.15,'pointup')]),mouth=mo,talk=ta,look=(.9,-.3)),dict(x=1190,y=500,k=.95,t=t,look=(.4,-.1),shadow=930)); c=LA.clear(); big(c,'Why is the sunset','ORANGE?',300,k=.94+.06*back(cl((t+.2)/.4))); return over(f,LA.arr())
def s1(t,i):
    a,b=cut(1),cut(2); cm=cam(t,a,b,(960,540,1.0),(960,540,1.08)); f=cv2.add(plate(D.SPACE,cm,.1),plate(D.STF,cm,.15)); hd=W_(1,'HIDES')-.1; k=sm(hd,hd+.7,t); mo,ta=moth(i,t,'pip'); px,py=430,760
    s=Layer(W//2,H//2); c=s.c; c.scale(.5,.5); w=sm(a,a+.4,t); c.new_path(); c.move_to(-40,560); c.line_to(-40,640); c.line_to(lerp(-40,px,w),lerp(600,py+22,w)); c.line_to(lerp(-40,px,w),lerp(600,py-22,w)); c.close_path(); c.set_source_rgba(1,1,.95,.95); c.fill()
    for q,col in enumerate(RB):
        y0=lambda u:lerp(py-24,300,1)+u*150; e=.02+k; X=lerp(px,1140,min(1,e)); u0,u1=q/7,(q+1)/7; ya=lambda u,x:lerp(lerp(py-26,py+26,u),lerp(430,1290,u),(x-px)/(1140-px)); c.new_path(); c.move_to(px,ya(u0,px)); c.line_to(X,ya(u0,X)); c.line_to(X,ya(u1,X)+1); c.line_to(px,ya(u1,px)); c.close_path(); c.set_source_rgba(*col,.93*min(1,k*3)); c.fill()
    m=cv2.resize(s.arr()[...,:3].copy(),(W,H)); f=cv2.add(f,cv2.GaussianBlur(cv2.resize(m,(W//4,H//4)),(0,0),7).repeat(4,0).repeat(4,1)//2); f=cv2.max(f,m); f=glow(f,-10,590,420,(150,225,255),1.)
    c=LA.clear(); c.new_path(); c.move_to(px,py-190); c.line_to(px+190,py+140); c.line_to(px-190,py+140); c.close_path(); c.set_line_join(1); c.set_source(lin(px-150,py-150,px+150,py+140,(0,(.85,.97,1,.62)),(.5,(.6,.85,1,.30)),(1,(.9,.98,1,.55)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke_preserve(); c.set_source_rgba(1,1,1,.8); c.set_line_width(5); c.stroke(); pip(c,300,1130,1.75,t,mo,(.7,-.8),ta,helmet=True); big(c,'White light hides','EVERY COLOUR',190,(1,.86,.25),pop(t,hd)) 
    return over(f,LA.arr())
EX,EY,ER,AT=540,2130,900,245
def gy(x): return EY-math.sqrt(ER*ER-(x-EX)**2)
def planet(t,noon,i,reach):
    """light path through the air; geometry is honest: low sun = long path"""
    f=cv2.resize(cv2.addWeighted(NOON,noon,EVE,1-noon,0),(W,H)); f=cv2.add(f,cv2.multiply(STV,1-.6*noon)); yy=EY-ER
    c=LA.clear(); g=rad(EX,EY,ER,EX,EY,ER+AT,(0,(.62,.86,1,.95) if noon>.5 else (1,.62,.36,.9)),(.55,(.35,.66,1,.62) if noon>.5 else (.86,.42,.56,.6)),(1,(.25,.5,1,.10))); c.new_path(); c.arc(EX,EY,ER+AT,0,7); c.set_source(g); c.fill(); c.new_path(); c.arc(EX,EY,ER+AT,0,7); c.set_source_rgba(1,1,1,.55); c.set_line_width(5); c.set_dash([16,16]); c.stroke(); c.set_dash([]); return over(f,LA.arr())
def grad(a,b): l=Layer(W//4,H//4); l.c.set_source(lin(0,0,0,H//4,(0,a),(1,b))); l.c.paint(); return l.arr()[...,:3].copy()
NOON,EVE=grad(hx('0b1546'),hx('2f6fd6')),grad(hx('0d0c38'),hx('5a2f7a')); _s=Layer(); _r=random.Random(3); [disc(_s.c,_r.uniform(0,W),_r.uniform(0,1100),_r.uniform(1,3.6),(1,1,1,_r.uniform(.4,1))) for _ in range(160)]; STV=_s.arr()[...,:3].copy()
def earth_front(f,t,i,look,mo,ta,arm,noon,x=700):
    g=D.globe(12-t*.6,-32,sun=(-.1,.75,.65) if noon else (-.97,.15,.15),N=1400,night=.32,city=0 if noon else .8,atm=1); f=place_globe(f,g,EX,EY,ER); mp,tp=moth(i,t,'pip'); return fdraw(f,lambda c:(boy(c,x,gy(x)+10,.43,t,arm,mo,look,talk=ta*.6,shadow=.4),pip(c,x+(190 if noon else 60),gy(x)-(215 if noon else 385),.8,t,mp,(-.8,-.3) if not tp else (-.3,0),tp)),rim=((1,.95,.8),0,5) if noon else ((.3,.6,1),6,1))
def fdraw(f,fn,**k): c=LA.clear(); fn(c); return over(f,LA.arr(),**k)
def rays(f,t,sx,sy,tx,ty,entry,t0,n=30,seed=1,rate=.55,blue=True,keep_all=False):
    """photons fly along the ray; in the air, blue ones bounce off sideways"""
    c=LB.clear(); r=random.Random(seed); d=math.hypot(tx-sx,ty-sy); ux,uy=(tx-sx)/d,(ty-sy)/d; p0=sm(t0,t0+.5,t); line(c,[(sx,sy),(lerp(sx,tx,p0),lerp(sy,ty,p0))],64,(1,.95,.7,.16)); line(c,[(sx,sy),(lerp(sx,tx,p0),lerp(sy,ty,p0))],26,(1,.97,.8,.26))
    for q in range(n):
        ph=r.random(); off=r.uniform(-26,26); isb=q%2==0; bang=r.choice((-1,1))*r.uniform(.6,2.2); at=r.uniform(.02,.75); p=(t*rate+ph)%1; 
        if t-p/rate<t0-.1: continue
        s=p*d*1.0; hit=entry+at*(d-entry)
        if isb and blue:
            if s<hit: x,y=sx+ux*s-uy*off,sy+uy*s+ux*off; al=1
            else: e=s-hit; an=math.atan2(uy,ux)+bang; x,y=sx+ux*hit-uy*off+math.cos(an)*e,sy+uy*hit+ux*off+math.sin(an)*e; al=1-sm(180,480,e)
            col=(.35,.65,1)
        else: x,y=sx+ux*s-uy*off,sy+uy*s+ux*off; al=1; col=(1,.55,.18) if q%4==1 else (1,.33,.22)
        disc(c,x,y,30,col+(.28*al,)); disc(c,x,y,13,mix3(col,(1,1,1),.25)+(al,))
    return over(f,LB.arr())
mix3=lambda a,b,k:tuple(lerp(p,q,k) for p,q in zip(a,b))
def sunface(f,x,y,r,col=(120,215,255)): f=glow(f,x,y,r*4.2,col,.8); c=LA.clear(); D.sunny(c,x,y,r,1.0+0*r); return over(f,LA.arr())
TOP=EY-ER
def s2(t,i):
    a,b=cut(2),cut(3); f=planet(t,1,i,0); f=sunface(f,400,500,100); f=rays(f,t,400,610,400,gy(400)+6,TOP-AT-610,a+.2,40); bl=W_(2,'BLUE')-.1; mo,ta=moth(i,t,'cap'); f=earth_front(f,t,i,(0,-.8),mo,ta,poses(t,[(0,'rest'),(a+.4,'pointup'),(bl,'open')]),True); c=LA.clear(); x=130; k=pop(t,W_(2,'SHORT')-.1)
    if k>0: line(c,[(x,TOP-AT+60),(x,gy(130)+6)],20,INK); line(c,[(x,TOP-AT+60),(x,gy(130)+6)],9,(1,.86,.25)); [line(c,[(x-28,y),(x+28,y)],20,INK) or line(c,[(x-28,y),(x+28,y)],9,(1,.86,.25)) for y in(TOP-AT+60,gy(130)+6)]; text(c,'short',x,TOP-AT,70,(1,.86,.25),1,.2,scale=k)
    if t<bl: big(c,'MIDDAY','short trip',150,(1,.86,.25),pop(t,a+.05))
    else: big(c,'BLUE LIGHT','bounces everywhere',150,(.45,.75,1),pop(t,bl)) if 0 else (text(c,'BLUE LIGHT',540,160,124,(.45,.78,1),1,.18,scale=pop(t,bl)),text(c,'bounces everywhere',540,275,80,(1,1,1),1,.18,scale=pop(t,bl+.15)))
    return over(f,LA.arr())
def evening(t,i,a,arm,mo,ta,only=0.):
    f=planet(t,0,i,0); sy=1065; f=sunface(f,66,sy,88,(70,150,255)); f=rays(f,t,150,sy+8,800,gy(860)-165,20,a+.1,56,2,.34); return earth_front(f,t,i,(-.9,0),mo,ta,arm,False,870)
def s3(t,i):
    a,b=cut(3),cut(4); mo,ta=moth(i,t,'pip'); f=evening(t,i,a,poses(t,[(0,'rest'),(a+.6,'think')]),0,0); c=LA.clear(); lo=W_(3,'LONGER')-.1; k=sm(lo,lo+.6,t); text(c,'EVENING',540,160,124,(1,.62,.28),1,.18,scale=pop(t,a+.05)); text(c,'much longer way',540,280,84,(1,1,1),1,.18,scale=pop(t,lo)); y=925
    if k>0: x1=lerp(150,800,k); [line(c,[(150,y),(x1,y)],w,q) for w,q in((22,INK),(10,(1,.7,.25)))]; [[line(c,[(x,y-28),(x,y+28)],w,q) for w,q in((22,INK),(10,(1,.7,.25)))] for x in(150,x1)]
    return over(f,LA.arr())
def s4(t,i):
    a,b=cut(4),W_(4,'ONLY')-.2; mo,ta=moth(i,t,'cap'); f=evening(t,i,a-3,poses(t,[(0,'rest'),(a+.3,'shrug')]),mo,ta); c=LA.clear(); q=a+.2; text(c,'BLUE',540,160,140,(.45,.78,1),1,.18,scale=pop(t,q)); text(c,'bounces away',540,285,88,(1,1,1),1,.18,scale=pop(t,q+.3)); return over(f,LA.arr())
def s5(t,i):
    a,b=W_(4,'ONLY')-.2,cut(5); mo,ta=moth(i,t,'cap'); cm=cam(t,a,b,(1000,560,1.0),(1040,550,1.12)); o,r_=W_(4,'ORANGE')-.1,W_(4,'RED')-.1; f=D.garden(t,i,cm,.42,650,dict(x=850,y=925,k=.80,t=t,arms=poses(t,[(0,'open'),(o,'point'),(r_,'cheer')]),mouth=mo,talk=ta,look=(.6,-.1)),dict(x=1190,y=480,k=.95,t=t,look=(-.8,.1),shadow=930)); c=LA.clear(); text(c,'ORANGE',540,190,150,(1,.62,.2),1,.18,scale=pop(t,o)); text(c,'and RED',540,335,130,(1,.35,.3),1,.18,scale=pop(t,r_)); return over(f,LA.arr())
def s6(t,i):
    a=cut(5); cm=cam(t,a,TOTAL,(1100,530,1.2),(1010,558,1.02)); mo,ta=moth(i,t,'pip'); f=D.garden(t,i,cm,.55,665,dict(x=850,y=925,k=.80,t=t,arms=poses(t,[(0,'rest'),(a+.5,'wave')]),look=(.3,0)),dict(x=1190,y=480,k=1.05,t=t,mouth=mo,talk=ta,look=(0,0),shadow=930)); c=LA.clear(); big(c,'Look for it','TONIGHT!',230,(1,.72,.2),pop(t,a+.15)); return over(f,LA.arr())
P='pop'; SFX=[(P,.05,.3),('shim',W_(1,'HIDES')-.1,.18),(P,W_(2,'SHORT')-.1,.28),(P,W_(2,'BLUE')-.1,.28),(P,W_(3,'LONGER')-.1,.28),(P,W_(4,'ORANGE')-.1,.3),(P,W_(4,'RED')-.1,.3),('ding',cut(5)+.15,.22)]
if __name__=='__main__': ep.main([(0,s0),(cut(1),s1),(cut(2),s2),(cut(3),s3),(cut(4),s4),(W_(4,'ONLY')-.2,s5),(cut(5),s6)],SFX)
