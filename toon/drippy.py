"""LOOPS (see LOOPS.md). Main loop: where does the rain go?
line | opens | closes
0  | MAIN: where does the rain go? |
1  | where does Drippy live? |
2  | LONG: how will Drippy get back home? | in a cloud
4  | where did Drippy land? | 5: on a mountain
7  | reminder: home is far away. Where does the river go? | 8: to the sea
9  | what does the sun do to Drippy? |
10 | invisible: where did Drippy go? | 11: up, into a new cloud
12 | | LONG: back home
13 | | MAIN: down, along, and up again (the water cycle)
15 | the child's task |
"""
import ep; from ep import *; import sets,props; from props import *
L=[('cap',"Hello, explorers! Where does the rain go? Here is a story about a little raindrop named Drippy."),('pip',"A raindrop? Where does Drippy live?"),('cap',"Drippy lives high up in a fluffy white cloud, together with millions of tiny friends. But raindrops fall! How will Drippy ever get back home?"),
('cap',"One day, the cloud grew heavy and grey. Drippy felt a wiggle, and then whoosh! Down they all fell, as rain."),('pip',"Wheee! Where did Drippy land?"),('cap',"Plop! On top of a mountain. Drippy slid down a tiny stream, past rocks and flowers."),
('cap',"The stream joined a bigger stream, and then a wide, shining river. Drippy floated along, giggling all the way."),('pip',"But home is so far away now! Where does the river go?"),('cap',"All the way to the big blue sea! Now Drippy was one tiny drop in a giant ocean."),
('cap',"But then the sun came out, warm and bright. The sun heated the water, and Drippy turned into an invisible gas, called water vapour."),('pip',"Invisible? So where did Drippy go?"),('cap',"Up, up, up Drippy floated, into the cold sky. There, the vapour cooled down and turned back into tiny drops, and made a new cloud."),
('pip',"So Drippy is back home!"),('cap',"Yes! The rain goes down, along, and up again. This journey is called the water cycle, and it never stops. The water you drink today has travelled around the world many times."),('cap',"Here are three words to learn. Evaporate, when water turns into vapour. Condense, when vapour turns back into drops. And cycle, something that goes round and round."),
('pip',"Your challenge is to look at the sky today, and find a cloud that looks like an animal!"),('cap',"Thanks for listening. See you next time!")]
ep.load('drippy_the_raindrop_v6',L,lead=.35); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
BLU=(.35,.72,1.)
# ---------- Drippy ----------
def drip(c,x,y,s,t,rot=0.,a=1.,mood='happy',look=(0,0),arms=0.,ghost=0.,sq=0.,talk=0.,sweat=False):
    if a<=.01 or s<=.01: return
    q=1+.03*math.sin(t*4)+sq; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s/q,s*q); al=a*(1-.72*ghost); c.set_line_join(1)
    for e in(-1,1):
        u=lerp(.6,-1.05,arms)+.3*math.sin(t*(7 if arms>.5 else 2.5)+e); line(c,[(e*64,30),(e*(64+44*math.cos(u)),30+44*math.sin(u))],14,INK+(al,)); disc(c,e*(64+44*math.cos(u)),30+44*math.sin(u),10,INK+(al,))
    if ghost<.5: [line(c,[(e*26,96),(e*30,122+4*math.sin(t*5+e)),(e*44,124+4*math.sin(t*5+e))],13,INK+(al,)) for e in(-1,1)]
    P=lambda:(c.new_path(),c.move_to(6,-150),c.curve_to(14,-96,88,-46,88,28),c.curve_to(88,78,48,106,0,106),c.curve_to(-48,106,-88,78,-88,28),c.curve_to(-88,-46,-22,-80,6,-150),c.close_path())
    P(); c.set_source(rad(-30,-14,6,0,20,135,(0,(.80,.95,1,al)),(.4,(.38,.74,1,al)),(1,(.07,.36,.86,al)))); c.fill_preserve(); c.set_source_rgba(*INK,a*(1-.45*ghost)); c.set_line_width(11); 
    if ghost>.4: c.set_dash([16,14],t*30)
    c.stroke(); c.set_dash([]); c.save(); P(); c.clip(); c.set_source(rad(40,74,4,40,74,60,(0,(.75,.95,1,.55*al)),(1,(.75,.95,1,0)))); c.paint(); c.restore()
    c.save(); c.translate(-42,-16); c.rotate(.45); c.scale(.45,1); c.new_path(); c.arc(0,0,24,0,7); c.set_source_rgba(1,1,1,.75*al); c.fill(); c.restore(); disc(c,-54,26,6,(1,1,1,.7*al))
    fa=a*(1-.25*ghost); lx,ly=look; bl=(t+x*.003)%2.9<.12
    for e in(-1,1):
        X,Y=e*29+lx*9,20+ly*7
        if bl or mood=='sleep': line(c,[(X-10,Y),(X+10,Y)],7,INK+(fa,))
        else: disc(c,X,Y,18,(1,1,1,fa),5); disc(c,X+lx*6,Y+ly*6,9.5,INK+(fa,)); disc(c,X+lx*6+3,Y+ly*6-4,3.4,(1,1,1,fa))
        disc(c,e*56+lx*5,44,11,(1,.52,.62,.6*fa))
    X=lx*8; c.set_source_rgba(*INK,fa)
    if mood in('wow','scared') or talk>.2: h=13 if mood=='wow' else 10+8*talk; c.save(); c.translate(X,58); c.scale(1,h/12); disc(c,0,0,11,(.35,.05,.10,fa),6); c.restore()
    elif mood=='laugh': c.new_path(); c.arc(X,50,19,0,math.pi); c.close_path(); c.set_source_rgba(.4,.06,.1,fa); c.fill_preserve(); c.set_source_rgba(*INK,fa); c.set_line_width(6); c.stroke()
    elif mood=='worry': c.new_path(); c.arc(X,70,14,1.15*math.pi,1.85*math.pi); c.set_line_width(7); c.stroke()
    else: c.new_path(); c.arc(X,46,17,.12*math.pi,.88*math.pi); c.set_line_width(7); c.set_line_cap(1); c.stroke()
    c.restore()
def droplet(c,x,y,s,a=1,rot=0): c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.new_path(); c.move_to(0,-15); c.curve_to(3,-7,10,-2,10,5); c.curve_to(10,15,-10,15,-10,5); c.curve_to(-10,-2,-3,-7,0,-15); c.set_source_rgba(.42,.76,1,a); c.fill_preserve(); c.set_source_rgba(.08,.30,.65,a); c.set_line_width(2.6); c.stroke(); disc(c,-3,4,2.6,(1,1,1,.8*a)); c.restore()
def buddy(c,x,y,s,t,z,mood='happy'): 
    droplet(c,x,y,s*4.6); [disc(c,x+e*12*s,y+20*s*1.0,4.6*s,INK) for e in(-1,1)]; c.new_path(); c.arc(x,y+27*s,8*s,.1*math.pi,.9*math.pi) if mood=='happy' else c.arc(x,y+38*s,7*s,1.1*math.pi,1.9*math.pi); c.set_source_rgb(*INK); c.set_line_width(3.4*s); c.stroke()
# ---------- sets ----------
SKB=sky((0,hx('2a78dc')),(.55,hx('86c6f7')),(1,hx('e3f5ff'))); SKG=sky((0,hx('2b3450')),(.6,hx('5d6c8c')),(1,hx('93a3bb'))); SKC=sky((0,hx('0f2f80')),(.6,hx('3f80d0')),(1,hx('a8d6f2')))
def cloudsea(lit,sh,seed=3):  # inside / on top of a big cloud
    out=[]
    for z,(yb,s_) in enumerate(((560,1.7),(800,2.2),(1060,2.6))): r=random.Random(seed+z); out.append(cloud_layer([(x+r.uniform(-60,60),yb+r.uniform(-40,40),s_*r.uniform(.8,1.15),.97) for x in range(-200,2300,290)],mix(lit,sh,.24*(2-z)),sh,seed+z))
    return out
CW=cloudsea((1,1,1),(.70,.82,.96)); CGR=cloudsea((.62,.67,.78),(.33,.38,.52),8); CP=cloudsea((1,.93,.97),(.72,.72,.95),12)
def hills_plate(river):
    r=random.Random(21); b=L2(); c=b.c; pts=[(-240,640),(60,430),(330,600),(620,300),(860,520),(1150,250),(1500,560),(1780,380),(2160,620),(2160,1215),(-240,1215)]; c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source(lin(0,250,0,900,(0,hx('8a9ecb')),(1,hx('c4d8ea')))); c.fill()
    for (px,py) in((60,430),(620,300),(1150,250),(1780,380)): c.new_path(); c.move_to(px,py-3); c.line_to(px+90,py+86); c.line_to(px+48,py+72); c.line_to(px+12,py+108); c.line_to(px-26,py+74); c.line_to(px-80,py+88); c.close_path(); c.set_source_rgb(1,1,1); c.fill()
    m=L2(); c=m.c; f=ridge(c,700,34,1.8,hx('9fd67a'),hx('4ea65a'),(1,1,.8,.5)); [sets.tree(c,x,f(x)+6,r.uniform(.7,1.25),(.10,.38,.24),(.48,.78,.38),r) for x in [r.uniform(-240,2160) for _ in range(24)]]; return b.arr().copy(),m.arr().copy()
HB,HM=hills_plate(True)
def slope():
    l=L2(); c=l.c; f=lambda x:300+.36*(x+240)+16*math.sin(x/90); c.new_path(); c.move_to(-240,1300); [c.line_to(x,f(x)) for x in range(-240,2170,10)]; c.line_to(2160,1300); c.close_path(); c.set_source(lin(0,250,400,1300,(0,hx('9ad468')),(1,hx('2f8a4a')))); c.fill(); r=random.Random(4)
    for _ in range(3000): x=r.uniform(-240,2160); y=f(x)+(r.random()**.7)*900; q=10+18*r.random(); c.set_source_rgb(*mix((.62,.84,.38),(.18,.52,.28),r.random())); c.move_to(x-3,y); c.line_to(x+r.uniform(-7,7),y-q); c.line_to(x+3,y); c.fill()
    g=lambda x:f(x)+185+26*math.sin(x/130)     # stream centre line
    for w,col in((150,(.36,.27,.22)),(132,(.62,.52,.42)),(112,(.22,.60,.95))): c.new_path(); [c.line_to(x,g(x)) for x in range(-260,2190,10)]; c.set_source_rgb(*col); c.set_line_width(w); c.stroke()
    for _ in range(46):
        x=r.uniform(-240,2160); y=g(x)+r.choice((-1,1))*r.uniform(74,104); q=r.uniform(14,36); c.save(); c.translate(x,y); c.scale(1,.72); c.set_source(rad(-q*.3,-q*.4,1,0,0,q,(0,(.80,.82,.88)),(1,(.42,.45,.55)))); c.arc(0,0,q,0,7); c.fill_preserve(); c.set_source_rgba(.15,.17,.25,.8); c.set_line_width(4); c.stroke(); c.restore()
    for _ in range(90):
        x=r.uniform(-240,2160); y=f(x)+r.uniform(14,560)
        if abs(y-g(x))<112: continue
        q=r.uniform(6,12); col=hx(r.choice(['ff7ba5','ffe066','ffffff','c58cff','ff9a5e']))[:3]; c.set_source_rgb(.2,.5,.25); c.set_line_width(3.5); c.move_to(x,y+q*3.2); c.line_to(x,y); c.stroke(); [disc(c,x+q*1.1*math.cos(z*1.257),y+q*1.1*math.sin(z*1.257),q*.85,col) for z in range(5)]; disc(c,x,y,q*.7,(1,.8,.2))
    return l.arr().copy(),f,g
SLP,SF,SG=slope()
def day(t,cm,k=0.,sun=(1540,160)):
    f=plate(SKB,cm,.1) if k<=0 else cv2.addWeighted(plate(SKB,cm,.1),1-k,plate(SKG,cm,.1),k,0); x,y=cm.pt(*sun,.15)
    if k<.6: f=glow(f,x,y,620,(150,225,255),.6*(1-k))
    return over(f,plate(CL,Cam(cm.cx-t*9,cm.cy,cm.z),.25,cv2.BORDER_CONSTANT),tint=(1-.3*k,1-.35*k,1-.4*k))
def waves(c,y,a,sp,t,c1,c2,al=1.,cres=True):
    g=lambda x:y+a*math.sin(x*.011+t*sp)+a*.5*math.sin(x*.023-t*sp*1.3); c.new_path(); c.move_to(-400,1400); [c.line_to(x,g(x)) for x in range(-400,2330,16)]; c.line_to(2330,1400); c.close_path(); c.set_source(lin(0,y,0,1150,(0,c1+(al,)),(1,c2+(al,)))); c.fill()
    if cres: c.new_path(); [c.line_to(x,g(x)) for x in range(-400,2330,16)]; c.set_source_rgba(.85,.97,1,.75); c.set_line_width(5); c.stroke()
RB_=((1,.95,.8),-4,3)
def rain(c,t,n=90,seed=1,a=.8,v=1500,ln=60):
    r=random.Random(seed); c.set_line_cap(1)
    for _ in range(n): x=r.uniform(-100,2100); y=(r.random()*1300+t*v*r.uniform(.8,1.2))%1300-110; c.move_to(x,y); c.line_to(x-7,y+ln); c.set_source_rgba(.72,.88,1,a*r.uniform(.4,1)); c.set_line_width(r.uniform(3,6)); c.stroke()
def puffs(f,P,cm,ds,tint=None,dx=0):
    for q,d in zip(P,ds): f=over(f,plate(q,Cam(cm.cx+dx*d,cm.cy,cm.z),d,cv2.BORDER_CONSTANT),tint=tint)
    return f
# ---------- scenes ----------
def s0(t,i):
    a,b=cut(0),cut(1); st=W_(0,'STORY')-.2; dr=W_(0,'RAINDROP')-.2; cm=cam(t,a,b,(930,560,1.04),(1010,555,1.18)); mo,ta=moth(i,t,'cap'); f=wood(t,cm,0,0,(1500,150))
    def d(c):
        boy(c,560,930,.92,t,poses(t,[(0,'wave'),(st,'both'),(dr,'pointup')]),mo,(.2,0) if t<st else (.9,-.3),talk=ta*.5); pip(c,1590,560,1.12,t,0,(-.9,-.2),shadow=935); k=pop(t,st,.5)
        if k>0:   # a story book opens and Drippy jumps out
            X,Y=1110,800; c.save(); c.translate(X,Y); c.scale(k,k); c.set_line_join(1)
            for e in(-1,1): c.new_path(); c.move_to(0,10); c.curve_to(e*70,-36,e*180,-30,e*240,-4); c.line_to(e*240,110); c.curve_to(e*180,84,e*70,80,0,122); c.close_path(); c.set_source_rgb(*hx('d9534a')[:3]); c.set_line_width(20); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.new_path(); c.move_to(0,-2); c.curve_to(e*70,-48,e*170,-42,e*224,-18); c.line_to(e*224,88); c.curve_to(e*170,66,e*70,62,0,104); c.close_path(); c.set_source(lin(0,0,e*224,0,(0,(.86,.82,.74)),(.2,(1,.98,.92)),(1,(1,.98,.92)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke(); [line(c,[(e*40,14+z*24-12),(e*195,4+z*24-6)],5,(.6,.66,.78)) for z in range(3)]
            c.restore()
    wh=W_(0,'WHERE')-.1; c=LA.clear(); w=random.Random(6)   # rain falls behind them and vanishes: the picture opens the main loop
    for _ in range(34):
        x,y0,sp=w.uniform(0,1920),w.uniform(0,900),w.uniform(620,900); y=-60+(t-wh)*sp-y0
        if t>wh and -60<y<930 and t<st+.9: droplet(c,x,y,2.0,.95*(1-sm(st+.4,st+.9,t)))
    f=over(f,LA.arr())
    f=fdraw(f,d,cm,rim=RM); k=pop(t,st)
    if k>0: x,y=cm.pt(1110,760); f=glow(f,x,y-60,520*k,(150,225,255),.6)
    def e(c): 
        q=back(cl((t-dr)/.6)); drip(c,1110,lerp(790,560,q),.95*cl((t-dr)/.3),t,arms=1,mood='laugh',sq=.18*math.exp(-4*max(0,t-dr-.4))*math.sin(18*(t-dr))); r=random.Random(3); [disc(c,1110+260*math.cos(u)*p,740-300*abs(math.sin(u))*p,7*(1-p)+1,(1,.95,.5,1-p)) for u,p in [(r.uniform(0,6.28),(t*.7+r.random())%1) for _ in range(22)]] if k>0 else 0
        label(c,'DRIPPY',1110,385,84,BLU,t,W_(0,'DRIPPY')-.1)
    f=fdraw(f,e,cm,rim=RB_); wh=W_(0,'WHERE')-.1; c=LA.clear()
    label(c,'WHERE DOES THE RAIN GO?',960,150,112,(1,.86,.25),t,wh+.15,st-.1); return over(f,LA.arr())
def s1(t,i): a,b=cut(1),cut(2); cm=cam(t,a,b,(1200,530,1.4),(1220,520,1.55)); mo,ta=moth(i,t,'pip'); f=wood(t,cm,0,0,(1500,150)); return fdraw(f,lambda c:(drip(c,1000,560,1.0,t,arms=.2,look=(.8,-.1)),pip(c,1420,520,1.45,t,mo,(-.9,.1),ta)),cm,rim=RM)
def cloudhome(t,cm,P,k,fn,tint=None,sk=None): f=sk if sk is not None else day(t,cm,k); f=over(f,plate(P[0],Cam(cm.cx+t*4,cm.cy,cm.z),.35,cv2.BORDER_CONSTANT),tint=tint); f=over(f,plate(P[1],Cam(cm.cx-t*6,cm.cy,cm.z),.6,cv2.BORDER_CONSTANT),tint=tint); f=fdraw(f,fn,cm,rim=RB_); return over(f,plate(P[2],cm,1.,cv2.BORDER_CONSTANT),tint=tint)
BUD=[(260,560,.8),(480,690,.95),(1420,690,.95),(1660,540,.8),(720,420,.6),(1230,400,.6),(380,360,.5),(1560,330,.5),(980,300,.45),(130,740,.8),(1790,730,.85),(1080,760,.8),(840,770,.8)]
def s2(t,i):
    a,b=cut(2),cut(3); fr=W_(2,'MILLIONS')-.3; cm=cam(t,a,b,(960,600,1.32),(960,540,1.0))
    def d(c): [buddy(c,x+12*math.sin(t*1.4+z),y+16*math.sin(t*2+z*1.3)-34*abs(math.sin(t*4+z))*(1 if t>fr else 0),s_*pop(t,fr-.5+.09*z,.4)+.001,t,z) for z,(x,y,s_) in enumerate(BUD)]; drip(c,960,560+10*math.sin(t*2),1.35,t,arms=1 if t>fr else .1,mood='laugh' if t>fr else 'happy',look=(.4*math.sin(t*1.3),0))
    f=cloudhome(t,cm,CW,0,d); c=LA.clear(); label(c,'BACK HOME?',960,130,124,(1,.86,.25),t,W_(2,'HOME')-.45); return over(f,LA.arr())
def s3(t,i):
    a,b=cut(3),cut(4); gy=W_(3,'HEAVY')-.3; wg=W_(3,'WIGGLE')-.3; wh=W_(3,'WHOOSH')-.05; k=sm(a+.3,W_(3,'GREY')+.3,t)
    if t<wh:
        sk=sm(wg,wg+.2,t); cm=cam(t,a,wh,(960,560,1.05),(960,560,1.3)); cm.cx+=9*math.sin(t*47)*sk; cm.cy+=7*math.sin(t*39)*sk; f=day(t,cm,k); tn=(1,1,1)
        def d(c): [buddy(c,x+12*math.sin(t*1.4+z)+7*math.sin(t*40+z)*sk,y+16*math.sin(t*2+z*1.3),s_*(1+.18*k),t,z,'happy' if k<.6 else 'sad') for z,(x,y,s_) in enumerate(BUD)]; drip(c,960+9*math.sin(t*44)*sk,560,1.35*(1+.12*k),t,rot=.09*math.sin(t*36)*sk,mood='happy' if k<.5 else 'worry' if t<wg else 'scared',look=(.6*math.sin(t*3),.2),arms=sk)
        F=[]
        for P in((CW,CGR)): F.append(P)
        g=f.copy()
        for q,dd in((0,.35),(1,.6)): A,B=[plate(P[q],cm,dd,cv2.BORDER_CONSTANT) for P in(CW,CGR)]; g=over(g,cv2.addWeighted(A,1-k,B,k,0))
        g=fdraw(g,d,cm,rim=RB_,tint=(1-.12*k,1-.16*k,1-.2*k)); A,B=[plate(P[2],cm,1.,cv2.BORDER_CONSTANT) for P in(CW,CGR)]; return over(g,cv2.addWeighted(A,1-k,B,k,0))
    cm=cam(t,wh,b,(960,540,1.0),(960,540,1.12)); f=plate(SKG,cm,.1); q=t-wh; f=over(f,plate(CGR[1],Cam(960,540+900*q,1),.6,cv2.BORDER_CONSTANT)); f=over(f,plate(HB,Cam(960,lerp(-60,420,cl(q/3)),1),.5,cv2.BORDER_CONSTANT),tint=(.72,.66,.62)); r=random.Random(5)
    def d(c): rain(c,t,110,2,.55,-1500*-1,80); [buddy(c,x+20*math.sin(t*3+z),(y-900*q*.18+r.random()*0+60*math.sin(t*2+z)),s_*.8,t,z) for z,(x,y,s_) in enumerate(BUD) if z%2==0]; [line(c,[(960+x,250-y),(960+x,120-y)],9,(1,1,1,.7)) for x,y in((-120,0),(-50,-60),(60,-40),(130,20))]; drip(c,960+30*math.sin(t*5),560,1.4,t,rot=.16*math.sin(t*6),mood='scared' if q<.6 else 'laugh',arms=1,look=(0,.8))
    return fdraw(f,d,cm,rim=((.95,.9,.8),-4,3),tint=(.96,.93,.9))
def s4(t,i):
    a,b=cut(4),cut(5); cm=cam(t,a,b,(960,560,1.02),(960,560,1.14)); mo,ta=moth(i,t,'pip'); f=plate(SKG,cm,.1); f=over(f,plate(CGR[0],Cam(960,900,1),.35,cv2.BORDER_CONSTANT)); f=over(f,plate(HB,cm,.45),tint=(.78,.72,.68)); f=over(f,plate(HM,cm,.75),tint=(.72,.70,.64))
    def d(c): 
        rain(c,t,70,3,.6); pip(c,1010+90*math.sin(t*2.4),470,1.7,t,mo,(-.4,.5),ta,rot=10*math.sin(t*3)); drip(c,560,lerp(200,560,cl((t-a)/(b-a))),.95,t,rot=.2*math.sin(t*5),mood='laugh',arms=1)
        x,y=1010+90*math.sin(t*2.4),430; c.save(); c.translate(x+20,y-210); c.rotate(.12*math.sin(t*3)); line(c,[(0,-60),(0,150)],16,INK); line(c,[(0,-60),(0,150)],6,(.9,.9,.95)); c.new_path(); c.move_to(-190,20); c.curve_to(-180,-150,180,-150,190,20); [c.curve_to(190-e*76-10,-14,190-e*76-66,-14,190-(e+1)*76,20) for e in range(5)]; c.close_path(); c.set_source(lin(-190,0,190,0,(0,hx('ff8aa8')),(1,hx('d93a6a')))); c.set_line_join(1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke(); c.restore()
    return fdraw(f,d,cm,rim=((.95,.9,.8),-4,3))
def flowlines(c,t,g,x0,x1,n=16,v=330,col=(.80,.95,1),amp=40):
    r=random.Random(6)
    for _ in range(n): x=(r.uniform(0,x1-x0)+t*v*r.uniform(.8,1.2))%(x1-x0)+x0; o=r.uniform(-amp,amp); p=[(x+z*14,g(x+z*14)+o) for z in range(r.randint(4,9))]; line(c,p,6,col+(.75,))
def s5(t,i):
    a,b=cut(5),cut(6); pl=W_(5,'PLOP'); sl=W_(5,'SLID')-.3; u=sm(sl,b+.4,t); x=lerp(330,1250,u) if t>sl else 330; y=SG(x)-52; q=t-pl; cm=Cam(max(700,x+20)+5*math.sin(t),min(785,y-165)+4*math.sin(t*1.3),1.28*(1+.05*math.exp(-5*(t-a)))); f=day(t,cm,.35*(1-sm(a,b,t))); f=over(f,plate(HB,cm,.4)); f=over(f,plate(SLP,cm,1.)); mo,ta=moth(i,t,'cap')
    def d(c):
        flowlines(c,t,SG,-240,2160)
        if q<.12: drip(c,330,lerp(y-520,y,cl((q+.32)/.4)),.8,t,mood='scared',arms=1)
        else: drip(c,x,y+(0 if t<sl else 10*math.sin(t*8)),.8,t,rot=.30*sm(sl,sl+.3,t)+.08*math.sin(t*7),mood='laugh' if t>sl else 'wow',arms=1 if t>sl else .4,sq=-.30*math.exp(-6*(q-.12))*math.cos(16*(q-.12)),look=(.6,.2) if t>sl else (0,0))
        if .08<q<1.1: r=random.Random(2); [droplet(c,330+vx*q,y+60+vy*q+900*q*q,1.6) for vx,vy in [(r.uniform(-330,330),-r.uniform(300,640)) for _ in range(16)]]
        if t>sl: r=random.Random(int(t*12)); [droplet(c,x-60-r.uniform(0,60),y+50-r.uniform(0,50),r.uniform(.8,1.5),.9) for _ in range(6)]
    f=fdraw(f,d,cm,rim=RB_); c=LA.clear(); 
    if q<1.4: label(c,'PLOP!',lerp(1000,1000,0),200,170,BLU,t,pl)
    return over(f,LA.arr())
def s6(t,i):
    a,b=cut(6),cut(7); rv=W_(6,'RIVER')-.3; gi=W_(6,'GIGGLING')-.2; cm=cam(t,a,b,(900,560,1.05),(1010,570,1.17)); mo,ta=moth(i,t,'cap'); f=day(t,cm); f=over(f,plate(HB,Cam(cm.cx+(t-a)*30,cm.cy+60,cm.z),.35)); f=over(f,plate(HM,Cam(cm.cx+(t-a)*26,cm.cy,cm.z),.65)); w=sm(a+.6,rv+.6,t); y0=lerp(850,770,w); x=lerp(520,1240,sm(a,b,t))
    def d(c): c.new_path(); c.rectangle(-400,y0-14,2800,60); c.set_source_rgb(.80,.68,.46); c.fill(); waves(c,y0,7+7*w,1.6,t,(.36,.74,1.),(.08,.38,.82)); [disc(c,(z*173+t*260)%2500-260,y0+60+(z*47)%240,3+z%3*2,(1,1,1,.5)) for z in range(26)]
    f=fdraw(f,d,cm)
    def e(c):
        r=random.Random(8); [droplet(c,(z*260+t*190)%2500-260,y0+10*math.sin(t*3+z)-4,2.2) for z in range(9)]; drip(c,x,y0-34+12*math.sin(t*3.4),1.1,t,rot=.14*math.sin(t*2.6),mood='laugh',arms=1 if t>gi else .3,look=(.7,0)); pip(c,x+330,430+30*math.sin(t*2),1.05,t,0,(-.8,.6))
        # a little paper-style raft of leaves for fun
        [leaf(c,(z*700+t*215)%2700-300,y0+16+8*math.sin(t*2.4+z),.26,1.5+.1*math.sin(t*2+z),GRN) for z in range(3)]
    f=fdraw(f,e,cm,rim=RB_); f=fdraw(f,lambda c:waves(c,y0+58,9,2.0,t,(.28,.66,.97),(.05,.30,.72),.80),cm); c=LA.clear(); label(c,'stream',560,150,96,(.70,.92,1),t,a+.5,rv); label(c,'RIVER',960,150,140,(.55,.84,1),t,rv,gi+.6); 
    if t>gi: [text(c,'hee hee!',620+z*560,190+z*70,64,(1,1,1),1-sm(1.2,1.8,(t-gi)),.2,scale=pop(t,gi+z*.3)) for z in range(2)]
    return over(f,LA.arr())
def s7(t,i):
    a,b=cut(7),cut(8); cm=cam(t,a,b,(1000,520,1.3),(1050,510,1.45)); mo,ta=moth(i,t,'pip'); f=day(t,cm); f=over(f,plate(HB,cm,.35)); f=over(f,plate(HM,cm,.65)); f=fdraw(f,lambda c:waves(c,735,10,1.6,t,(.36,.74,1.),(.08,.38,.82)),cm); return fdraw(f,lambda c:(drip(c,780,650+10*math.sin(t*3),1.0,t,look=(.8,-.5),mood='happy'),pip(c,1200,500,1.45,t,mo,(-.5,.4),ta)),cm,rim=RB_)
def ocean(t,cm,k=1.,sun=None):
    f=day(t,cm,0,sun or (1540,160)); 
    if sun: x,y=cm.pt(*sun,.15); f=glow(f,x,y,520,(120,215,255),.8)
    return fdraw(f,lambda c:(waves(c,560,6,.8,t,(.42,.78,.97),(.14,.46,.80)),waves(c,625,9,1.,t,(.30,.68,.95),(.09,.38,.76))),cm)
def fish(c,x,y,s,t,col,d=1):
    c.save(); c.translate(x,y+10*math.sin(t*2+x)); c.scale(s*d,s); c.set_line_join(1); w=.5*math.sin(t*9+x); c.new_path(); c.move_to(-52,0); c.line_to(-98,-34+20*w); c.line_to(-88,0); c.line_to(-98,34+20*w); c.close_path(); c.set_source_rgb(*mix(col,(0,0,.2),.25)); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.new_path(); c.move_to(-60,0); c.curve_to(-30,-52,40,-48,66,0); c.curve_to(40,48,-30,52,-60,0); c.close_path(); c.set_source(lin(0,-45,0,45,(0,mix(col,(1,1,1),.4)),(1,mix(col,(0,0,.2),.2)))); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); disc(c,34,-9,11,(1,1,1),5); disc(c,37,-8,5,INK); c.new_path(); c.arc(46,10,9,.2*math.pi,.8*math.pi); c.set_line_width(4); c.stroke(); c.restore()
def s8(t,i):
    a,b=cut(8),cut(9); nw=W_(8,'NOW')-.2; k=sm(nw,b-.3,t); cm=cam(t,a,b,(960,600,1.45),(960,540,1.0)); f=ocean(t,cm); 
    def d(c): 
        for z in range(3): waves(c,(700,790,900)[z],(12,15,18)[z],(1.2,1.45,1.7)[z],t,((.30,.72,.98),(.22,.62,.95),(.15,.52,.90))[z],((.06,.34,.74),(.05,.28,.68),(.04,.22,.60))[z],(1,.94,.90)[z]); (drip(c,960,lerp(672,735,k)+12*math.sin(t*2.2),lerp(1.25,.62,k),t,rot=.1*math.sin(t*1.8),mood='wow' if t<nw else 'happy',arms=.8 if t<nw else .3,look=(.5*math.sin(t*2),-.2)) if z==0 else None)
        fish(c,(300+(t-a)*190)%2300-150,1000,.95,t,(1,.62,.2)); fish(c,2050-((t-a)*150)%2300,935,.75,t,(.95,.40,.55),-1)
        x=1500; y=640+max(0,1)*0; u=((t-a)*.42)%1; X,Y=1700-560*u,860-330*4*u*(1-u); an=math.atan2(-330*4*(1-2*u),-560)
        if u<.98: c.save(); c.translate(X,Y); c.rotate(an+math.pi); c.scale(-1,1); c.scale(.95,.95); c.set_line_join(1); c.new_path(); c.move_to(120,8); c.curve_to(70,-62,-60,-62,-130,-6); c.line_to(-186,-42); c.line_to(-172,4); c.line_to(-190,44); c.line_to(-128,16); c.curve_to(-60,52,60,48,120,8); c.close_path(); c.set_source(lin(0,-50,0,45,(0,hx('6f9be0')),(.55,hx('86b2ee')),(.62,hx('eef6ff')),(1,hx('dcebfa')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.new_path(); c.move_to(-10,-50); c.line_to(-46,-96); c.line_to(-52,-44); c.close_path(); c.set_source_rgb(*hx('5d8ad2')[:3]); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); disc(c,72,-10,7,INK); c.restore()
    f=fdraw(f,d,cm,rim=RB_); f=fdraw(f,lambda c:waves(c,880,16,1.7,t,(.15,.52,.90),(.04,.22,.60),.72),cm); c=LA.clear(); label(c,'THE BIG BLUE SEA',960,150,118,(.55,.86,1),t,W_(8,'BIG')-.1); return over(f,LA.arr())
def sunny(c,x,y,r,t,k=1):
    for j in range(12): u=j*math.pi/6+t*.35; c.save(); c.translate(x,y); c.rotate(u); q=r*(1.5+.1*math.sin(t*4+j)); c.new_path(); c.move_to(q,0); c.line_to(r*1.14,-r*.17); c.line_to(r*1.14,r*.17); c.close_path(); c.set_source_rgb(1,.74,.18); c.set_line_join(1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke(); c.restore()
    disc(c,x,y,r,(1,.85,.25),9); c.set_source(rad(x-r*.3,y-r*.3,0,x,y,r*.95,(0,(1,1,.8,.8)),(1,(1,.6,.1,.4)))); c.new_path(); c.arc(x,y,r*.95,0,7); c.fill(); [disc(c,x+e*r*.34,y-r*.06,r*.10,INK) for e in(-1,1)]; [disc(c,x+e*r*.56,y+r*.20,r*.13,(1,.45,.35,.6)) for e in(-1,1)]; c.new_path(); c.arc(x,y+r*.10,r*.30,.1*math.pi,.9*math.pi); c.set_source_rgb(*INK); c.set_line_width(r*.075); c.set_line_cap(1); c.stroke()
def s9(t,i):
    a,b=cut(9),cut(10); he=W_(9,'HEATED')-.3; tr=W_(9,'TURNED')-.2; iv=W_(9,'INVISIBLE'); g=sm(tr,iv+.7,t); cm=cam(t,a,b,(980,560,1.05),(940,500,1.24)); sy=lerp(900,215,back(cl((t-a)/1.3),.7)); f=day(t,cm,0,(1420,150)); f=glow(f,*cm.pt(1420,sy,.6),760,(90,200,255),.75); c0=cm
    c=LA.clear(); z_,tx,ty=cm.m(.6); c.translate(tx,ty); c.scale(z_,z_); sunny(c,1420,sy,118,t); f=over(f,LA.arr()); f=fdraw(f,lambda c:(waves(c,560,6,.8,t,(.42,.78,.97),(.14,.46,.80)),waves(c,640,9,1.,t,(.30,.68,.95),(.09,.38,.76))),cm)
    y=lerp(715,410,sm(tr+.2,b+.2,t))+12*math.sin(t*2.4)
    def d(c):
        waves(c,790,13,1.4,t,(.26,.66,.97),(.05,.30,.70)) if g>.15 else None; drip(c,800,y,1.25,t,rot=.12*math.sin(t*2),mood='happy' if t<he else 'wow' if t<iv else 'laugh',ghost=g,look=(.8,-.5) if t<tr else (0,-.2),arms=0 if t<he else .7)
        if t>he: 
            for z in range(16): p=((t-he)*.45+z*.137)%1; x=520+((z*131)%640)+22*math.sin(p*9+z); Y=780-420*p; al=.65*math.sin(math.pi*p)*sm(he,he+.6,t); c.new_path(); c.move_to(x,Y); c.curve_to(x+20,Y-20,x-20,Y-40,x,Y-60); c.set_source_rgba(1,1,1,al); c.set_line_width(9); c.set_line_cap(1); c.stroke()
        if g<=.15: waves(c,790,13,1.4,t,(.26,.66,.97),(.05,.30,.70),.86)
        waves(c,890,16,1.7,t,(.15,.52,.90),(.04,.22,.60),.95)
        if t>he-.4 and g<1: [line(c,[(1320-40*z*0-(p*420),330+p*330+z*46-90),(1320-(p*420)-52,330+p*330+z*46-90+42)],12,(1,.86,.35,.9*math.sin(math.pi*p))) for z in range(4) for p in [((t*.8+z*.25)%1)]]
    f=fdraw(f,d,cm,rim=RB_); c=LA.clear(); label(c,'WATER VAPOUR',760,130,116,(1,1,1),t,W_(9,'VAPOUR')-.35); return over(f,LA.arr())
def s10(t,i): a,b=cut(10),cut(11); cm=cam(t,a,b,(960,520,1.15),(960,510,1.35)); mo,ta=moth(i,t,'pip'); f=ocean(t,cm,sun=(1500,170)); return fdraw(f,lambda c:(drip(c,640,480-60*(t-a),1.2,t,ghost=1,mood='laugh',arms=1,look=(.6,0)),pip(c,1180,520,1.8,t,max(mo,.5),(-.9,-.2),ta)),cm,rim=RB_)
def s11(t,i):
    a,b=cut(11),cut(12); co=W_(11,'COLD')-.4; cd=W_(11,'COOLED')-.2; dr=W_(11,'TINY')-.6; nc=W_(11,'NEW')-.6; cm=cam(t,a,b,(960,560,1.16),(960,540,1.0)); u=sm(a,co+.6,t); f=cv2.addWeighted(plate(SKB,cm,.1),1-u,plate(SKC,cm,.1),u,0); g=1-sm(cd,dr+.4,t); r=random.Random(9)
    if u<1: f=fdraw(f,lambda c:waves(c,lerp(820,1500,u),13,1.4,t,(.26,.66,.97),(.05,.30,.70)),cm)
    k=sm(nc,nc+1.3,t)
    if k>0: f=over(f,cv2.multiply(plate(CW[1],Cam(960,cm.cy+260*(1-k)-60,cm.z),.6,cv2.BORDER_CONSTANT),(k,k,k,k)))
    def d(c):
        [line(c,[(x,(y+t*900*(1-u*.85))%1300-100),(x,(y+t*900*(1-u*.85))%1300-100+90*(1-u)+6)],5,(1,1,1,.45*(1-u)+.05)) for x,y in [(r.uniform(0,1920),r.uniform(0,1300)) for _ in range(36)]]
        for z in range(22):  # vapour curls become drops
            x=960+((z*197)%1500-750); y=560+((z*131)%560-280)+14*math.sin(t*2+z); q=sm(dr-.3+.05*z,dr+.2+.05*z,t)
            if q<1: c.new_path(); c.move_to(x,y+30); c.curve_to(x+24,y+8,x-24,y-10,x,y-32); c.set_source_rgba(1,1,1,.6*(1-q)); c.set_line_width(10); c.set_line_cap(1); c.stroke()
            if q>0: (buddy(c,x,y,.62*back(q),t,z) if z%2 else droplet(c,x,y,2.4*back(q)))
        sh=sm(co,co+.3,t)*(1-sm(dr,dr+.4,t)); drip(c,960+5*math.sin(t*46)*sh,lerp(700,520,u)+14*math.sin(t*2.2),1.4,t,rot=.08*math.sin(t*2),ghost=g,mood='happy' if t<co else 'worry' if t<dr else 'laugh',arms=1 if t<co or t>dr else 0)
        if t>co: [(c.save(),c.translate(*p),c.rotate(t*.6+z),[line(c,[(0,0),(26*math.cos(w*1.047),26*math.sin(w*1.047))],5,(.9,.98,1,.9*(1-sm(nc,nc+.5,t)))) for w in range(6)],c.restore()) for z,p in enumerate([((z*311)%1900,(z*173+t*60)%1000) for z in range(14)])]
    f=fdraw(f,d,cm,rim=RB_)
    if k>0: f=over(f,cv2.multiply(plate(CW[2],Cam(960,cm.cy+330*(1-k),cm.z),1.,cv2.BORDER_CONSTANT),(k,k,k,k)))
    c=LA.clear(); label(c,'BRRR! COLD',960,140,120,(.75,.93,1),t,co,cd); label(c,'A NEW CLOUD!',960,140,124,(1,1,1),t,nc+.2); return over(f,LA.arr())
def s12(t,i):
    a,b=cut(12),cut(13); cm=cam(t,a,b,(960,560,1.15),(960,560,1.3)); mo,ta=moth(i,t,'pip'); return cloudhome(t,cm,CW,0,lambda c:([buddy(c,x,y+16*math.sin(t*2+z)-30*abs(math.sin(t*5+z)),s_,t,z) for z,(x,y,s_) in enumerate(BUD) if z not in(4,5,8)],drip(c,800,600-40*abs(math.sin(t*5)),1.25,t,mood='laugh',arms=1),pip(c,1180,420,1.5,t,mo,(-.8,.4),ta)))
def s13(t,i):
    a,b=cut(13),cut(14); wa=W_(13,'WATER')-.2; dk=W_(13,'DRINK')-.9
    mo,ta=moth(i,t,'cap')
    if t>=dk:
        cm=cam(t,dk,b,(880,560,1.05),(1000,550,1.18)); f=wood(t,cm,0,0,(1500,150)); wd=W_(13,'WORLD')-.4; dn=sm(dk+.2,W_(13,'TODAY')+.2,t); ar=poses(t,[(0,'open'),(dk+.1,'think'),(wd-.3,'open')])
        def d(c):
            boy(c,620,930,.98,t,ar,mo if t>W_(13,'TODAY') else 0,(.3,.3) if t<wd else (.9,-.3),talk=ta*.5,tilt=-6*dn*(1-sm(wd-.4,wd,t))); x,y=lerp(790,735,dn*(1-sm(wd-.3,wd,t))),lerp(640,560,dn*(1-sm(wd-.3,wd,t))); c.save(); c.translate(x,y); c.rotate(-.55*dn*(1-sm(wd-.3,wd,t))); c.set_line_join(1); P=lambda:(c.new_path(),c.move_to(-46,-66),c.line_to(46,-66),c.line_to(36,66),c.line_to(-36,66),c.close_path()); P(); c.set_source_rgba(.88,.97,1,.75); c.fill(); h=lerp(-30,16,dn); c.new_path(); c.move_to(-46+(h+66)*.075,h); c.line_to(46-(h+66)*.075,h); c.line_to(36,66); c.line_to(-36,66); c.close_path(); c.set_source(lin(0,h,0,66,(0,(.5,.85,1)),(1,(.15,.5,.95)))); c.fill(); P(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.restore()
        f=fdraw(f,d,cm,rim=RM); k=pop(t,wd,.6)
        if k>0:
            x,y=cm.pt(1290,480); f=glow(f,x,y,460*k,(255,200,120),.5); u=t*2.2; q=lambda w:(x+320*k*math.cos(w),y+92*k*math.sin(w)-60*k*math.cos(w)*.4)
            fr=math.sin(u)>0; D=lambda:fdraw(f,lambda c:drip(c,*q(u),.55*k,t,mood='laugh',arms=1)); f=f if fr else D(); f=place_globe(f,globe(40-t*30,20,sun=(-.5,.4,.77),city=0),x,y,205*k,8); f=fdraw(f,lambda c:line(c,[q(u-w*.05) for w in range(3,26)] if fr else [(0,0),(0,0)],14,(.6,.88,1,.6 if fr else 0)),rim=None); f=fdraw(f,lambda c:drip(c,*q(u),.55*k,t,mood='laugh',arms=1)) if fr else f
        return f
    cm=cam(t,a,dk,(960,540,1.0),(960,540,1.05)); f=day(t,cm,0,(300,130)); f=over(f,plate(HB,Cam(cm.cx-300,cm.cy-30,cm.z),.45)); st=[W_(13,'JOURNEY')-.3,W_(13,'WATER')-.2,W_(13,'CYCLE')-.1,W_(13,'NEVER')-.2]
    def d(c):
        c.new_path(); c.move_to(-300,1300); c.line_to(-300,640); c.curve_to(200,560,620,650,1000,860); c.line_to(1100,1300); c.close_path(); c.set_source(lin(0,600,0,1100,(0,hx('9ad468')),(1,hx('2f8a4a')))); c.fill(); waves(c,830,10,1.3,t,(.30,.70,.97),(.05,.30,.70),.96); [sets.tree(c,x,y,1.1,(.10,.38,.24),(.48,.78,.38),random.Random(1)) for x,y in((60,610),(330,630))]
        p=[(300,612),(430,650),(520,700),(640,720),(760,790),(900,850)]; c.new_path(); [c.line_to(*q) for q in p]; c.set_line_cap(1); c.set_line_join(1); c.set_source_rgb(.30,.70,.97); c.set_line_width(38); c.stroke()
        c.save(); c.translate(0,0); sunny(c,1660,190,82,t); c.restore()
        for cx_,cy_,s_ in((560,250,1.35),(960,190,1.1)):
            for z in range(9): u=z*.7; x=cx_+math.cos(u)*130*s_; y=cy_+math.sin(u)*42*s_; R=(62+14*(z%3))*s_; c.set_source(rad(x-R*.2,y-R*.35,2,x,y,R,(0,(1,1,1)),(.7,(.93,.96,1)),(1,(.74,.84,.96)))); c.new_path(); c.arc(x,y,R,0,7); c.fill()
        [droplet(c,430+(z*53)%260,330+((t*330+z*71)%260),1.7,.95) for z in range(12)]
        for z in range(9): q=((t*.35+z*.111)%1); x=1330+(z*67)%300+18*math.sin(q*9+z); y=800-430*q; c.new_path(); c.move_to(x,y); c.curve_to(x+18,y-18,x-18,y-36,x,y-54); c.set_source_rgba(1,1,1,.8*math.sin(math.pi*q)); c.set_line_width(9); c.stroke()
        # Drippy travels the loop
        L_=[(560,330),(560,560),(700,740),(980,850),(1420,800),(1480,520),(1320,260),(960,190),(620,220),(560,330)]; u=((t-a)*.17)%1*(len(L_)-1); q=int(u); w=u-q; P0,P1,P2,P3=[L_[(q+e)%(len(L_)-1)] for e in(-1,0,1,2)]; cr=lambda A,B,C,D:.5*((2*B)+(-A+C)*w+(2*A-5*B+4*C-D)*w*w+(-A+3*B-3*C+D)*w**3); x,y=[cr(P0[e],P1[e],P2[e],P3[e]) for e in(0,1)]; drip(c,x,y,.72,t,mood='laugh',arms=1,ghost=1 if 4.2<u<6.6 else 0)
    f=fdraw(f,d,cm,rim=RB_); c=LA.clear(); label(c,'THE WATER CYCLE',960,930-0,0.01,(1,1,1),t,1e9); label(c,'WATER CYCLE',1010,480,140,(1,.86,.25),t,wa); [text(c,s_,x,y,66,(1,1,1),1,.22,scale=pop(t,a+.3+.35*z)) for z,(s_,x,y) in enumerate((('rain',330,470),('river',830,700),('sea',1150,905),('vapour',1640,560)))]; return over(f,LA.arr())
def s14(t,i):
    a,b=cut(14),cut(15); cm=cam(t,a,b,(930,530,1.),(990,545,1.05)); f=day(t,cm); f=over(f,plate(HM,cm,.7)); c=LA.clear()
    def draw(c,j,p,t):
        if j==0: c.set_source(lin(0,-195,0,195,(0,hx('9ad4fa')),(1,hx('e8f8ff')))); c.paint(); sunny(c,130,-110,40,t); drip(c,-40,lerp(70,-45,p),.85,t,ghost=p,mood='laugh' if p>.3 else 'happy',arms=p); c.set_source(lin(0,90,0,195,(0,(.30,.70,.97)),(1,(.06,.32,.74)))); c.new_path(); c.move_to(-220,200); [c.line_to(x,108+7*math.sin(x*.04+t*3)) for x in range(-220,221,10)]; c.line_to(220,200); c.close_path(); c.fill(); [(c.new_path(),c.move_to(x,80-q*150),c.curve_to(x+14,66-q*150,x-14,50-q*150,x,34-q*150),c.set_source_rgba(1,1,1,.9*math.sin(math.pi*q)),c.set_line_width(8),c.stroke()) for x,q in [(-150+z*80,(t*.6+z*.3)%1) for z in range(4)]]
        elif j==1:
            c.set_source(lin(0,-195,0,195,(0,hx('2c5fb8')),(1,hx('8cc4f0')))); c.paint(); 
            for z in range(9): u=z*.7; x=math.cos(u)*110; y=-90+math.sin(u)*36; R=56+12*(z%3); c.set_source(rad(x,y-20,2,x,y,R,(0,(1,1,1)),(.7,(.93,.96,1)),(1,(.72,.82,.95)))); c.new_path(); c.arc(x,y,R,0,7); c.fill()
            for z in range(10): x=-170+(z*83)%350; y=40+(z*47)%130+6*math.sin(t*2+z); q=cl(p*1.8-.08*z); (droplet(c,x,y,2.6*back(q)) if q>0 else None); (disc(c,x,y,13,(1,1,1,.4*(1-q))) if q<1 else None)
        else:
            c.set_source(lin(0,-195,0,195,(0,hx('3a7fd8')),(1,hx('a5dcf8')))); c.paint(); u0=t*1.1+3*p
            for z in range(3):
                an=[u0+z*2.094+w*.075 for w in range(20)]; pts=[(132*math.cos(q),132*math.sin(q)) for q in an]; line(c,pts,42,INK); line(c,pts,24,(1,1,1)); X,Y=pts[-1]; q=an[-1]; c.save(); c.translate(X,Y); c.rotate(q+math.pi/2); c.new_path(); c.move_to(46,0); c.line_to(-14,-38); c.line_to(-14,38); c.close_path(); c.set_line_join(1); c.set_source_rgb(1,1,1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.restore()
            drip(c,0,8,.62,t,mood='laugh',arms=1)
    vocab(c,t,a,[('EVAPORATE','water turns into vapour','e8841b',W_(14,'EVAPORATE')),('CONDENSE','vapour turns into drops','2f7fe0',W_(14,'CONDENSE')),('CYCLE','goes round and round','3aa84a',W_(14,'CYCLE'))],draw); return over(f,LA.arr())
def animal(c,x,y,s,kind,k,t):
    if k<=.02: return
    A={'bunny':[(0,0,70),(-62,22,56),(62,22,56),(-20,34,60),(96,-50,46),(80,-118,22),(74,-160,20),(116,-116,22),(124,-158,20),(-112,6,26)],'whale':[(0,0,78),(70,4,66),(126,18,48),(-70,10,58),(-124,4,34),(-164,-26,26),(-190,-54,22),(-150,-66,22),(30,36,56),(96,-86,16),(84,-116,14),(112,-120,14)],'dino':[(0,0,74),(-64,12,58),(-116,30,36),(-158,44,24),(60,-34,46),(84,-86,38),(102,-138,42),(142,-132,28),(-34,74,26),(34,74,26)]}[kind]
    c.save(); c.translate(x,y); c.scale(s*k,s*k)
    for dx,dy,R in A: R*=1.18; c.set_source(rad(dx,dy-R*.25,2,dx,dy,R,(0,(1,1,1,1)),(.75,(1,1,1,.98)),(1,(.82,.90,.99,.0)))); c.new_path(); c.arc(dx+3*math.sin(t+dx),dy,R,0,7); c.fill()
    ex,ey={'bunny':(108,-56),'whale':(118,2),'dino':(116,-146)}[kind]; disc(c,ex,ey,7,(.35,.45,.65)); c.new_path(); c.arc(ex+10,ey+14,10,.1*math.pi,.8*math.pi); c.set_source_rgb(.35,.45,.65); c.set_line_width(5); c.set_line_cap(1); c.stroke(); c.restore()
def s15(t,i):
    a,b=cut(15),cut(16); cm=cam(t,a,b,(960,560,1.04),(980,530,1.15)); mo,ta=moth(i,t,'pip'); f=plate(SKB,cm,.1); an=W_(15,'CLOUD')-.3; 
    f=over(f,plate(HM,cm,.7)); f=over(f,plate(FS[2],cm,1.)); c=LA.clear(); z_,tx,ty=cm.m(.4); c.translate(tx,ty); c.scale(z_,z_); [animal(c,x-(t-a)*8,y+45,s_,kd,pop(t,an+.45*z,.6),t) for z,(kd,x,y,s_) in enumerate((('bunny',560,300,1.25),('whale',1080,240,1.2),('dino',1580,330,1.2)))]; f=over(f,LA.arr())
    return fdraw(f,lambda c:(boy(c,560,930,.88,t,poses(t,[(0,'rest'),(an,'pointup')]),0,(.6,-.9)),pip(c,960,640,1.35,t,mo,(.1,0) if t<W_(15,'SKY') else (.5,-.9),ta,shadow=935),drip(c,1350,800,.85,t,look=(-.2,-.9),mood='wow' if t>an else 'happy',arms=1 if t>an else .2)),cm,rim=RM)
def s16(t,i):
    a,b=cut(16),TOTAL; cm=cam(t,a,b,(900,560,1.25),(960,540,1.0)); mo,ta=moth(i,t,'cap'); f=wood(t,cm,0,.6,(1500,430)); w=sm(a+.3,a+.7,t); ar=poses(t,[(0,'open'),(a+.3,'wave')]); ar=[ar[0],[ar[1][0],ar[1][1]+24*math.sin(t*10)*w]]
    f=fdraw(f,lambda c:(boy(c,660,930,.92,t,ar,mo,(.15,0),talk=ta*.4),drip(c,1010,800,.9,t,mood='laugh',arms=1),pip(c,1330,560,1.15,t,0,(0,0),shadow=935)),cm,tint=(.92,.86,.94),rim=((.4,.7,1),6,3)); c=LA.clear(); label(c,'See you next time!',960,190,120,(1,1,1),t,W_(16,'SEE')-.1); return over(f,LA.arr())
CUTS=[(0,s0)]+[(cut(k),globals()[f's{k}']) for k in range(1,17)]
P='pop'; SFX=[(P,W_(0,'STORY')-.2,.3),('shim',W_(0,'RAINDROP')-.2,.18),(P,W_(2,'MILLIONS')-.3,.25),('splash',W_(5,'PLOP')+.08,.45),(P,W_(6,'RIVER')-.3,.25),('splash',W_(8,'BIG')-.1,.3),('shim',W_(9,'TURNED')-.2,.18),(P,W_(9,'VAPOUR')-.35,.25),(P,W_(11,'COLD')-.4,.25),('shim',W_(11,'NEW')-.6,.18),('ding',cut(12)+.1,.2),('ding',W_(13,'WATER')-.2,.22)]+[('drip',W_(11,'TINY')-.4+.09*z,.25) for z in range(9)]+[(P,W_(14,w)-.1,.25) for w in('EVAPORATE','CONDENSE','CYCLE')]+[(P,W_(15,'CLOUD')-.3+.45*z,.28) for z in range(3)]
if __name__=='__main__': ep.main(CUTS,SFX,bright=(s2,s12,s14,s8,s10))
