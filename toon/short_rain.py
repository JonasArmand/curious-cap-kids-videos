from short_common import *
L=[('cap',"Why does it rain?"),('pip',"The warm sun turns water into vapour, an invisible gas that floats up."),('cap',"High in the cold sky, the vapour turns into tiny drops. Millions of them make a cloud!"),('pip',"The drops bump together, and grow bigger and bigger."),('cap',"When they get too heavy to float, down they fall!"),('pip',"Splash! Time to jump in the puddles!")]
ep.load('why_does_it_rain_v5',L,lead=.35,gap=.4,tail=1.6); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
AQ=(.62,.88,1.)
def grey(t,cm,k=1.): f=plate(SKG,cm,.1); f=over(f,plate(CGR[0],Cam(cm.cx+t*6,cm.cy+430,cm.z),.35,cv2.BORDER_CONSTANT)); f=over(f,plate(FS[0],cm,.45),tint=(.74,.70,.66)); f=over(f,plate(FS[1],cm,.72),tint=(.74,.70,.66)); return over(f,plate(FS[2],cm,1.),tint=(.78,.74,.70))
def umbrella(c,x,y,s,t):
    c.save(); c.translate(x,y); c.rotate(.05*math.sin(t*2)); c.scale(s,s); line(c,[(0,-60),(0,230)],17,INK); line(c,[(0,-60),(0,230)],7,(.9,.9,.95)); c.new_path(); c.move_to(-230,20); c.curve_to(-215,-180,215,-180,230,20); [c.curve_to(230-e*92-14,-18,230-e*92-78,-18,230-(e+1)*92,20) for e in range(5)]; c.close_path(); c.set_source(lin(-230,0,230,0,(0,hx('ff8aa8')),(1,hx('d93a6a')))); c.set_line_join(1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); [c.new_path() or (c.move_to(0,-128),c.curve_to(e*50,-100,e*46,-40,e*46,18),c.set_source_rgba(*INK,.35),c.set_line_width(5),c.stroke()) for e in(-1,1)]; c.restore()
def puddle(c,x,y,w,t,hit=None):
    c.save(); c.translate(x,y); c.scale(1,.2); c.set_source(rad(0,0,10,0,0,w,(0,(.62,.84,1)),(1,(.22,.52,.88)))); c.new_path(); c.arc(0,0,w,0,7); c.fill_preserve(); c.set_source_rgba(.9,.98,1,.8); c.set_line_width(9); c.stroke()
    for z in range(3): q=(t*.9+z/3)%1; c.new_path(); c.arc((z-1)*w*.45,0,8+w*.32*q,0,7); c.set_source_rgba(1,1,1,.8*(1-q)); c.set_line_width(7); c.stroke()
    c.restore()
def s0(t,i):
    cm=cam(t,0,cut(1),(960,590,1.14),(960,565,1.0),.10); mo,ta=moth(i,t,'cap'); f=grey(t,cm); f=fdraw(f,lambda c:(puddle(c,1130,990,150,t),boy(c,850,930,.80,t,poses(t,[(-1,'rest'),(-.5,'hold')]),mo,(.4,-.7),talk=ta*.5),umbrella(c,985,430,1.05,t),pip(c,1185,650,.95,t,0,(-.4,-.8),shadow=935)),cm,rim=((.95,.9,.85),-4,3),tint=(.95,.92,.88)); f=screen(f,lambda c:(c.scale(.6,1.5),rain(c,t,80,2,.7,1100,40))); return screen(f,lambda c:top(c,'Why does it','RAIN?',270,WH,AQ,t,0,100,180))
def s1(t,i):
    a,b=cut(1),cut(2); cm=cam(t,a,b,(960,565,1.0),(960,520,1.08)); mo,ta=moth(i,t,'pip'); f=plate(SKB,cm,.1); f=glow(f,800,480,900,(110,215,255),.8); va=W_(1,'VAPOUR')-.2
    f=fdraw(f,lambda c:(sunny(c,1170,350,85,t),waves(c,800,7,.9,t,(.42,.78,.97),(.14,.46,.80))),cm)
    def d(c):
        for z in range(26):
            p=((t-a)*.33+z*.1307)%1; x=610+((z*131)%690)+26*math.sin(p*9+z); Y=880-760*p; al=.85*math.sin(math.pi*p)*sm(a+.4,a+1.2,t); c.new_path(); c.move_to(x,Y); c.curve_to(x+26,Y-26,x-26,Y-52,x,Y-78); c.set_source_rgba(1,1,1,al); c.set_line_width(11); c.set_line_cap(1); c.stroke()
        waves(c,900,10,1.3,t,(.26,.66,.97),(.05,.30,.70)); waves(c,1000,12,1.6,t,(.15,.52,.90),(.04,.22,.60),.95); u=sm(va,b,t); drip(c,820,lerp(820,470,u),1.0,t,ghost=sm(va,va+.5,t),mood='wow' if t<va+.3 else 'laugh',arms=1); pip(c,1130,640-60*u,1.15,t,mo,(-.8,.1),ta)
    f=fdraw(f,d,cm,rim=((1,.95,.8),-4,3)); return screen(f,lambda c:top(c,'water becomes','VAPOUR',170,WH,AQ,t,va,90,160))
BU=[(660,430,.8),(1250,400,.8),(780,620,.95),(1160,640,.95),(960,330,.6),(1290,760,.8),(640,800,.8),(860,860,.8),(1080,880,.8),(1010,740,.7)]
def s2(t,i):
    a,b=cut(2),cut(3); cm=cam(t,a,b,(960,560,1.12),(960,560,1.0)); f=plate(SKC,cm,.1); dr=W_(2,'TINY')-.4; cl_=W_(2,'CLOUD')-1.1; k=sm(cl_,cl_+.9,t); co=W_(2,'COLD')-.1
    if k>0: f=over(f,cv2.multiply(plate(CW[1],Cam(960,540+300*(1-k)-40,cm.z),.6,cv2.BORDER_CONSTANT),(k,k,k,k)))
    def d(c):
        for z,(x,y,s_) in enumerate(BU*2):
            if z>=10: x,y,s_=1920-x+30,y-70,.45
            y+=14*math.sin(t*2+z); q=sm(dr+.05*z,dr+.3+.05*z,t)
            if q<1: c.new_path(); c.move_to(x,y+34); c.curve_to(x+28,y+10,x-28,y-10,x,y-36); c.set_source_rgba(1,1,1,.85*(1-q)); c.set_line_width(12); c.set_line_cap(1); c.stroke()
            if q>0: buddy(c,x+(6*math.sin(t*38+z) if co<t<dr+.6 else 0),y,s_*back(q),t,z)
    f=fdraw(f,d,cm,rim=((1,.95,.8),-4,3))
    if k>0: f=over(f,cv2.multiply(plate(CW[2],Cam(960,540+330*(1-k),cm.z),1.,cv2.BORDER_CONSTANT),(k,k,k,k)))
    return screen(f,lambda c:(text(c,'BRRR! COLD',540,190,130,AQ,1,.18,scale=pop(t,co)*(1 if t<dr else 0)),top(c,'millions of tiny','DROPS',150,WH,AQ,t,dr,88,160) if dr<t<cl_ else top(c,'make a','CLOUD!',150,WH,WH,t,cl_,88,170) if t>cl_ else 0))
def s3(t,i):
    a,b=cut(3),cut(4); cm=cam(t,a,b,(960,560,1.0),(960,560,1.1)); f=plate(SKC,cm,.1); f=over(f,plate(CGR[0],Cam(960,540,1),.35,cv2.BORDER_CONSTANT)); f=over(f,plate(CGR[1],cm,.6,cv2.BORDER_CONSTANT)); T=[a+.75,W_(3,'BIGGER')-.1,W_(3,'BIGGER',1)-.1]; n=sum(t>q for q in T); sz=[.8,1.15,1.6,2.15]; tl=T[n-1] if n else a-1; s_=lerp(sz[max(0,n-1)],sz[n],back(cl((t-tl)/.35),2.5)) if n else .8; mo,ta=moth(i,t,'pip')
    def d(c):
        if n<3: q=cl((t-(T[n]-.6))/.6); q=q*q; x=lerp(1500 if n%2==0 else 420,960,q); (buddy(c,x,600+20*math.sin(t*5),1.1+.25*n,t,3) if q<1 else None)
        drip(c,960,600,s_*.95,t,rot=.12*math.sin(t*3),mood='wow' if t-tl<.4 else 'laugh' if n<3 else 'happy',arms=1,sq=.22*math.exp(-6*(t-tl))*math.sin(24*(t-tl))); [line(c,[(960+m_*(150+90*s_*.6),600+w*150-60),(960+m_*(190+110*s_*.6),600+w*190-60)],12,(1,1,1,max(0,1-(t-tl)*2.4))) for m_ in(-1,1) for w in(-1,0,1)] if n else None
    f=fdraw(f,d,cm,rim=((1,.95,.85),-4,3)); return screen(f,lambda c:(top(c,'','BUMP!',90,WH,WH,t,T[0]-.1,80,170) if t<T[1] else text(c,'BIGGER' if n<3 else 'BIGGER!',540,200,130 if n<3 else 190,AQ,1,.18,scale=pop(t,T[1] if n<3 else T[2]))))
def s4(t,i):
    a,b=cut(4),cut(5); dn=W_(4,'DOWN')-.1
    if t<dn: 
        cm=cam(t,a,dn,(960,560,1.0),(960,580,1.14)); f=plate(SKG,cm,.1); f=over(f,plate(CGR[0],cm,.35,cv2.BORDER_CONSTANT)); f=over(f,plate(CGR[1],cm,.6,cv2.BORDER_CONSTANT)); g=6*math.sin(t*40); f=fdraw(f,lambda c:([buddy(c,x+g*.6,y+60*sm(a,dn,t),s_*1.35,t,z,'sad') for z,(x,y,s_) in enumerate(BU[:8])],drip(c,960+g,560+110*sm(a,dn,t),1.7,t,mood='scared',arms=.5,look=(0,.8))),cm,rim=((1,.95,.85),-4,3),tint=(.94,.92,.9)); f=over(f,plate(CGR[2],cm,1.,cv2.BORDER_CONSTANT)); return screen(f,lambda c:top(c,'too','HEAVY!',150,WH,(1,.72,.35),t,W_(4,'HEAVY')-.1,90,190))
    q=t-dn; cm=cam(t,dn,b,(960,560,1.0),(960,560,1.1)); f=plate(SKG,cm,.1); f=over(f,plate(CGR[0],Cam(960,540+1100*q,1),.6,cv2.BORDER_CONSTANT)); f=over(f,plate(HB,Cam(960,lerp(-200,430,cl(q/1.4)),1),.5,cv2.BORDER_CONSTANT),tint=(.74,.68,.64)); f=fdraw(f,lambda c:(rain(c,t,130,2,.7,-1500,90),[buddy(c,x+16*math.sin(t*3+z),y+50*math.sin(t*2+z),s_*1.2,t,z) for z,(x,y,s_) in enumerate(BU[:9:2])],drip(c,960+24*math.sin(t*5),600,1.75,t,rot=.16*math.sin(t*6),mood='laugh',arms=1,look=(0,.7))),cm,rim=((.95,.9,.85),-4,3)); return screen(f,lambda c:top(c,'down they','FALL!',150,WH,AQ,t,dn,90,190))
def s5(t,i):
    a=cut(5); cm=cam(t,a,TOTAL,(960,600,1.14),(960,565,1.0)); mo,ta=moth(i,t,'pip'); f=grey(t,cm); sp=S[5]+.02; u=(t-sp)%.95 if t>sp else -1; hop=0 if t<sp-.25 else (260*4*((t-sp+.95)%.95/.95)*(1-((t-sp+.95)%.95)/.95)); 
    def d(c):
        puddle(c,850,985,235,t); boy(c,850,975,.80,t,poses(t,[(0,'cheer')]),.8,(.2,0),hop=hop,shadow=.25)
        if u>=0: r=random.Random(int((t-sp)/.95)+3); [droplet(c,850+vx*u,970+vy*u+1100*u*u,r_,1) for vx,vy,r_ in [(r.uniform(-420,420),-r.uniform(380,900),r.uniform(1.4,3)) for _ in range(30)] if vy*u+1100*u*u<20]
        pip(c,1180,600,1.15,t,mo,(-.7,.5),ta,shadow=950); drip(c,1170,900,.62,t,mood='laugh',arms=1)
    f=fdraw(f,d,cm,rim=((.95,.9,.85),-4,3),tint=(.96,.93,.9)); f=screen(f,lambda c:(c.scale(.6,1.5),rain(c,t,60,2,.6,1100,40))); return screen(f,lambda c:top(c,'puddle time!','SPLASH!',240,WH,AQ,t,a+.1,92,170))
P='pop'; SFX=[(P,.05,.3),(P,W_(1,'VAPOUR')-.2,.28),(P,W_(2,'COLD')-.1,.28)]+[('drip',W_(2,'TINY')-.4+.08*z,.25) for z in range(8)]+[(P,W_(2,'CLOUD')-1.1,.28),('drip',cut(3)+.75,.45),('drip',W_(3,'BIGGER')-.1,.5),('drip',W_(3,'BIGGER',1)-.1,.55),(P,W_(4,'HEAVY')-.1,.28),(P,W_(4,'DOWN')-.1,.28)]+[('splash',S[5]+.02+.95*z,.45) for z in range(3)]
if __name__=='__main__': ep.main([(0,s0)]+[(cut(k),globals()[f's{k}']) for k in range(1,6)],SFX,bright=(s1,))
