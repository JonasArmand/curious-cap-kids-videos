"""LOOPS (see LOOPS.md). Main loop: where does the sun go every evening?
line | opens | closes
0  | MAIN: where does the sun go? |
1  | does it go to sleep? a clue: the Earth spins |
2  | why do we not feel it? | 3: it spins smoothly
4  | LONG: who eats breakfast when we go to bed? |
5-8 | what does the torch show? | day and night on the ball
8  | is the sun gone? | 9: MAIN: it shines on the other side of the world
10 | how do we get our sun back? | LONG: someone far away eats breakfast
11 | | we keep spinning: sunrise
12 | the quiz | 13
15 | the child's task |
"""
import sys,os,json,math,subprocess,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from toon import *; import ep,toon,sets; import soundfile as sf
L=[(('cap','pip')[k%2],x) for k,x in enumerate((
"Pip, look! The sun is going down. Where does it go every evening?",
"Does it go to sleep? Here is a clue. The Earth is spinning.",
"The Earth is spinning? I do not feel anything!",
"That is because it spins so smoothly. One full turn takes twenty four hours.",
"Twenty four hours. That is one whole day! But who eats breakfast when we go to bed?",
"Let us find out! This torch is the Sun, and this ball is the Earth.",
"I will put a tiny sticker on the ball. That is us!",
"When our sticker faces the light, it is day.",
"And when the ball turns away, the sticker is in the dark. That is night! But is the sun gone?",
"No! The sun is still shining. It is just shining on the other side of the world.",
"So right now, someone far away is eating breakfast! But how do we get our sun back?",
"We keep spinning! When the sticker turns back into the light, we get sunrise.",
"Quiz time! Does the Sun go around us, or does the Earth spin?",
"The Earth spins! You got it!",
"Three words to learn: rotate, sunrise, and sunset.",
"Tonight, look up at the moon, and wave to the other side of the world. Bye!"))]
ep.load('day_and_night_v6',L,lead=.35,gap=.7); S,E,CP,TOTAL=ep.S,ep.E,ep.CP,ep.TOTAL
v,sr=sf.read(f'{ep.WK}/day_and_night_v6.wav'); hop=sr//FPS; ENV=np.sqrt(np.convolve(v*v,np.ones(1400)/1400,'same')[::hop]); ENV=np.clip((ENV/np.percentile(ENV[ENV>.005],85)),0,1.15)
def env(i): return float(ENV[min(max(i,0),len(ENV)-1)])
def who(t):
    for k,(a,b) in enumerate(zip(S,E)):
        if a-.05<=t<=b+.05: return k,('cap','pip')[k%2]
    return -1,''
def W_(li,word,n=0):  # time a word is spoken
    m=[a for a,b,w,h in CP if S[li]-.01<=a<E[li] and w[h].strip('.,:!?')==word]; return m[n]
# ---- sets
GD=sets.garden(); GN=sets.garden(True); O=(1,.62,.4)
SKY1=sets.sky((0,hx('4a4a9c')),(.4,hx('c5648e')),(.62,hx('ff9466')),(.8,hx('ffd58a'))); SKY2=sets.sky((0,hx('1a1c55')),(.45,hx('5a3f86')),(.68,hx('c45f7c')),(.82,hx('f09a72')))
CL=sets.cloud_layer(((180,230,1.25,.9),(880,140,.95,.8),(1620,260,1.35,.9),(1250,420,.8,.7)),(1,.82,.72),(.62,.36,.55))
SKYN=sets.sky((0,hx('050824')),(.5,hx('16205c')),(.85,hx('3a4a94'))); SKYN=cv2.add(SKYN,sets.stars(420,3,760))
SPACE=sets.nebula(sets.sky((0,hx('050720')),(1,hx('0d1140'))),((300,250,800,(.35,.18,.6),.35),(1700,1000,900,(.08,.3,.6),.35),(1300,100,600,(.6,.2,.45),.2))); STF=sets.stars(700,8); STN=sets.stars(120,11)
ROOM=sets.room(); KIT=sets.room(True); TAB=sets.table(800); TABK=sets.table(800,('f7ead0','d9b98a'))
SKYQ=sets.sky((0,hx('2f6fd6')),(.6,hx('6db4f2')),(1,hx('a9daf8')))
_l=sets.L2(); _f=sets.ridge(_l.c,800,30,1.2,hx('7cc06a'),hx('3f8f55'),(1,1,.8,.5)); [sets.tree(_l.c,x,_f(x)+6,s_,(.16,.45,.28),(.5,.78,.38),random.Random(1)) for x,s_ in((-40,1.3),(1000,.9),(1130,1.2),(1960,1.5),(2090,1.1))]; _f=sets.ridge(_l.c,880,14,.3,hx('8fd16a'),hx('2f8a45'),(1,1,.8,.6)); HQ=_l.arr().copy(); CLQ=sets.cloud_layer(((80,700,1.2,.9),(1850,690,1.3,.9),(1000,740,1.1,.85),(420,170,.8,.8),(1520,130,.9,.8)),(1,1,1),(.72,.83,.96),5)
LA,LB=Layer(),Layer(); SMALL=lambda:np.zeros((270,480,3),np.uint8)
def cam(t,a,b,p0,p1,settle=.05):
    k=cl((t-a)/(b-a)); k=k*k*(3-2*k)*.6+k*.4; z=lerp(p0[2],p1[2],k)*(1+settle*math.exp(-5*(t-a))); return Cam(lerp(p0[0],p1[0],k)+7*math.sin(t*.9)+3*math.sin(t*2.1),lerp(p0[1],p1[1],k)+5*math.sin(t*1.1+1),z)
def moth(i,t,w): k,s=who(t); return (env(i),min(1,env(i)*1.3)) if s==w else (0.,0.)
def fireflies(f,cm,t,n=26,col=(120,235,255),seed=4,ymin=640,ymax=960):
    r=random.Random(seed); c=LB.clear()
    for _ in range(n):
        x=r.uniform(-100,2000)+60*math.sin(t*r.uniform(.3,.8)+r.random()*6); y=r.uniform(ymin,ymax)+30*math.sin(t*r.uniform(.5,1.1)+r.random()*6); a=max(0,math.sin(t*r.uniform(1.2,2.4)+r.random()*6)); px,py=cm.pt(x,y,1); R=r.uniform(9,16)*cm.z
        c.set_source(rad(px,py,0,px,py,R,(0,(1,1,.8,a)),(.2,(col[2]/255,col[1]/255,col[0]/255,a*.6)),(1,(1,.8,.3,0)))); c.arc(px,py,R,0,7); c.fill()
    return cv2.add(f,LB.arr()[...,:3])
def label(c,s,x,y,z,col,t,t0,t1=1e9): 
    k=pop(t,t0)*(1 if t<t1 else 0); text(c,s,x,y,z,col,1,.2,scale=k)
# ================= scenes =================
def garden(t,i,cm,dusk,sun_y,capa,pipa,extra=None):
    f=cv2.addWeighted(plate(SKY1,cm,.12),1-dusk,plate(SKY2,cm,.12),dusk,0); sx,sy=cm.pt(1420,sun_y,.2)
    f=glow(f,sx,sy,900,(60,130,255),.65*(1-.45*dusk)); f=glow(f,sx,sy,330,(120,205,255),.9); R=112*cm.m(.2)[0]; cv2.circle(f,(int(sx*16),int(sy*16)),int(R*16),(int(165-60*dusk),int(238-50*dusk),255),-1,cv2.LINE_AA,4)
    cl_=Cam(cm.cx-t*9,cm.cy,cm.z); tn=1-.35*dusk; f=over(f,plate(CL,cl_,.25,cv2.BORDER_CONSTANT),tint=(1,tn,tn))
    d=1-.38*dusk; f=over(f,plate(GD[0],cm,.45),tint=(d*1.05,d,d)); f=over(f,plate(GD[1],cm,.7),tint=(d*1.05,d,d)); f=over(f,plate(GD[2],cm,1.),tint=(d*1.05,d,d))
    c=LA.clear(); cm.ctx(c); boy(c,**capa,sh_dx=-60); pip(c,**pipa); f=over(f,LA.arr(),tint=(.93-.1*dusk,.93-.12*dusk,1-.08*dusk),rim=((.35,.68,1),-5*cm.z,1)); 
    if dusk>.35: f=fireflies(f,cm,t,18)
    return f
def s0(t,i):
    a,b=S[0]-.35,S[1]-.35; q=t-a; cm=cam(t,a,b,(900,560,1.04),(1080,560,1.22)); w=cl(q/1.15); x=lerp(150,690,w*(2-w)); mo,ta=moth(i,t,'cap'); wk=x/38 if w<.97 else None
    ar=poses(t,[(0,'rest'),(a+1.2,'point'),(W_(0,'WHERE')-.1,'shrug'),(b-.45,'rest')]); g=1 if t<W_(0,'WHERE') else .4
    if wk is not None: sw=26*math.sin(wk); ar=[[22+sw*.6,10+sw],[22-sw*.6,10-sw]]
    px=lerp(-300,1040,sm(.1,1.9,q)); py=460-330*math.sin(math.pi*sm(.1,1.9,q))**.8 if 0<sm(.1,1.9,q)<1 else 460
    return garden(t,i,cm,.28*sm(0,4,q),lerp(560,672,q/(b-a)),dict(x=x,y=925,k=.92,t=t,arms=ar,mouth=mo,talk=ta*.8,look=(.9 if g==1 else .75,-.1 if g==1 else -.3),walk=wk,tilt=3 if q>1.3 else 0),dict(x=px,y=py,k=1.15,t=t,look=(.9,.2) if t<W_(0,'WHERE') else (-.9,.2),shadow=930,rot=10*(1-sm(1.2,1.9,q))))
def s1(t,i):
    a,b=S[1]-.35,S[2]-.35; cm=cam(t,a,b,(1060,560,1.42),(1100,545,1.54)); mo,ta=moth(i,t,'pip')
    f=garden(t,i,cm,.32+.1*sm(a,b,t),690,dict(x=690,y=925,k=.92,t=t,arms=poses(t,[(0,'rest'),(W_(1,'EARTH'),'think')]),look=(.9,-.1)),dict(x=1045,y=540,k=1.25,t=t,mouth=mo,talk=ta,look=(.2,.1) if t<W_(1,'EARTH') else (.9,-.2),shadow=930))
    k=pop(t,W_(1,'EARTH')-.1,.5)
    if k>.02:
        x,y=cm.pt(1345,440); y+=8*math.sin(t*2); f=glow(f,x,y,330*k,(255,190,110),.55); f=place_globe(f,globe(40-(t-a)*150,18,sun=(-.75,.1,.65)),x,y,158*k,7)
        c=LA.clear(); s=(t-a)*2.6; c.set_line_width(12); c.set_line_cap(1)
        for q in(0,math.pi): c.save(); c.translate(x,y); c.rotate(-.12); c.scale(1.36*k,.42*k); c.new_path(); c.arc_negative(0,0,158,-s+q+.9 if False else 1.2-0*q,.2) if q==0 else None; c.restore()
        # orbiting motion arrow in front of the globe
        c.save(); c.translate(x,y); c.rotate(-.1); pts=[(200*k*math.cos(u),66*k*math.sin(u)) for u in np.linspace(2.75,.45,30)]; line(c,pts,22,INK); line(c,pts,12,(1,.84,.12)); (ex,ey),(qx,qy)=pts[-1],pts[-4]; an=math.atan2(ey-qy,ex-qx); c.translate(ex,ey); c.rotate(an); c.move_to(34,0); c.line_to(-10,-24); c.line_to(-10,24); c.close_path(); c.set_source_rgb(1,.84,.12); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); c.restore(); f=over(f,LA.arr())
    return f
def s2(t,i):
    a,b=S[2]-.35,S[3]-.35; cm=cam(t,a,b,(760,560,1.35),(730,520,1.62)); mo,ta=moth(i,t,'cap'); n=W_(2,'NOT')
    look=(.7,-.1) if t<n-.5 else ((-.6,.9) if t<n+.45 else (.6,.9) if t<n+.9 else (.2,-.3))
    return garden(t,i,cm,.5+.1*sm(a,b,t),700,dict(x=690,y=925,k=.92,t=t,arms=poses(t,[(0,'both'),(n+.55,'shrug')]),mouth=mo,talk=ta,look=look,tilt=6*math.sin((t-a)*3.4)*sm(a+.3,a+1,t)),dict(x=1075,y=560,k=1.1,t=t,look=(-.9,.0),shadow=930))
def s3(t,i):
    a,b=S[3]-.35,S[5]-.35; cm=cam(t,a,b,(930,540,1.02),(1010,540,1.12)); f=cv2.add(plate(SPACE,cm,.1),plate(STF,Cam(cm.cx+(t-a)*6,cm.cy,cm.z),.2)); f=cv2.add(f,plate(STN,cm,.5))
    x,y=cm.pt(-90,300,.3); f=glow(f,x,y,1000,(40,120,255),.75); f=glow(f,x,y,420,(130,215,255),1.2); cv2.circle(f,(int(x),int(y)),int(210*cm.z),(150,232,255),-1,cv2.LINE_AA)
    t0,t1=W_(3,'ONE')-.1,W_(4,'HOURS')+.35; p=sm(t0,t1,t)*.5+.5*cl((t-t0)/(t1-t0)); h=24*p; x,y=cm.pt(1210,500,.9); R=262*cm.z; f=glow(f,x-40,y,R*1.55,(255,150,60),.5); f=place_globe(f,globe(80-360*p-(min(t,t0)-a)*7-max(0,t-t1)*7,20,sun=(-.93,.1,.35),atm=1),x,y,R)
    c=LA.clear(); q=pop(t,t0-.3,.5)
    if q>0:
        Rr=R*1.24; c.new_path(); c.arc(x,y,Rr,0,7); c.set_source_rgba(1,1,1,.16*min(1,q)); c.set_line_width(16); c.stroke()
        for j in range(24): u=-math.pi/2+j*math.pi/12; on=h>=j; line(c,[(x+(Rr-13)*math.cos(u),y+(Rr-13)*math.sin(u)),(x+(Rr+13)*math.cos(u),y+(Rr+13)*math.sin(u))],5,(1,.84,.12,1.) if on else (1,1,1,.35*min(1,q)))
        c.new_path(); c.arc(x,y,Rr,-math.pi/2,-math.pi/2+2*math.pi*max(p,.0001)); c.set_source_rgb(1,.84,.12); c.set_line_width(12); c.set_line_cap(1); c.stroke(); u=-math.pi/2+2*math.pi*p; disc(c,x+Rr*math.cos(u),y+Rr*math.sin(u),17,(1,1,1),6)
        text(c,f'{int(round(h))}',1745,470,150,(1,1,1),1,.16,scale=min(1.2,q)*(1+.08*math.exp(-6*(h%1)))); text(c,'hours',1745,580,62,(1,.84,.12),1,.18,scale=q)
    f=over(f,LA.arr()); c=LA.clear(); cm.ctx(c); mo,ta=moth(i,t,'cap'); mp,tp=moth(i,t,'pip')
    boy(c,430,900+14*math.sin(t*1.3),.74,t,poses(t,[(0,'open'),(a+1.2,'rest'),(S[4]-.1,'cheer'),(W_(4,'THAT'),'point')]),mo,(.8,-.1) if t>S[4]-.2 or t>t0 else (.5,-.8),talk=ta*.6,shadow=0,tilt=5*math.sin(t*.9),helmet=True,float_=True); pip(c,690,330,1.05,t,mp,(-.8,.4) if t<t0 else (.9,.1),tp,helmet=True)
    return over(f,LA.arr(),tint=(1.,.95,.95),rim=((.45,.8,1),6,2))
# ---- torch and globe on the table
GX,GY,GR=1060,470,238; VW=48; LON=10
def capface(c,x,y,r,kind=0,dark=1.):
    disc(c,x,y,r*1.16,(1,1,1),r*.2); D=CAPC if kind==0 else GIRL
    c.save(); c.new_path(); c.arc(x,y,r*1.05,0,7); c.clip(); c.set_source_rgb(*((1,.35,.5) if kind==0 else (1,.8,.25))); c.paint()
    c.translate(x,y+r*.1); s=r/160; c.scale(s,s)
    if kind: disc(c,0,-6,132,D['hair'][0],10)
    disc(c,0,0,108,(1,.98,.95),12)
    for q in(-1,1): disc(c,q*40,0,15,INK); disc(c,q*66,34,17,(1,.55,.55,.7))
    c.new_path(); c.arc(0,26,36,.25*math.pi,.75*math.pi); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
    if kind==0: c.new_path(); c.arc(0,-42,90,math.pi,7); c.new_path(); c.arc(0,-42,90,math.pi,2*math.pi); c.close_path(); c.set_source_rgb(1,.82,.12); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke(); line(c,[(30,-44),(140,-38)],30,INK); line(c,[(30,-44),(140,-38)],15,(1,.82,.12))
    else: c.new_path(); c.move_to(-104,-14); c.curve_to(-50,-30,-20,-60,0,-86); c.curve_to(30,-50,60,-30,104,-14); c.curve_to(90,-140,-90,-140,-104,-14); c.close_path(); c.set_source_rgb(*D['hair'][0]); c.fill()
    c.restore()
def pin(c,x,y,R,lat,h,view,kind,k,sun):
    if k<=.02: return
    bx,by,bz,_=on_globe(lat,h,view,R); tx,ty,tz,n=on_globe(lat,h,view,R,1.13); r=R*.135*k; lit=sm(-.12,.15,sum(p*q for p,q in zip(n,sun))); d=.5+.5*lit
    line(c,[(x+bx,y+by),(x+tx,y+ty)],9*R/238,INK); capface(c,x+tx,y+ty-r*.4,r,kind)
    if d<.99: c.set_source_rgba(.03,.05,.22,(1-d)*1.05); c.new_path(); c.arc(x+tx,y+ty-r*.4,r*1.27,0,7); c.fill()
def demo(t,i,cm,h,on,view=VW,cap_=None,pip_=None,pins=(),dim=None,after=None,fly=None):
    dim=.40+.60*(1-on) if dim is None else dim; sun=(-.95,.05,.31); f=cv2.multiply(plate(ROOM,cm,.55),(min(1,dim*1.12),dim,dim*.95,0)); z=cm.m(1)[0]; gx,gy=cm.pt(GX,GY); R=GR*z; tx,ty=cm.pt(330,GY)
    c=LA.clear(); cm.ctx(c)
    if cap_: boy(c,**cap_,shadow=0)
    if pip_: pip(c,**pip_)
    q=.62+.38*(1-on); f=over(f,LA.arr(),tint=(min(1,q*1.12),q,q),rim=((.35*on,.7*on,1.*on),7*z,1) if on>.05 else None)
    f=over(f,plate(TAB,cm,1.),tint=(dim*1.05,dim*.98,dim*.98))
    if on>.02:   # the beam, soft, from the lens to the edge of the ball
        s=4; b=Layer(W//s,H//s); c=b.c; c.scale(1/s,1/s); g=lin(tx,0,gx,0,(0,(1,.93,.65,.95)),(.35,(1,.88,.5,.55)),(1,(1,.85,.45,.36))); c.move_to(tx,ty-46*z); c.line_to(gx,gy-R*1.0); c.line_to(gx,gy+R*1.0); c.line_to(tx,ty+46*z); c.close_path(); c.set_source(g); c.fill()
        m=cv2.GaussianBlur(b.arr()[...,:3].copy(),(0,0),3.2); f=cv2.add(f,cv2.multiply(cv2.resize(m,(W,H)),.55*on)); r=random.Random(6); c=LB.clear()
        for _ in range(46):
            u=(r.random()+t*r.uniform(.01,.035))%1; w=r.uniform(-.85,.85); px=lerp(tx,gx-R*.7,u); py=ty+(w*lerp(46*z,R,u))+8*math.sin(t*r.uniform(.6,1.4)+w*9); al=(.25+.5*r.random())*math.sin(math.pi*u); disc(c,px,py,r.uniform(1.5,4)*z,(1,.95,.75,al))
        f=cv2.add(f,cv2.multiply(cv2.GaussianBlur(LB.arr(),(0,0),1.2)[...,:3],on))
        f=glow(f,gx-R*.55,cm.pt(0,812)[1],R*1.3,(70,140,215),.22*on)
    # stand and contact shadow
    c=LA.clear(); cm.ctx(c); c.save(); c.translate(GX+70*on,818); c.scale(1,.13); c.set_source(rad(0,0,40,0,0,300,(0,(0,0,0,.55)),(1,(0,0,0,0)))); c.arc(0,0,300,0,7); c.fill(); c.restore()
    c.new_path(); c.move_to(GX-24,GY+GR); c.line_to(GX+24,GY+GR); c.line_to(GX+34,790); c.line_to(GX-34,790); c.close_path(); c.set_source(lin(GX-34,0,GX+34,0,(0,hx('e0a45c')),(1,hx('6b4020')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.save(); c.translate(GX,800); c.scale(1,.24); c.new_path(); c.arc(0,0,120,0,7); c.restore(); c.set_source(lin(GX-120,0,GX+120,0,(0,hx('e0a45c')),(1,hx('6b4020')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    # torch on a pile of books
    y=806; 
    c.save(); c.translate(240,816); c.scale(1,.12); c.set_source(rad(0,0,40,0,0,260,(0,(0,0,0,.5)),(1,(0,0,0,0)))); c.arc(0,0,260,0,7); c.fill(); c.restore()
    for w,hh,col,dx in((330,64,'e76f51',0),(290,58,'2a9d8f',14),(320,62,'e9b44c',-10),(270,56,'6d7fd6',8)):
        y-=hh; rrect(c,240+dx-w/2,y,w,hh,9); cc=hx(col); c.set_source(lin(0,y,0,y+hh,(0,cc),(1,tuple(q*.7 for q in cc[:3])))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.set_source_rgba(1,.97,.88,.95); c.rectangle(240+dx+w/2-26,y+10,20,hh-20); c.fill()
    ty_=GY; c.save(); c.translate(0,ty_-0); rrect(c,60,-38,190,76,16); c.set_source(lin(0,-38,0,38,(0,hx('ff8a70')),(.35,hx('ff5d4d')),(1,hx('a02a2a')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    c.new_path(); c.move_to(250,-38); c.line_to(318,-62); c.line_to(318,62); c.line_to(250,38); c.close_path(); c.set_source(lin(0,-62,0,62,(0,hx('ffd97a')),(1,hx('c07a20')))); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); rrect(c,314,-68,22,136,9); c.set_source_rgb(.96,.96,.98); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); rrect(c,140,-52,46,18,7); c.set_source_rgb(.2,.9,.5) if on>.05 else c.set_source_rgb(.5,.5,.55); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore()
    rrect(c,150,ty_+38,60,GY+0 and max(0,(y)-(ty_+38)),6); c.set_source_rgb(*hx('8a5a34')[:3]); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    f=over(f,LA.arr(),tint=(min(1,dim*1.5+.05),min(1,dim*1.5),min(1,dim*1.5)))
    if on>.02: lx,ly=cm.pt(338,GY); f=glow(f,lx,ly,300*z,(120,215,255),1.15*on); f=glow(f,lx,ly,90*z,(235,250,255),1.*on)
    g=globe(LON-h,view,sun if on>.5 else (-.3,.35,.89),night=.17 if on>.5 else .5,city=on); f=place_globe(f,g,gx,gy,R,8*z)
    c=LA.clear(); [pin(c,gx,gy,R,la,hh,view,kd,k,sun) for la,hh,kd,k in pins]
    if fly: capface(c,*cm.pt(*fly),28*z,0)
    if after: after(c,cm,gx,gy,R)
    return over(f,LA.arr())
CP_=dict(x=1545,y=945,k=.95,d=-1); PP=dict(x=690,y=235,k=1.0)
def s5(t,i):
    a,b=S[5]-.35,S[6]-.35; cm=cam(t,a,b,(960,540,1.0),(930,520,1.09)); tt=W_(5,'TORCH'); on=sm(tt-.02,tt+.22,t)*(.75+.25*(1 if t>tt+.3 else math.sin(t*60)>0)); mo,ta=moth(i,t,'pip')
    def L(c,cm,gx,gy,R): x,y=cm.pt(200,GY-150); label(c,'SUN',x,y,92,(1,.86,.2),t,W_(5,'SUN')); x,y=cm.pt(GX,GY-GR-62); label(c,'EARTH',x,y,92,(.55,.85,1),t,W_(5,'EARTH'))
    return demo(t,i,cm,-30+8*(t-a),on,cap_=dict(CP_,t=t,arms=poses(t,[(0,'rest'),(a+.7,'think'),(W_(5,'BALL'),'open')]),look=(-.9,-.3) if t<tt else (-.9,.1)),pip_=dict(PP,t=t,mouth=mo,talk=ta,look=(-.9,.6) if tt-.6<t<W_(5,'AND') else (.9,.6)),after=L)
H6=-52
def s6(t,i):
    a,b=S[6]-.35,S[7]-.35; cm=cam(t,a,b,(1290,520,1.28),(1130,500,1.38)); mo,ta=moth(i,t,'cap'); t0=W_(6,'ON'); t1=t0+.42; h=lerp(-30,H6+14,sm(a,b,t)); u=cl((t-t0)/(t1-t0)); hx_,hy_=1340,560; px,py,_,_=on_globe(50,h,VW,GR,1.13); fl=None
    if t>W_(6,'TINY')-.15 and u<1: x0,y0=1319,625; fl=(lerp(x0,GX+px,u),lerp(y0,GY+py,u)-170*math.sin(math.pi*u))
    def L(c,cm,gx,gy,R): 
        if t>W_(6,'THAT'): qx,qy,_,_=on_globe(50,h,VW,R,1.13); label(c,'US!',gx+qx-10,gy+qy-R*.36,84,(1,.45,.6),t,W_(6,'US')-.1)
    k=1+.55*math.exp(-7*(t-t1)) if u>=1 else 0
    return demo(t,i,cm,h,1,cap_=dict(CP_,t=t,arms=poses(t,[(0,'open'),(W_(6,'PUT')-.2,'hold'),(t0-.05,'cheer'),(W_(6,'THAT'),'wave')])[::-1],mouth=mo,talk=ta*.35,look=(-.9,.2)),pip_=dict(PP,x=800,y=262,k=.9,t=t,look=(.9,.7)) if 0 else None,pins=[(50,h,0,k)],fly=fl)
def s7(t,i):
    a,b=S[7]-.35,S[8]-.35; cm=cam(t,a,b,(820,470,1.35),(880,455,1.62)); mo,ta=moth(i,t,'pip'); h=lerp(H6+14,-68,sm(a,b,t))
    def L(c,cm,gx,gy,R): label(c,'DAY',*cm.pt(GX-20,GY+30),190,(1,.86,.2),t,W_(7,'DAY')-.12)
    f=demo(t,i,cm,h,1,pip_=dict(PP,x=640,y=262,t=t,mouth=mo,talk=ta,look=(.9,.8)),pins=[(50,h,0,1)],after=L); return f
def s8(t,i):
    a,b=S[8]-.35,S[9]-.35; cm=cam(t,a,b,(1040,480,1.18),(1190,480,1.44)); mo,ta=moth(i,t,'cap'); r0,r1=W_(8,'BALL')-.1,W_(8,'DARK')+.05; h=lerp(-68,88,sm(r0,r1,t))+2*max(0,t-r1)
    def L(c,cm,gx,gy,R): label(c,'NIGHT',*cm.pt(GX,GY+40),170,(.68,.76,1),t,W_(8,'NIGHT')-.12)
    push=[[22,8],[84,92]]; ar=poses(t,[(0,'rest'),(r1,'rest'),(W_(8,'THAT'),'open')]); s=sm(r0-.3,r0,t)*(1-sm(r1,r1+.3,t)); ar=[[lerp(ar[0][0],88+10*math.sin(t*9),s),lerp(ar[0][1],100+14*math.sin(t*9),s)],ar[1]]
    return demo(t,i,cm,h,1,cap_=dict(CP_,t=t,arms=ar,mouth=mo,talk=ta*.5,look=(-.9,.1)),pip_=dict(PP,t=t,look=(.9,.7)),pins=[(50,h,0,1)],after=L)
def s9(t,i):
    a,b=S[9]-.35,S[10]-.35; ot=W_(9,'OTHER'); cm=cam(t,a,b,(1130,480,1.32),(930,455,1.30)); mo,ta=moth(i,t,'pip'); h=lerp(90,112,cl((t-a)/(b-a)))
    def L(c,cm,gx,gy,R):
        qx,qy,_,_=on_globe(50,h,VW,R,1.13); label(c,'NIGHT',gx+qx-R*.02,gy+qy+R*.36,74,(.68,.76,1),t,a+.5); qx,qy,_,_=on_globe(34,h+126,VW,R,1.13); label(c,'DAY',gx+qx-R*.1,gy+qy+R*.36,84,(1,.86,.2),t,W_(9,'SIDE'))
    return demo(t,i,cm,h,1,pip_=dict(PP,x=610,y=215,t=t,mouth=mo,talk=ta,look=(.9,.7) if t<ot else (.95,.5)),cap_=dict(CP_,t=t,arms=poses(t,[(0,'rest'),(ot,'think')]),look=(-.9,-.1)),pins=[(34,h+126,1,pop(t,ot-.1)),(50,h,0,1)],after=L)
def s10(t,i):
    a,b=S[10]-.35,S[11]-.35; k=1; mo,ta=moth(i,t,'cap'); cm=cam(t,a,b,(960,540,1.02),(960,540,1.10)); 
    # night half
    cr=Cam(cm.cx-420,cm.cy,cm.z*1.05); f=cv2.multiply(plate(ROOM,Cam(-500+cm.cx-960,470,cm.z*1.25),1.),(.66,.46,.42,0)); q=Cam(-500+cm.cx-960,470,cm.z*1.25); mx_,my_=q.pt(62,150); f=glow(f,mx_,my_,330,(255,190,140),.6); cv2.circle(f,(int(mx_),int(my_)),int(38*q.z),(215,245,250),-1,cv2.LINE_AA)
    c=LA.clear(); cm.ctx(c); boy(c,1440,1010,1.05,t,poses(t,[(0,'rest'),(W_(10,'SOMEONE')-.1,'open'),(W_(10,'EATING'),'rest')]),mo,(-.95,0) if t>W_(10,'SOMEONE') else (0,-.1),d=-1,talk=ta,shadow=.4,tilt=-4); pip(c,1160,400,.95,t,0,(-.9,.3)); f=over(f,LA.arr(),tint=(.86,.72,.70),rim=((1.,.75,.5),-7,2))
    # day half
    d=plate(KIT,Cam(cm.cx-420,cm.cy-30,cm.z*1.12),.8); wx,wy=560,300; d=cv2.multiply(d,(.86,.88,.9,0)); d=glow(d,wx,wy,700,(120,200,255),.10); c=LA.clear(); cm.ctx(c); et=W_(10,'EATING'); ch=math.sin((t-a)*4.2); lift=max(0,ch); 
    ar=[[24,14],[lerp(38,70,lift),lerp(128,206,lift)]]; boy(c,470,1010,1.05,t,ar,.65 if lift>.72 else .0,(.25,.75) if lift<.5 else (.1,.2),talk=0,look2=GIRL,shadow=0,tilt=3+3*lift)
    ua=math.radians(ar[1][0]); fa=math.radians(ar[1][1]); hx2=470+1.05*(50+72*math.sin(ua)+92*math.sin(fa)+2); hy2=1010+1.05*(-308+72*math.cos(ua)+92*math.cos(fa)); sx,sy=hx2-62,hy2-26; line(c,[(hx2,hy2),(sx,sy)],15,INK); line(c,[(hx2,hy2),(sx,sy)],7,(.85,.9,.95)); c.save(); c.translate(sx-10,sy-4); c.rotate(.4); c.scale(1,.62); disc(c,0,0,21,(.88,.92,.97),8); c.restore(); disc(c,hx2,hy2,19,INK)
    
    u=math.radians(ar[0+1][0]+0); 
    d=over(d,LA.arr(),rim=((.6,.85,1),5,4)); d=over(d,plate(TABK,cm,1.),tint=(.88,.9,.92)); c=LA.clear(); cm.ctx(c)
    c.save(); c.translate(560,868); c.scale(1,.2); c.set_source(rad(0,0,20,0,0,190,(0,(0,0,0,.35)),(1,(0,0,0,0)))); c.arc(0,0,190,0,7); c.fill(); c.restore()
    c.new_path(); c.arc(560,790,112,0,math.pi); c.close_path(); c.set_source(lin(450,0,670,0,(0,hx('ffffff')),(1,hx('8cc4ff')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.save(); c.translate(560,790); c.scale(1,.2); c.new_path(); c.arc(0,0,112,0,7); c.restore(); c.set_source_rgb(1,.98,.94); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke()
    r=random.Random(2); [disc(c,560+q*math.cos(u),788+q*.18*math.sin(u),9,hx(r.choice(['ffb347','ff7f6b','ffd84d']))[:3],3) for q,u in [(r.uniform(5,88),r.uniform(0,6.3)) for _ in range(22)]]
    for q in range(3): ph=(t*.5+q/3)%1; c.set_source_rgba(1,1,1,.4*math.sin(math.pi*ph)); c.set_line_width(9); c.set_line_cap(1); x=290+q*24; y=800-110*ph; c.move_to(x,y); c.curve_to(x+14,y-14,x-14,y-28,x,y-42); c.stroke()
    rrect(c,262,800,100,88,14); c.set_source(lin(262,0,362,0,(0,hx('ff9d8a')),(1,hx('d9534a')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.new_path(); c.arc(258,842,24,math.pi/2,math.pi*1.5); c.stroke(); d=over(d,LA.arr())
    xt=lerp(-120,1000,k); xb=xt-110; m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([[0,0],[xt,0],[xb,H],[0,H]])],255,cv2.LINE_AA); m3=cv2.merge([m]*3); f=cv2.add(cv2.multiply(d,m3,scale=1/255),cv2.multiply(f,cv2.bitwise_not(m3),scale=1/255)); cv2.line(f,(int(xt),0),(int(xb),H),(255,255,255),16,cv2.LINE_AA)
    c=LA.clear(); label(c,'DAY',330,125,120,(1,.86,.2),t,a+.45); label(c,'NIGHT',1270,125,110,(.68,.76,1),t,a+.6); return over(f,LA.arr())
def s11(t,i):
    a,b=S[11]-.35,S[12]-.35; cm=cam(t,a,b,(1080,470,1.2),(1120,400,1.46)); mo,ta=moth(i,t,'pip'); r0,r1=W_(11,'TURNS')-.35,W_(11,'GET')+.1; h=lerp(112,212,sm(r0,r1,t))+6*max(0,t-r1); vw=lerp(48,64,sm(a,r1,t)); k=sm(r1-.6,r1+.25,t)
    def L(c,cm,gx,gy,R): label(c,'SUNRISE!',*cm.pt(GX+20,GY+20),124,(1,.86,.2),t,W_(11,'SUNRISE')-.08)
    f=demo(t,i,cm,h,1,view=vw,pip_=dict(x=1475,y=215,k=1.0,t=t,mouth=mo,talk=ta,look=(-.8,.5)),cap_=dict(CP_,t=t,arms=poses(t,[(0,'rest'),(r1,'cheer')]),look=(-.8,-.5)),pins=[(34,h+126,1,1-sm(a,a+.3,t)),(50,h,0,1)],after=L)
    if k>0: qx,qy,_,_=on_globe(50,h,vw,GR*cm.m(1)[0],1.13); x,y=cm.pt(GX,GY); f=glow(f,x+qx,y+qy,230*cm.z,(70,170,255),.42*k)
    return f
def qsky(t,cm): 
    f=plate(SKYQ,cm,.15); x,y=cm.pt(960,1150,.2); f=glow(f,x,y,900,(200,235,255),.12); f=over(f,plate(CLQ,Cam(cm.cx-(t-50)*10,cm.cy,cm.z),.4,cv2.BORDER_CONSTANT),tint=(.95,.93,.92)); return over(f,plate(HQ,cm,.8))
def panel(c,x,y,w,h,fill,k=1,edge=INK,ew=10,rot=0):
    k=max(.001,k)
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); rrect(c,-w/2+6,-h/2+18,w,h,44); c.set_source_rgba(.05,.1,.3,.28); c.fill(); rrect(c,-w/2,-h/2,w,h,44); c.set_source(fill); c.fill_preserve(); c.set_source_rgb(*edge[:3]); c.set_line_width(ew); c.stroke(); c.restore()
def sunny(c,x,y,r,t):
    for j in range(10): u=j*math.pi/5+t*.5; c.save(); c.translate(x,y); c.rotate(u); c.move_to(r*1.62,0); c.line_to(r*1.16,-r*.2); c.line_to(r*1.16,r*.2); c.close_path(); c.set_source_rgb(1,.72,.15); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.set_line_join(1); c.stroke(); c.restore()
    disc(c,x,y,r,(1,.85,.25),7); c.set_source(rad(x-r*.3,y-r*.3,0,x,y,r*.95,(0,(1,1,.8,.8)),(1,(1,.6,.1,.35)))); c.new_path(); c.arc(x,y,r*.95,0,7); c.fill()
def s12(t,i):
    a,b=S[12]-.35,S[14]-.35; cm=cam(t,a,b,(940,530,1.0),(990,545,1.06)); f=qsky(t,cm); ta0,tb0=W_(12,'SUN')-.25,W_(12,'EARTH')-.45; an=S[13]+.12; done=t>an; c=LA.clear()
    ka,kb=pop(t,ta0),pop(t,tb0); wb=1+(.07*back((t-an)/.35) if done else 0); xa,xb,y=650,1275,430; w,h=560,560; dA=sm(an,an+.25,t); bg=lambda:lin(0,-280,0,280,(0,hx('1b2260')),(1,hx('39479f')))
    if ka>.01: panel(c,xa,y,w,h,bg(),ka)
    if kb>.01: panel(c,xb,y,w,h,bg(),kb*wb,edge=(.2,.85,.4) if done else INK,ew=18 if done else 10)
    q=pop(t,a+.45); text(c,'QUIZ TIME!',960,430,170,(1,.86,.2),1,.18,scale=q*(1-sm(ta0-.25,ta0-.02,t)))
    f=over(f,LA.arr()); u=(t-ta0)*2.1; ox,oy=xa+185*ka*math.cos(u),y-50*ka+62*ka*math.sin(u); front=math.sin(u)>0
    def sunA():
        c=LA.clear(); sunny(c,ox,oy,44*ka*(1+.15*math.sin(u)),t); return LA.arr()
    if ka>.3:
        c=LB.clear(); c.save(); c.translate(xa,y-50); c.scale(1,62/185); c.new_path(); c.arc(0,0,185*ka,0,7); c.restore(); c.set_source_rgba(1,1,1,.45); c.set_dash([12,14]); c.set_line_width(5); c.stroke(); c.set_dash([]); f=over(f,LB.arr())
        if not front: f=over(f,sunA())
        f=place_globe(f,globe(20,20,sun=(-.2,.3,.93),city=0),xa,y-50,88*ka,6)
        if front: f=over(f,sunA())
    if kb>.3: 
        c=LA.clear(); sunny(c,xb-175,y-140,46*kb,t); f=over(f,LA.arr()); f=place_globe(f,globe(20-(t-tb0)*130,20,sun=(-.85,.35,.4)),xb+35,y-35,132*kb*wb,7)
    c=LA.clear(); text(c,'Sun goes around us',xa,y+205,50,(1,1,1),1,.2,scale=ka); text(c,'Earth spins',xb,y+208*wb,62,(1,1,1),1,.2,scale=kb*wb)
    if dA>0: rrect(c,xa-w/2,y-h/2,w,h,44); c.set_source_rgba(.55,.68,.9,.62*dA); c.fill()
    if done:
        k=max(.001,pop(t,an+.05)); c.save(); c.translate(xb+262,y-270); c.scale(k,k); disc(c,0,0,66,(.2,.82,.4),9); line(c,[(-28,2),(-8,24),(32,-22)],17,(1,1,1)); c.restore(); k=max(.001,pop(t,an+.2)); c.save(); c.translate(xa-240,y-250); c.scale(k,k); disc(c,0,0,48,(.93,.3,.3),8); line(c,[(-17,-17),(17,17)],12,(1,1,1)); line(c,[(17,-17),(-17,17)],12,(1,1,1)); c.restore()
        r=random.Random(9); q=t-an
        for _ in range(70):
            u=r.uniform(0,6.28); s=r.uniform(300,1050); x=xb+math.cos(u)*s*(1-math.exp(-2.2*q))*.8; yy=y+math.sin(u)*s*(1-math.exp(-2.2*q))*.6+260*q*q; al=1-sm(1.2,1.9,q); c.save(); c.translate(x,yy); c.rotate(q*r.uniform(-8,8)+u); c.set_source_rgba(*hx(r.choice(['ff5d7a','ffd23f','4ad0c0','6aa5ff','ff9a3d']))[:3],al); c.rectangle(-11,-6*math.cos(q*9+u),22,12*math.cos(q*9+u)); c.fill(); c.restore()
    f=over(f,LA.arr()); mo,tk=moth(i,t,'cap'); mp,tp=moth(i,t,'pip'); c=LA.clear(); cm.ctx(c)
    boy(c,212,960,.80,t,poses(t,[(0,'cheer'),(ta0-.1,'point'),(tb0+1.0,'think'),(an+.15,'cheer')]),mo if not done else .7*(1-sm(an+1,an+1.3,t)),(.9,-.1),talk=tk*.7,shadow=.35,hop=70*abs(math.sin((t-an)*6))*(1-sm(an+.9,an+1.2,t)) if done else 0); pip(c,1706,lerp(470,400,sm(an,an+.4,t)),1.05,t,mp,(-.9,0),tp,rot=360*sm(an+.7,an+1.3,t) if done else 0)
    return over(f,LA.arr(),rim=((1,.95,.85),4,4))
def vocab_sun(c,x,y,w,h,p,up):
    c.save(); rrect(c,x-w/2,y-h/2,w,h,30); c.clip(); k=p if up else 1-p
    A,B=(hx('3b3f8f'),hx('7cc4f5')) if up else (hx('5a3f86'),hx('ff9a5e')); C,D=(hx('ff9a5e'),hx('ffe9a8')) if up else (hx('d9627c'),hx('ffd58a')); m=lambda a,b:tuple(lerp(a[j],b[j],k) for j in range(3))
    c.set_source(lin(0,y-h/2,0,y+h*.3,(0,m(A,B)),(1,m(C,D)))); c.paint(); sy=y+lerp(150,-45,k); c.set_source(rad(x,sy,30,x,sy,240,(0,(1,.95,.6,.8)),(1,(1,.7,.3,0)))); c.paint(); disc(c,x,sy,56,(1,.9,.4),6)
    c.new_path(); c.arc(x-120,y+330,250,0,7); c.set_source_rgb(*m((.12,.3,.32),(.32,.66,.36))); c.fill(); c.new_path(); c.arc(x+150,y+360,270,0,7); c.set_source_rgb(*m((.09,.24,.28),(.25,.56,.32))); c.fill()
    ay=y-20; dr=-1 if up else 1; ax=x+w*.36; line(c,[(ax,ay-dr*48),(ax,ay+dr*40)],20,INK); line(c,[(ax,ay-dr*48),(ax,ay+dr*40)],10,(1,1,1)); c.new_path(); c.move_to(ax,ay+dr*70); c.line_to(ax-26,ay+dr*32); c.line_to(ax+26,ay+dr*32); c.close_path(); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore(); rrect(c,x-w/2,y-h/2,w,h,30); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
def s14(t,i):
    a,b=S[14]-.35,S[15]-.35; cm=cam(t,a,b,(930,530,1.),(990,545,1.05)); f=qsky(t,cm); c=LA.clear(); label(c,'3 words to learn',960,105,100,(1,1,1),t,a+.3); WD=[('ROTATE','to spin around','3b8be0',W_(14,'ROTATE')),('SUNRISE','the sun comes up','f59e0b',W_(14,'SUNRISE')),('SUNSET','the sun goes down','e0568b',W_(14,'SUNSET'))]; cards=[]
    for j,(w,d,col,tw) in enumerate(WD):
        x=390+j*570; y=525; e=back(cl((t-a-.35-j*.12)/.45)); yy=y+(1-e)*760; act=tw-.1<t<(WD[j+1][3]-.1 if j<2 else 99); k=1+.07*pop(t,tw-.1,.35)*(1 if act else max(0,1-(t-(WD[j+1][3]-.1 if j<2 else 99))/.25)); cards.append((x,yy,k,act,tw)); cc=hx(col)
        panel(c,x,yy,520,660,lin(0,-330,0,330,(0,(1,1,1)),(1,hx('eaf2ff'))),k,ew=10); c.save(); c.translate(x,yy); c.scale(k,k)
        if j: vocab_sun(c,0,-95,440,390,sm(tw-.1,tw+1.3,t),j==1)
        else: rrect(c,-220,-290,440,390,30); c.set_source(lin(0,-290,0,100,(0,hx('141a55')),(1,hx('39479f')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
        text(c,w,0,175,96,cc[:3],1,.13); text(c,d,0,268,46,(.22,.27,.4),1,0,font='Nunito ExtraBold'); c.restore()
    f=over(f,LA.arr()); x,y,k,act,tw=cards[0]; sp=(t-a)*30+260*sm(tw-.1,tw+1.2,t); 
    if y<1300: f=place_globe(f,globe(40-sp,20,sun=(-.8,.3,.5)),x,y-95*k,132*k,6)
    return f
def s15(t,i):
    a=S[15]-.35; b=TOTAL; cm=cam(t,a,b,(900,540,1.34),(960,540,1.0)); f=plate(SKYN,cm,.1); mx,my=cm.pt(1390,240,.2); R=104*cm.m(.2)[0]; f=glow(f,mx,my,620,(255,190,140),.30)
    c=LA.clear(); disc(c,mx,my,R,(.93,.90,.80)); c.save(); c.new_path(); c.arc(mx,my,R,0,7); c.clip(); [disc(c,mx+p*R,my+q*R,r*R,(.78,.75,.66)) for p,q,r in((-.35,-.2,.2),(.3,.35,.26),(.42,-.38,.13),(-.2,.5,.12),(-.62,.25,.1))]; c.set_source(rad(mx-R*.3,my-R*.3,R*.3,mx,my,R*1.1,(0,(1,1,1,0)),(1,(.35,.4,.7,.4)))); c.paint(); c.restore()
    r=random.Random(5)
    for _ in range(26): x,y=cm.pt(r.uniform(-100,2000),r.uniform(-60,560),.12); tw=max(0,math.sin(t*r.uniform(1.5,3.5)+r.random()*6)); q=(4+9*r.random())*tw; line(c,[(x-q,y),(x+q,y)],2,(1,1,1,.8*tw)); line(c,[(x,y-q),(x,y+q)],2,(1,1,1,.8*tw))
    u=(t-a-1.7)/.8
    if 0<u<1: x,y=lerp(300,900,u),lerp(90,270,u); c.set_line_cap(1); c.set_line_width(6); c.set_source(lin(x-220,y-66,x,y,(0,(1,1,1,0)),(1,(1,1,1,math.sin(math.pi*u))))); c.move_to(x-220,y-66); c.line_to(x,y); c.stroke()
    f=over(f,LA.arr()); f=over(f,plate(GN[0],cm,.45)); f=over(f,plate(GN[1],cm,.7)); f=over(f,plate(GN[2],cm,1.)); mo,ta=moth(i,t,'pip'); wv=W_(15,'WAVE')-.15; by=W_(15,'BYE')-.1; c=LA.clear(); cm.ctx(c)
    ar=poses(t,[(0,'rest'),(a+1.1,'pointup'),(wv,'wave')]); w=sm(wv,wv+.4,t); ar=[ar[0],[ar[1][0],ar[1][1]+24*math.sin(t*10)*w]]
    boy(c,690,925,.92,t,ar,.55*w*(1 if t>by else 0),(.75,-.95) if t<wv+.3 else (.1,0),shadow=.4,sh_dx=-50,tilt=-6*(1-w)); pip(c,1100,560,1.15,t,mo,(.7,-.9) if a+.6<t<W_(15,'AND') else (0,0),ta,shadow=930)
    f=over(f,LA.arr(),tint=(.96,.80,.76),rim=((1,.85,.68),-5*cm.z,3)); f=fireflies(f,cm,t,34); c=LA.clear(); label(c,'Bye!',1480,560,170,(1,1,1),t,by); return over(f,LA.arr())
CUTS=[(0,s0)]+[(S[k]-.35,f) for k,f in((1,s1),(2,s2),(3,s3),(5,s5),(6,s6),(7,s7),(8,s8),(9,s9),(10,s10),(11,s11),(12,s12),(14,s14),(15,s15))]
P='pop'; SFX=[(P,W_(1,'EARTH')-.1,.3),('click',W_(5,'TORCH'),.22),(P,W_(5,'SUN'),.2),(P,W_(5,'EARTH'),.2),(P,W_(6,'ON')+.42,.38),(P,W_(7,'DAY')-.1,.3),(P,W_(8,'NIGHT')-.1,.3),(P,W_(9,'OTHER')-.1,.3),('shim',W_(11,'GET')-.1,.16),(P,W_(12,'SUN')-.25,.25),(P,W_(12,'EARTH')-.45,.25),('ding',S[13]+.12,.25)]+[(P,W_(14,w)-.1,.25) for w in('ROTATE','SUNRISE','SUNSET')]+[('crickets',S[15],.022)]
if __name__=='__main__': ep.main(CUTS,SFX,bright=(s10,s12,s14))
