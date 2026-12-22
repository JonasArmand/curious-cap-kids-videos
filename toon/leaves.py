"""LOOPS (see LOOPS.md). Main loop: why do leaves change colour in autumn?
line | opens | closes
0  | MAIN: why do leaves change colour? |
1  | did someone paint it? |
2  | what is the secret inside? LONG: which tree stays green all winter? | nobody painted it
5-8 | what else hides in the leaf? what happens when it gets cold? | MAIN: the green fades, the hidden colours show
9  | why are some red? reminder: where is the green tree? |
10 | | red: a sugary colour made in autumn
11 | what happens when it falls? | 12: food for the tree
13 | do all trees lose their leaves? | 14: LONG: pine needles, tough and waxy
16 | the child's task |
"""
import ep; from ep import *; import sets
from sets import L2,solid,sky,cloud_layer,ridge
L=[('cap',"Good morning, explorers! Why do leaves change colour in autumn? Pip has a guess!"),('pip',"Cap, look! This leaf was green yesterday, and now it is bright orange. Did someone paint it?"),('cap',"Good guess, Pip! But nobody painted it. The secret is hiding inside the leaf. And later, we will meet a tree that stays green all winter!"),
('cap',"In summer, a leaf is full of a green helper called chlorophyll. It catches sunlight, and turns it into food for the tree."),('pip',"So the leaf looks green because of the green helper?"),('cap',"Exactly! But hidden underneath, the leaf also holds yellow and orange colours, all summer long."),
('cap',"When autumn comes, the days get shorter and colder. The tree stops making food, and the green helper slowly fades away."),('pip',"And then the hidden colours finally show up!"),('cap',"Yes! Yellow, orange, and sometimes even red. It is like a surprise party that was waiting all summer."),('pip',"But why are some leaves red? And where is the green tree?"),
('cap',"The green tree is coming soon! Some trees make a red, sugary colour in autumn. Sunny days and cool nights make that red extra bright!"),('pip',"What happens when the leaf falls down?"),('cap',"It lands on the ground, and tiny helpers in the soil turn it into food, so the tree can grow again. Nothing in nature is wasted!"),('pip',"So do all trees lose their leaves?"),
('cap',"No! Here is our green tree. Pine trees keep their needles all year, because the needles are tough and covered in a waxy coat."),('cap',"Three words to learn: autumn, chlorophyll, and soil."),('cap',"Here is a challenge for you! Next time you go outside, count how many colours of leaves you can find."),('pip',"I bet I can find five!"),('cap',"Thanks for exploring with us. See you next time!")]
ep.load('why_leaves_change_colour_v6',L,lead=.35); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
from props import *
# ---------- scenes ----------
def s0(t,i):
    a,b=cut(0),cut(1); q=t-a; cm=cam(t,a,b,(900,560,1.03),(1000,560,1.2)); w=cl(q/1.7); x=lerp(120,760,w*(2-w)); wk=x/38 if w<.97 else None; mo,ta=moth(i,t,'cap'); au=W_(0,'AUTUMN')
    ar=walk_arms(wk) if wk else poses(t,[(0,'rest'),(a+1.75,'open'),(au-.1,'both'),(W_(0,'PIP')-.1,'point')]); f=wood(t,cm,1,0,(1450,170)); p=sm(.3,2.2,q)
    def d(c): boy(c,x,930,.92,t,ar,mo,(.5,0) if t<W_(0,'PIP') else (.9,-.1),talk=ta*.7,walk=wk,sh_dx=-40); pip(c,lerp(-330,1130,p),520-260*math.sin(math.pi*p)**.8 if 0<p<1 else 520,1.12,t,0,(-.8,.1) if p>.8 else (.9,.2),shadow=935)
    f=fdraw(f,d,cm,rim=RM); return fdraw(f,lambda c:falling(c,t,13,3,(.14,.34)))
def macro_bg(f0,t,cm,k=1): f=plate(f0,cm,.25); return glow(f,1500,60,1000,(160,230,255),.22)
def branch(c,pal=(.42,.26,.17)):
    c.set_line_cap(1); p=[(2200,120),(1750,190),(1350,170),(980,215)]; c.move_to(*p[0]); c.curve_to(*p[1],*p[2],*p[3]); c.set_source_rgb(*INK); c.set_line_width(52); c.stroke_preserve(); c.set_source(lin(0,130,0,230,(0,(.66,.43,.28)),(1,pal))); c.set_line_width(33); c.stroke()
def s1(t,i):
    a,b=cut(1),cut(2); cm=cam(t,a,b,(940,540,1.02),(1010,540,1.18)); f=macro_bg(MA,t,cm); mo,ta=moth(i,t,'pip'); g=W_(1,'GREEN')-.1; nw=W_(1,'NOW'); k=sm(g,g+.25,t)*(1-sm(nw,nw+.7,t)); br=W_(1,'BRIGHT')
    def d(c):
        branch(c); leaf(c,1010,470,1.22*(1+.10*pop(t,br,.4)*math.exp(-3*max(0,t-br))),.10*math.sin(t*1.5)+.05,mix(ORG,GRN,k)); ps=W_(1,'PAINT')-.2
        pip(c,1480,560+10*math.sin(t),1.75,t,mo,(-.9,-.1) if t<ps else (-.9,.5),ta,rot=-6)
        boy(c,430,1060,1.2,t,poses(t,[(0,'rest'),(a+.5,'point'),(W_(1,'DID')-.1,'think')]),0,(.9,-.3),shadow=0)
        if t>ps: q=pop(t,ps); c.save(); c.translate(1310,330); c.rotate(-.7+.25*math.sin(t*9)); c.scale(q+.001,q+.001); rrect(c,-14,-10,28,150,12); c.set_source_rgb(.85,.6,.35); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); rrect(c,-26,-44,52,40,6); c.set_source_rgb(.8,.82,.88); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.new_path(); c.move_to(-26,-44); c.curve_to(-30,-90,-8,-96,4,-122); c.curve_to(10,-96,30,-90,26,-44); c.close_path(); c.set_source_rgb(*ORG); c.fill_preserve(); c.set_source_rgb(*INK); c.stroke(); c.restore()
    return fdraw(f,d,cm,rim=RM)
def s2(t,i):
    a,b=cut(2),W_(2,'LATER')-.35; hi=W_(2,'HIDING'); mo,ta=moth(i,t,'cap'); z=sm(hi,b,t); cm=cam(t,a,b,(900,540,1.05),(900,540,1.12)); cm=Cam(lerp(cm.cx,1240,z),lerp(cm.cy,470,z),cm.z*math.exp(1.75*z*z)); f=macro_bg(MA,t,Cam(960,540,1+.12*z+.05)); no=W_(2,'NOBODY')
    def d(c): boy(c,560,1060,1.25,t,poses(t,[(0,'open'),(no,'shrug'),(W_(2,'SECRET')-.1,'point')]),mo,(.9,-.2) if t>W_(2,'SECRET') else (.1,0),talk=ta,shadow=0,tilt=7*math.sin((t-no)*9)*sm(no,no+.2,t)*(1-sm(no+.9,no+1.2,t))); leaf(c,1240,470,1.35,.06*math.sin(t*1.5)*(1-z),ORG); pip(c,1640,330,1.1,t,0,(-.9,.3))
    f=fdraw(f,d,cm,rim=RM); return f
def s2b(t,i):   # opens the long loop: a tree that stays green (closed in s14)
    a,b=W_(2,'LATER')-.35,cut(3); cm=cam(t,a,b,(960,540,1.05),(1000,520,1.2)); f=plate(SKW,cm,.1); f=glow(f,1500,120,700,(190,235,255),.4); f=over(f,plate(CL,cm,.25,cv2.BORDER_CONSTANT)); [f:=over(f,plate(PN[q],cm,(.45,.72,1.)[q])) for q in range(3)]; mo,ta=moth(i,t,'cap'); gr=W_(2,'GREEN')-.1
    f=fdraw(f,lambda c:(boy(c,780,930,.92,t,poses(t,[(0,'open'),(gr-.2,'pointup')]),mo,(.8,-.6),talk=ta*.7),pip(c,1150,540,1.12,t,0,(.7,-.6),shadow=935)),cm,rim=((1,.95,.85),-5,3)); c=LA.clear(); r=random.Random(4)
    [disc(c,(r.uniform(0,2100)+30*math.sin(t+q)-t*30)%2000-40,(r.uniform(0,1200)+t*r.uniform(70,140))%1140-30,r.uniform(3,8),(1,1,1,.9)) for q in range(80)]
    label(c,'STILL GREEN?',960,150,130,(.75,1,.55),t,gr); return over(f,LA.arr())
LAY=[(330,300),(620,520),(900,345),(1180,500),(1470,280),(420,740),(1040,730),(1660,560),(760,900),(1380,820)]
def inside(t,cm,au=0.): f=plate(CG,cm,.5) if au<=0 else plate(CA,cm,.5) if au>=1 else cv2.addWeighted(plate(CA,cm,.5),au,plate(CG,cm,.5),1-au,0); return f
def beams(f,t,k=1.):
    s=Layer(W//4,H//4); c=s.c; c.scale(.25,.25)
    for q in range(5): x=-100+q*330+40*math.sin(t*.6+q); c.move_to(x,-60); c.line_to(x+150,-60); c.line_to(x+720,1100); c.line_to(x+430,1100); c.close_path(); c.set_source(lin(x,0,x+500,1080,(0,(1,.96,.65,.5*k)),(1,(1,.9,.5,0)))); c.fill()
    return cv2.add(f,cv2.resize(cv2.GaussianBlur(s.arr()[...,:3].copy(),(0,0),5),(W,H)))
def s3a(t,i):
    a,b=cut(3),W_(3,'FULL')-.1; cm=cam(t,a,b,(1000,500,1.05),(1060,480,1.35)); f=wood(t,cm,0,0,(1450,170)); mo,ta=moth(i,t,'cap'); return fdraw(f,lambda c:(boy(c,760,930,.92,t,poses(t,[(0,'rest'),(a+.2,'open')]),mo,(.3,-.1),talk=ta),pip(c,1130,520,1.1,t,0,(-.8,0),shadow=935)),cm,rim=RM)
def s3(t,i):
    a,b=W_(3,'FULL')-.1,cut(4); cm=cam(t,a,b,(960,560,1.0),(1000,540,1.12)); su=W_(3,'CATCHES'); fo=W_(3,'TURNS'); f=beams(inside(t,cm),t,.35+.65*sm(su-.2,su+.3,t)); r=random.Random(3)
    def d(c):
        for q,(x,y) in enumerate(LAY): k=pop(t,a+.05*q,.4); helper(c,x,y,1.05*k+.001,t,GRN,q,lx=0,ly=-.8 if su<t<fo else 0,happy=1 if t>su-.1 else 0,hop=26*abs(math.sin(t*5+q))*sm(su,su+.3,t))
        for q in range(26):   # light in, sugar out
            x,y=LAY[q%10]; p=(t*.8+r.random())%1; sx=x-300+r.uniform(-60,60)
            if su-.1<t<fo+.5: disc(c,lerp(sx,x,p),lerp(y-560,y-50,p),9,(1,.95,.4,math.sin(math.pi*p)),0); disc(c,lerp(sx,x,p),lerp(y-560,y-50,p),20,(1,.95,.5,.3*math.sin(math.pi*p)))
            if t>fo: 
                p=(t*.55+r.random())%1; X,Y=x+70+120*p,y-10-60*math.sin(p*3)+80*p; c.save(); c.translate(X,Y); c.rotate(p*4); s=22*math.sin(math.pi*p)**.5+.01; rrect(c,-s/2-2,-s/2-2,s+4,s+4,5); c.set_source_rgb(*INK); c.fill(); rrect(c,-s/2+2,-s/2+2,max(1,s-4),max(1,s-4),3); c.set_source_rgb(1,.98,.92); c.fill(); c.restore()
    f=fdraw(f,d,cm,rim=((.5,.95,1),-5,5)); c=LA.clear(); label(c,'CHLOROPHYLL',960,130,120,(.80,1,.45),t,W_(3,'CHLOROPHYLL')-.1); label(c,'SUNLIGHT',360,130+0*t,0.01,(1,1,1),t,1e9); label(c,'FOOD!',1560,130,0.01,(1,1,1),t,1e9)
    return over(f,LA.arr())
def s4(t,i):
    a,b=cut(4),cut(5); cm=cam(t,a,b,(980,540,1.05),(930,530,1.2)); f=macro_bg(MG,t,cm); mo,ta=moth(i,t,'pip'); h=W_(4,'BECAUSE')
    def d(c): leaf(c,640,500,1.5,.06*math.sin(t*1.4)-.1,GRN); pip(c,1270,520,2.0,t,mo,(-.9,-.1),ta); [helper(c,560+q*85,430+90*(q%2),.85*pop(t,h+q*.12,.4)+.001,t,GRN,q,happy=1,lx=.6) for q in range(3)]
    return fdraw(f,d,cm,rim=((.5,.95,.9),-5,3))
HID=[(480,420,YEL),(760,700,ORG),(1040,480,YEL),(1320,690,ORG),(1580,430,YEL),(300,640,ORG),(1200,350,ORG),(900,330,YEL)]
def s5(t,i):
    a,b=cut(5),cut(6); u=W_(5,'UNDERNEATH')-.55; m=sm(u,u+.9,t); cm=cam(t,a,b,(960,540,1.0),(960,560,1.15)); f=beams(inside(t,cm),t,.4); y_,o_=W_(5,'YELLOW')-.1,W_(5,'ORANGE')-.1
    def d(c):
        for q,(x,y,col) in enumerate(HID): k=m*(1+.14*(pop(t,y_ if col==YEL else o_,.35))); helper(c,x,y,1.05*k+.001,t,col,q,sleep=1)
        for q,(x,y) in enumerate(LAY): X=lerp(x,(-60 if x<960 else 1980)+(x-960)*.09,m*.86); Y=lerp(y,y+0,m); helper(c,X,Y,lerp(1.1,.9,m),t,GRN,q,lx=(1 if X<960 else -1)*m,happy=0)
        if m>.9: [zzz(c,x+48,y-46,t+q*.3) for q,(x,y,_) in enumerate(HID)]
    f=fdraw(f,d,cm,rim=((.5,.95,1),-5,5)); c=LA.clear(); label(c,'YELLOW',610,130,115,(1,.86,.25),t,y_); label(c,'ORANGE',1280,130,115,(1,.62,.22),t,o_); return over(f,LA.arr())
def s6a(t,i):
    a,b=cut(6),W_(6,'STOPS')-.45; cm=cam(t,a,b,(1000,540,1.04),(1080,520,1.2)); sh=W_(6,'SHORTER'); p=sm(a+.8,sh+.7,t); ds=sm(sh-.2,sh+1.0,t); f=wood(t,cm,sm(a+.2,b,t)*.55+.0001,ds,(lerp(1000,1500,p),lerp(150,760,p))); mo,ta=moth(i,t,'cap'); co=W_(6,'COLDER')-.1; sv=sm(co,co+.2,t)*math.sin(t*42)*4
    def d(c): boy(c,760+sv,930,.92,t,poses(t,[(0,'rest'),(a+.7,'point'),(co,'think')]),mo,(.9,lerp(-.6,.1,p)),talk=ta*.6); pip(c,1130+sv*.8,560,1.1,t+0,0,(.9,lerp(-.6,.1,p)),shadow=935)
    f=fdraw(f,d,cm,tint=(1-.12*ds,1-.22*ds,1-.12*ds),rim=((.5,.75,1),6,3)); 
    if t>co-.3: c=LA.clear(); falling(c,t,9,11,(.12,.26),(GRN,YEL,(.7,.75,.25)),150); f=over(f,LA.arr(),tint=(.85,.75,.85))
    return f
def s6(t,i):
    a,b=W_(6,'STOPS')-.45,cut(7); fa=W_(6,'GREEN')-.1; m=sm(fa,b-.1,t); cm=cam(t,a,b,(960,560,1.12),(960,540,1.0)); f=inside(t,cm,.55*m+.0001); f=cv2.multiply(f,(.86,.80,.80,0))
    def d(c):
        for q,(x,y,col) in enumerate(HID): helper(c,x,y,1.05,t,col,q,sleep=1,a=.35+.65*m)
        for q,(x,y) in enumerate(LAY): k=cl(1.35*m-.035*q); helper(c,x,y-160*k,1.1*(1-.3*k),t,mix(GRN,(.75,.85,.5),k),q,a=1-k,happy=0,smile=1 if t<a+.2 or t>fa+.4 else -1,ly=.4)
    return fdraw(f,d,cm,rim=((.7,.9,1),-5,5))
def s7(t,i):
    a,b=cut(7),cut(8); wk=W_(7,'COLOURS')-.1; cm=cam(t,a,b,(960,560,1.05),(960,540,1.18)); f=inside(t,cm,lerp(.55,1,sm(a,wk,t))); f=beams(f,t,.5*sm(wk-.2,wk+.3,t)); mo,ta=moth(i,t,'pip')
    def d(c):
        for q,(x,y,col) in enumerate(HID): w=wk+.07*q-.2; aw=t>w; helper(c,x if not 700<x<1000 or y<600 else x-60,y,1.05+.35*pop(t,w,.4)*(1 if aw else 0),t,col,q,sleep=0 if aw else 1,happy=1 if t>w+.2 else 0,hop=46*abs(math.sin((t-w)*6)) if aw else 0)
        pip(c,960,640,1.35,t,mo,(-.6*math.cos(t*2),-.3),ta)
    f=fdraw(f,d,cm,rim=((.7,.95,1),-5,5)); c=LA.clear(); 
    if t>wk: confetti(c,t-wk,960,500,60,2)
    return over(f,LA.arr())
def s8(t,i):
    a,b=cut(8),cut(9); cm=cam(t,a,b,(960,560,1.05),(960,540,1.22)); f=wood(t,cm,1,0,(1450,170)); mo,ta=moth(i,t,'cap'); T=[(W_(8,'YELLOW')-.1,YEL,1010,-.2),(W_(8,'ORANGE')-.1,ORG,1330,0),(W_(8,'RED')-.1,RED,1650,.2)]; pa=W_(8,'SURPRISE')-.1
    def d(c): boy(c,690,930,.92,t,poses(t,[(0,'open'),(T[0][0],'pointup'),(pa,'cheer')]),mo,(.2,-.6) if t<pa else (.2,0),talk=ta*.6,hop=55*abs(math.sin((t-pa)*5.5))*(sm(pa,pa+.1,t)-sm(b-.8,b-.4,t))); pip(c,1200,600-40*math.sin(t*3),1.15,t,0,(-.8,0),rot=360*sm(pa+.2,pa+.9,t),shadow=935)
    f=fdraw(f,d,cm,rim=RM); c=LA.clear(); falling(c,t,22 if t>pa else 10,3,(.14,.34)); k=1-sm(pa-.1,pa+.15,t); [leaf(c,x,255+10*math.sin(t*2+x),.92*pop(t,q)*k+.001,r_+.06*math.sin(t*2),col) for q,col,x,r_ in T if k>.01 and t>q]
    if t>pa: confetti(c,t-pa,500,420,60,4); confetti(c,t-pa-.25 if t>pa+.25 else 0,1450,420,60,5) if t>pa+.25 else 0
    return over(f,LA.arr())
def s9(t,i):
    a,b=cut(9),cut(10); cm=cam(t,a,b,(980,540,1.05),(1000,530,1.2)); f=macro_bg(MA,t,cm); mo,ta=moth(i,t,'pip')
    def d(c): branch(c); leaf(c,990,480,1.25,.1*math.sin(t*1.6),RED); pip(c,1500,540,1.8,t,mo,(-.9,-.1),ta,rot=9); boy(c,430,1060,1.2,t,poses(t,[(0,'rest'),(a+.4,'think')]),0,(.8,-.3),shadow=0)
    return fdraw(f,d,cm,rim=RM)
def s10(t,i):
    a,b=cut(10),cut(11); cm=cam(t,a,b,(960,540,1.0),(960,520,1.13)); sd,cn=W_(10,'SUNNY')-.15,W_(10,'COOL')-.15; day=plate(SKS,cm,.1); x,y=cm.pt(430,240,.2); day=glow(day,x,y,520*(1+.15*pop(t,sd)),(150,225,255),.8); cv2.circle(day,(int(x),int(y)),int(95*cm.z),(180,245,255),-1,cv2.LINE_AA); day=over(day,plate(CL,cm,.3,cv2.BORDER_CONSTANT)); day=over(over(day,plate(FA[0],cm,.45)),plate(FA[2],cm,1.))
    nt=cv2.multiply(plate(SKD,cm,.1),(.55,.28,.25,0)); nt=cv2.add(nt,plate(STARS,cm,.1)); x,y=cm.pt(1490,240,.2); nt=glow(nt,x,y,520*(1+.15*pop(t,cn)),(255,195,140),.5); cv2.circle(nt,(int(x),int(y)),int(88*cm.z),(222,240,248),-1,cv2.LINE_AA); nt=over(over(nt,plate(FA[0],cm,.45),tint=(.62,.35,.3)),plate(FA[2],cm,1.),tint=(.62,.38,.34))
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32([[0,0],[1015,0],[905,H],[0,H]])],255,cv2.LINE_AA); m3=cv2.merge([m]*3); f=cv2.add(cv2.multiply(day,m3,scale=1/255),cv2.multiply(nt,cv2.bitwise_not(m3),scale=1/255)); cv2.line(f,(1015,0),(905,H),(255,255,255),10,cv2.LINE_AA); mo,ta=moth(i,t,'cap'); rd=sm(W_(10,'RED')-.2,W_(10,'RED')+.9,t); ex=W_(10,'EXTRA')-.1; g=.55*sm(ex,ex+.3,t)
    if g>0: f=glow(f,*cm.pt(960,430),620,(80,90,255),g)
    def d(c):
        leaf(c,960,430,1.28*(1+.13*pop(t,ex,.45)),.07*math.sin(t*1.5),mix(mix(ORG,(.80,.30,.16),rd),(.98,.14,.15),sm(ex-.8,ex+.2,t)))
        r=random.Random(2)
        for q in range(9): p=(t*.4+q/9)%1; u=q*.7; X,Y=960+lerp(230,40,p)*math.cos(u+t*.3),430+lerp(250,40,p)*math.sin(u+t*.3); s=20; k=math.sin(math.pi*p)*sm(W_(10,'SUGARY')-.2,W_(10,'SUGARY')+.2,t); c.save(); c.translate(X,Y); c.rotate(t+q); rrect(c,-s/2-3,-s/2-3,s+6,s+6,6); c.set_source_rgba(*INK,k); c.fill(); rrect(c,-s/2,-s/2,s,s,4); c.set_source_rgba(1,.97,.95,k); c.fill(); c.restore()
        boy(c,420,960,.86,t,poses(t,[(0,'point'),(sd,'pointup'),(cn,'point')]),mo,(.9,-.3),talk=ta*.6); pip(c,1520,620,1.15,t,0,(-.9,-.2),shadow=960)
    f=fdraw(f,d,cm,rim=((.7,.9,1),-4,3)); c=LA.clear(); label(c,'SUNNY DAYS',400,90,84,(1,.88,.25),t,sd); label(c,'COOL NIGHTS',1520,90,84,(.72,.82,1),t,cn); return over(f,LA.arr())
STARS=sets.stars(420,3,760)
def ground(t,cm): f=plate(SKA,cm,.1); f=glow(f,300,60,800,(160,230,255),.3); f=over(f,plate(CL,cm,.25,cv2.BORDER_CONSTANT)); f=over(f,plate(FA[0],Cam(cm.cx,cm.cy+190,cm.z),.45)); return over(f,plate(SOIL,cm,1.))
GL=555
def s11(t,i):
    a,b=cut(11),cut(12); p=cl((t-a)/(b-a-.2)); x=1180-300*p+120*math.sin(p*9); y=lerp(80,GL-20,p*p*.4+p*.6); cm=cam(t,a,b,(1020,430,1.35),(930,520,1.35)); f=ground(t,cm); mo,ta=moth(i,t,'pip')
    return fdraw(f,lambda c:(boy(c,560,GL+18,.62,t,poses(t,[(0,'rest'),(a+.3,'think')]),0,(.9,lerp(-.8,.3,p))),leaf(c,x,y,.36,.9*math.sin(p*9+1)+1.2*p,ORG),pip(c,x+170,y-50,.95,t,mo,(-.9,.5),ta)),cm,rim=RM)
def s12(t,i):
    a,b=cut(12),cut(13); hs=W_(12,'TINY')-.2; fd=W_(12,'FOOD')-.2; gr=W_(12,'GROW')-.3; no=W_(12,'NOTHING')-.2; cm=cam(t,a,b,(900,620,1.45),(1020,560,1.0)); f=ground(t,cm); mo,ta=moth(i,t,'cap'); dk=sm(hs+.4,fd+.8,t); r=random.Random(7)
    def d(c):
        boy(c,480,GL+18,.62,t,poses(t,[(0,'point'),(hs,'open'),(gr,'cheer'),(no,'open')]),mo,(.8,.7) if t<no else (.2,0),talk=ta*.6); pip(c,700,300,.8,t,0,(.7,.8))
        if dk<1: leaf(c,900,GL+4,.36*(1-.6*dk),1.45,mix(ORG,BRN,dk*1.4),1-sm(.75,1,dk))
        for q in range(3): X=lerp((-200,2100,200)[q],(700,1120,900)[q],back(cl((t-hs-.1*q)/.9),.6)); worm(c,X+10*math.sin(t*1.5+q),(720,700,850)[q],.95,t,q*2,(1,-1,1)[q])
        for q in range(34): # food travels to the roots
            if t>fd: p=((t-fd)*.42+r.random())%1; x0,y0=900+r.uniform(-120,120),GL+r.uniform(40,130); X,Y=lerp(x0,1640,p),lerp(y0,650,p)+130*math.sin(math.pi*p)+20*math.sin(t*3+q); k=math.sin(math.pi*p); disc(c,X,Y,16,(1,.9,.35,.28*k)); disc(c,X,Y,7,(1,.93,.5,k))
            else: r.random(),r.uniform(0,1),r.uniform(0,1)
        g=back(cl((t-gr)/.9),1.2)
        if t>gr: 
            h=175*g; c.set_line_cap(1); c.new_path(); c.move_to(1180,GL+8); c.curve_to(1175,GL-h*.4,1190,GL-h*.7,1180,GL-h); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgb(.45,.75,.3); c.set_line_width(12); c.stroke(); [leaf(c,1180+e*48*g,GL-h*u-24*g,.27*g+.001,e*1.0+.08*math.sin(t*3),GRN) for e,u in((-1,.72),(1,.52),(-1,1.02),(1,.98))]
    return fdraw(f,d,cm,rim=RM)
def s13(t,i):
    a,b=cut(13),cut(14); cm=cam(t,a,b,(1040,520,1.3),(1060,520,1.45)); f=wood(t,cm,1,0,(1450,170)); mo,ta=moth(i,t,'pip'); f=fdraw(f,lambda c:(boy(c,760,930,.92,t,POSE['rest'],0,(.9,-.2)),pip(c,1130,520,1.35,t,mo,(.5*math.sin(t*2.5),-.5),ta,shadow=935)),cm,rim=RM); return fdraw(f,lambda c:falling(c,t,12,3,(.14,.34)))
def s14(t,i):
    a,b=cut(14),cut(15); nd=W_(14,'TOUGH')-.45
    if t<nd:
        cm=cam(t,a,nd,(960,540,1.02),(980,540,1.18)); f=plate(SKW,cm,.1); f=glow(f,1500,120,700,(190,235,255),.4); f=over(f,plate(CL,cm,.25,cv2.BORDER_CONSTANT)); f=over(f,plate(PN[0],cm,.45)); f=over(f,plate(PN[1],cm,.72)); f=over(f,plate(PN[2],cm,1.)); mo,ta=moth(i,t,'cap'); f=fdraw(f,lambda c:(boy(c,780,930,.92,t,poses(t,[(0,'open'),(W_(14,'PINE')-.1,'pointup')]),mo,(.8,-.6) if t>W_(14,'PINE') else (.2,0),talk=ta*.7),pip(c,1150,540,1.12,t,0,(.7,-.6),shadow=935)),cm,rim=((1,.95,.85),-5,3))
    else:
        cm=cam(t,nd,b,(940,540,1.05),(1000,530,1.2)); f=cv2.multiply(plate(MG,cm,.25),(1.15,.85,.62,0)); wx=W_(14,'WAXY')-.15
        def d(c):
            c.set_line_cap(1); P=lambda u:(lerp(260,1700,u),lerp(760,330,u)+30*math.sin(u*3)); pts=[P(u/30) for u in range(31)]; r=random.Random(2); N=[]
            for q in range(64): u=q/64; x,y=P(u); e=1 if q%2 else -1; an=-.29+e*r.uniform(.55,.95)+.03*math.sin(t*2+q); l=r.uniform(230,290)*(1-.35*u); N.append((x,y,x+l*math.cos(an),y+l*math.sin(an)))
            for x,y,X,Y in N: line(c,[(x,y),(X,Y)],24,INK)
            for j,(x,y,X,Y) in enumerate(N): line(c,[(x,y),(X,Y)],14,mix((.10,.42,.27),(.22,.62,.36),(j*7%10)/10)); 
            sh=sm(wx,wx+.4,t)
            for j,(x,y,X,Y) in enumerate(N): line(c,[(lerp(x,X,.25),lerp(y,Y,.25)-3),(lerp(x,X,.85),lerp(y,Y,.85)-3)],4.5,(.85,1,.9,.25+.65*sh*(.6+.4*math.sin(t*4+j))))
            line(c,pts,46,INK); line(c,pts,28,(.55,.36,.22))
            for q in range(3): p=((t-nd)*.55+q/3)%1; x,y=P(.35+.2*q); X,Y=x+60*p,y-170+330*p; k=sh*math.sin(math.pi*p)**.5; disc(c,X,Y,24*k,(.62,.85,1,.9*k),6*k+.01); disc(c,X-7,Y-8,6*k,(1,1,1,k))
        f=fdraw(f,d,cm,rim=((.8,1,.9),4,5)); c=LA.clear(); label(c,'TOUGH',480,150,120,(1,1,1),t,W_(14,'TOUGH')-.1); label(c,'WAXY COAT',1230,150,120,(.72,1,.85),t,wx); f=over(f,LA.arr())
    c=LA.clear(); r=random.Random(4)
    if t<nd: [disc(c,(r.uniform(0,2100)+30*math.sin(t+q)-t*30)%2000-40,(r.uniform(0,1200)+t*r.uniform(70,140))%1140-30,r.uniform(3,8),(1,1,1,.9)) for q in range(80)]
    return over(f,LA.arr())
def s15(t,i):
    a,b=cut(15),cut(16); cm=cam(t,a,b,(930,530,1.),(990,545,1.05)); f=cv2.resize(cv2.GaussianBlur(cv2.resize(wood(t,cm,1),(960,540)),(0,0),4),(W,H)); c=LA.clear()
    def draw(c,j,p,t):
        if j==0: c.set_source(lin(0,-195,0,195,(0,hx('8cc8f0')),(1,hx('ffe9c0')))); c.paint(); c.new_path(); c.arc(0,520,400,0,7); c.set_source_rgb(.78,.70,.3); c.fill(); q=p; bigtree(c,0,150,.62,[(mix(SUMP[z%3][0],AUTP[z][0],q),mix(SUMP[z%3][1],AUTP[z][1],q)) for z in range(4)],random.Random(3)); r=random.Random(1); [leafbit(c,r.uniform(-200,200),(r.uniform(0,400)+t*70)%400-200,.7,t+z,r.choice([YEL,ORG,RED])) for z in range(9)]
        elif j==1: c.set_source(rad(-60,-60,10,0,0,300,(0,hx('d6f28e')),(1,hx('4fa03f')))); c.paint(); [helper(c,x,y,s,t,GRN,z,happy=1 if p>0 else 0,hop=22*abs(math.sin(t*5+z))*(1 if 0<p<1 else 0)) for z,(x,y,s) in enumerate(((-110,-60,1.0),(100,-80,.9),(0,75,1.25)))]
        else: c.set_source(lin(0,-195,0,195,(0,hx('a9dcf5')),(.3,hx('d8f0fb')),(.31,hx('7b4a2c')),(1,hx('3d231b')))); c.paint(); c.set_source_rgb(.45,.65,.28); c.rectangle(-220,-90,440,22); c.fill(); r=random.Random(3); [disc(c,r.uniform(-220,220),r.uniform(-50,190),r.uniform(3,9),(.5,.34,.25)) for _ in range(40)]; h=20+75*p; line(c,[(60,-80),(60,-80-h)],15,INK); line(c,[(60,-80),(60,-80-h)],7,(.45,.75,.3)); [leaf(c,60+e*24*(.3+.7*p),-85-h,.15*(.3+.7*p),e*1.0,GRN) for e in(-1,1)]; worm(c,lerp(-60,0,p),60,1.1,t)
    vocab(c,t,a,[('AUTUMN','the season after summer','e8641b',W_(15,'AUTUMN')),('CHLOROPHYLL','the green in leaves','3fa23a',W_(15,'CHLOROPHYLL')),('SOIL','the ground plants grow in','9a5a34',W_(15,'SOIL'))],draw); return over(f,LA.arr())
def s16(t,i):
    a,b=cut(16),cut(17); cm=cam(t,a,b,(960,550,1.02),(960,540,1.14)); f=wood(t,cm,1,0,(1450,170)); mo,ta=moth(i,t,'cap'); ct=W_(16,'COUNT')-.1; COL=[GRN,YEL,ORG,RED]
    def d(c): boy(c,480,930,.92,t,poses(t,[(0,'open'),(W_(16,'NEXT'),'wave'),(ct,'point')]),mo,(.1,0) if t<ct else (.9,-.4),talk=ta*.7); pip(c,1640,640,1.12,t,0,(-.9,-.2),shadow=935)
    f=fdraw(f,d,cm,rim=RM); c=LA.clear(); falling(c,t,8,3,(.12,.26))
    for q,col in enumerate(COL):
        t0=ct+q*.42; k=pop(t,t0); x=820+q*215
        if k>0: leaf(c,x,390+9*math.sin(t*2.4+q),.78*k+.001,.12*(q-1.5)+.05*math.sin(t*2+q),col); disc(c,x,610,46*min(1.1,k),(1,1,1),8); text(c,str(q+1),x,608,62,(.95,.45,.1),1,0,scale=k)
    return over(f,LA.arr())
def s17(t,i):
    a,b=cut(17),cut(18); cm=cam(t,a,b,(1060,520,1.35),(1080,510,1.5)); f=wood(t,cm,1,0,(1450,170)); mo,ta=moth(i,t,'pip'); C5=[GRN,YEL,ORG,RED,(.62,.25,.55)]; fv=W_(17,'FIVE')-.15
    def orb(c,fr): [leaf(c,1110+250*math.cos(u),520+85*math.sin(u),.30*pop(t,a+.15*q)*(1+.3*pop(t,fv,.35))+.001,u,C5[q]) for q,u in((q,t*2.4+q*1.257) for q in range(5)) if (math.sin(u)>0)==fr]
    f=fdraw(f,lambda c:(boy(c,700,930,.92,t,poses(t,[(0,'rest'),(fv,'cheer')]),0,(.9,-.2)),orb(c,False),pip(c,1110,520,1.4,t,mo,(-.3,0),ta),orb(c,True)),cm,rim=RM); return f
def s18(t,i):
    a,b=cut(18),TOTAL; cm=cam(t,a,b,(940,560,1.28),(960,540,1.0)); f=wood(t,cm,1,.62,(1420,560)); mo,ta=moth(i,t,'cap'); w=sm(a+.3,a+.7,t); ar=poses(t,[(0,'open'),(a+.3,'wave')]); ar=[ar[0],[ar[1][0],ar[1][1]+24*math.sin(t*10)*w]]; sy=W_(18,'SEE')-.1
    f=fdraw(f,lambda c:(boy(c,720,930,.92,t,ar,mo,(.15,0),talk=ta*.4),pip(c,1130,560,1.15,t,0,(0,0),shadow=935)),cm,tint=(.88,.84,.95),rim=((.4,.7,1),6,3)); f=fdraw(f,lambda c:falling(c,t,14,3,(.14,.32)),tint=(.8,.78,.95)); return fdraw(f,lambda c:label(c,'See you next time!',960,190,120,(1,1,1),t,sy))
CUTS=[(0,s0)]+[(cut(k),f) for k,f in((1,s1),(2,s2),(3,s3a))]+[(W_(2,'LATER')-.35,s2b)]+[(W_(3,'FULL')-.1,s3),(cut(4),s4),(cut(5),s5),(cut(6),s6a),(W_(6,'STOPS')-.45,s6)]+[(cut(k),globals()[f's{k}']) for k in range(7,19)]
CUTS.sort(key=lambda q:q[0])
P='pop'; SFX=[(P,W_(2,'GREEN')-.1,.3),(P,W_(1,'GREEN')-.1,.3),(P,W_(1,'NOW'),.3),(P,W_(3,'CHLOROPHYLL')-.1,.3),(P,W_(4,'BECAUSE'),.25),(P,W_(5,'YELLOW')-.1,.3),(P,W_(5,'ORANGE')-.1,.3),('shim',W_(7,'COLOURS')-.15,.2),(P,W_(8,'YELLOW')-.1,.3),(P,W_(8,'ORANGE')-.1,.3),(P,W_(8,'RED')-.1,.3),('ding',W_(8,'SURPRISE')-.1,.25),(P,W_(10,'SUNNY')-.15,.25),(P,W_(10,'COOL')-.15,.25),('shim',W_(10,'EXTRA')-.1,.15),('shim',W_(12,'GROW')-.3,.16),(P,W_(14,'TOUGH')-.1,.25),(P,W_(14,'WAXY')-.1,.25)]+[(P,W_(15,w)-.1,.25) for w in('AUTUMN','CHLOROPHYLL','SOIL')]+[(P,W_(16,'COUNT')-.1+.42*q,.28) for q in range(4)]+[('ding',W_(17,'FIVE')-.1,.22)]
if __name__=='__main__': ep.main(CUTS,SFX,bright=(s15,s14))
