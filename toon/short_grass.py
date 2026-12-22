from short_common import *
L=[('cap',"Why is grass green?"),('pip',"Sunlight is secretly a mix of every colour!"),('cap',"And inside the grass live tiny green helpers, called chlorophyll."),('pip',"They gobble up red and blue light, to make food."),('cap',"But green light? No, thank you! It bounces right back to your eyes."),('pip',"And that is why grass looks green!")]
ep.load('why_is_grass_green_v5',L,lead=.35,gap=.4,tail=1.6); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
RB7=[hx(q)[:3] for q in('ff4d4d','ff9a3d','ffe14d','5fd86a','4da6ff','4b5bff','a25bff')]; RD,BL,GR_=(1,.30,.28),(.28,.50,1),(.35,.88,.35)
def blades(c,t,y0,n=15,seed=2,s=1.):
    r=random.Random(seed)
    for z in range(n):
        x=lerp(-40,1120,(z+.5)/n)+r.uniform(-20,20); h=r.uniform(520,860)*s; ln=r.uniform(-90,90)+22*math.sin(t*1.4+z); w=r.uniform(34,52); c.new_path(); c.move_to(x-w,1960); c.curve_to(x-w*.9,1960-h*.5,x+ln*.4-w*.3,1960-h*.8,x+ln,1960-h); c.curve_to(x+ln*.5+w*.5,1960-h*.7,x+w,1960-h*.45,x+w,1960); c.close_path(); g=r.uniform(-.06,.06); c.set_source(lin(x-w,0,x+w,0,(0,(.22+g,.62+g,.24)),(.45,(.55+g,.86+g,.34)),(.55,(.40+g,.76+g,.28)),(1,(.10,.44+g,.20)))); c.set_line_join(1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
def s0(t,i):
    cm=cam(t,0,cut(1),(960,590,1.14),(960,565,1.0),.10); mo,ta=moth(i,t,'cap'); f=wood(t,cm,0,0,(1230,60)); f=fdraw(f,lambda c:(boy(c,840,930,.80,t,poses(t,[(-1,'rest'),(.15,'think')]),mo,(.3,.6),talk=ta*.6),pip(c,1170,560,1.0,t,0,(-.3,.8),shadow=935)),cm,rim=RM); return screen(f,lambda c:top(c,'Why is grass','GREEN?',290,WH,(.62,1,.42),t,0,100,170))
SKY2=props.MG
def base(t,seed=2): f=cv2.resize(plate(MG,Cam(960,540,1.05),.25),(W,H)); return f
def s1(t,i):
    a,b=cut(1),cut(2); f=base(t); mo,ta=moth(i,t,'pip'); mx=W_(1,'MIX')-.15; k=sm(a+.1,a+.5,t); q=sm(mx,mx+.5,t); s=Layer(W//2,H//2); c=s.c; c.scale(.5,.5); sx,sy=170,470
    for z,col in enumerate(RB7): e=lerp(0,1,q); an=math.radians(lerp(52,22+z*10.5,e)); d=1900*k; w0=.09 if q>.01 else .10; col2=mix((1,1,.9),col,q); c.new_path(); c.move_to(sx,sy); c.line_to(sx+d*math.cos(an-.095),sy+d*math.sin(an-.095)); c.line_to(sx+d*math.cos(an+.095),sy+d*math.sin(an+.095)); c.close_path(); c.set_source_rgba(*col2,.62 if q>.5 else .5); c.fill()
    m=s.arr().copy(); m=cv2.GaussianBlur(m,(0,0),3); f=over(f,cv2.resize(m,(W,H))); f=glow(f,sx,sy,520,(140,225,255),.9); f=screen(f,lambda c:(sunny(c,sx,sy,130,t),blades(c,t,0,s=.72)),rim=((.6,.95,1),5,5)); f=screen(f,lambda c:pip(c,720,1050,1.9,t,mo,(-.7,-.7),ta)); return screen(f,lambda c:top(c,'Sunlight hides','EVERY COLOUR',170,WH,GOLD,t,mx))
LV_=[(720,330),(1180,300),(960,450),(665,560),(1235,560),(950,690),(1190,1030),(740,1020)]
def s2(t,i):
    a,b=cut(2),cut(3); mo,ta=moth(i,t,'cap'); ins=a+.75
    if t<ins: # dive into a blade
        f=base(t); z=sm(a,ins,t); f=glow(f,170,200,700,(140,225,255),.5); c=LA.clear(); k=math.exp(1.0*z*z); c.translate(560,1250); c.scale(k,k); c.translate(-560,-1250); blades(c,t,0); return over(f,LA.arr())
    cm=cam(t,ins,b,(960,560,1.0),(960,580,1.12)); f=beams_v(plate(CG,cm,.5),t,.5); f=fdraw(f,lambda c:[helper(c,x,y,1.25*pop(t,ins+.07*z,.4)+.001,t,GRN,z,happy=1 if t>W_(2,'HELPERS') else 0,hop=30*abs(math.sin(t*5+z))*(1 if t>W_(2,'HELPERS') else 0)) for z,(x,y) in enumerate(LV_)],cm,rim=((.5,.95,1),-5,5)); return screen(f,lambda c:top(c,'tiny helpers','CHLOROPHYLL',170,WH,(.80,1,.45),t,W_(2,'CHLOROPHYLL')-.1))
def beams_v(f,t,k): return glow(f,120,60,1300,(150,240,255),.35*k)
def s3(t,i):
    a,b=cut(3),cut(4); cm=cam(t,a,b,(960,570,1.05),(960,560,1.16)); f=beams_v(plate(CG,cm,.5),t,1); r=random.Random(4); rd,bl,fo=W_(3,'RED')-.3,W_(3,'BLUE')-.2,W_(3,'FOOD')-.2
    def d(c):
        for z,(x,y) in enumerate(LV_): ch=.5+.5*math.sin(t*9+z); helper(c,x,y,1.3*(1+.07*ch),t,GRN,z,happy=1,ly=-.6)
        for z in range(26):
            x,y=LV_[z%8]; col=RD if z%2==0 else BL; t0=rd if z%2==0 else bl; p=(t*.75+r.random())%1; sx=x-260+r.uniform(-90,90); 
            if t>t0: ball(c,lerp(sx,x,p),lerp(y-560,y-10,p),19*(1-.75*sm(.86,1,p)),col,sm(0,.12,p))
            if t>fo: p2=(t*.6+r.random())%1; X,Y=x+60+130*p2,y-20-90*math.sin(p2*3); s_=26*math.sin(math.pi*p2)**.5+.1; rrect(c,X-s_/2-3,Y-s_/2-3,s_+6,s_+6,5); c.set_source_rgb(*INK); c.fill(); rrect(c,X-s_/2,Y-s_/2,s_,s_,3); c.set_source_rgb(1,.99,.93); c.fill()
    f=fdraw(f,d,cm,rim=((.5,.95,1),-5,5))
    def h(c):
        if t<fo: text(c,'RED',270,190,140,(1,.42,.38),1,.18,scale=pop(t,rd)); text(c,'+',490,190,110,WH,1,.18,scale=pop(t,bl)); text(c,'BLUE',760,190,140,(.45,.68,1),1,.18,scale=pop(t,bl))
        else: top(c,'yum! that makes','FOOD',150,WH,GOLD,t,fo,84,150)
    return screen(f,h)
def s4(t,i):
    a,b=cut(4),cut(5); f=base(t); f=glow(f,980,260,900,(150,235,255),.5); mo,ta=moth(i,t,'cap'); no=W_(4,'NO')-.1; bo=W_(4,'BOUNCES')-.2; ar=poses(t,[(0,'shrug'),(bo,'open')]); ex,ey=395,840
    def d(c):
        sunny(c,900,480,120,t); r=random.Random(3)
        c.save(); c.translate(0,0); blades(c,t,0,15,2,.66); c.restore()
        for z in range(24):
            col=(RD,GR_,BL,GR_)[z%4]; tx=r.uniform(620,1000); ty=1420+r.uniform(-60,60); p=(t*.55+r.random())%1; q=p*2
            if q<1: ball(c,lerp(900+r.uniform(-50,50)*0,tx,q),lerp(600,ty,q),17,col,sm(0,.1,q))
            elif col==GR_: q-=1; ball(c,lerp(tx,ex+(z%2)*88*0+44,q),lerp(ty,ey,q),19*(1-.5*q),GR_,1-sm(.9,1,q))
            else: q-=1; ball(c,tx,ty+30*q,17*(1-sm(0,.3,q))+.1,col,1-sm(0,.3,q))
        boy(c,350,1500,1.18,t,ar,mo,(.9,.6),talk=ta*.6,shadow=0); blades(c,t+2,0,13,9,.42)
    f=screen(f,d,rim=((.6,.95,1),5,5)); return screen(f,lambda c:(text(c,'NO, THANK YOU!',540,190,112,(.62,1,.42),1,.18,scale=pop(t,no)*(1 if t<bo else 0)),top(c,'GREEN light','BOUNCES BACK',150,(.62,1,.42),WH,t,bo,110,118) if t>bo else 0))
def s5(t,i):
    a=cut(5); cm=cam(t,a,TOTAL,(980,570,1.2),(960,565,1.0)); mo,ta=moth(i,t,'pip'); f=wood(t,cm,0,0,(1230,60)); f=fdraw(f,lambda c:(boy(c,840,930,.80,t,poses(t,[(0,'rest'),(a+.4,'cheer')]),0,(.3,0),hop=50*abs(math.sin((t-a)*5))),pip(c,1165,540,1.15,t,mo,(-.2,0),ta,shadow=935),[helper(c,x,y,.8*pop(t,a+.3+.15*z)+.001,t,GRN,z,happy=1,hop=36*abs(math.sin(t*5+z))) for z,(x,y) in enumerate(((640,1010),(985,1000),(1290,1020)))]),cm,rim=RM); return screen(f,lambda c:(top(c,'that is why grass is','GREEN!',250,WH,(.62,1,.42),t,W_(5,'WHY')-.1,92,170),confetti(c,t-W_(5,'GREEN'),540,620,60,3,.7) if t>W_(5,'GREEN') else 0))
P='pop'; SFX=[(P,.05,.3),('shim',W_(1,'MIX')-.15,.18),(P,W_(2,'CHLOROPHYLL')-.1,.28),(P,W_(3,'RED')-.3,.28),(P,W_(3,'BLUE')-.2,.28),('ding',W_(3,'FOOD')-.2,.2),(P,W_(4,'NO')-.1,.3),(P,W_(4,'BOUNCES')-.2,.3),('ding',W_(5,'GREEN')-.1,.25)]
if __name__=='__main__': ep.main([(0,s0)]+[(cut(k),globals()[f's{k}']) for k in range(1,6)],SFX,bright=(s2,s3))
