"""LOOPS (see LOOPS.md). Main loop: why does a huge, heavy ship float?
line | opens | closes
0  | MAIN: why does a heavy ship float? |
1  | does it sink, or does it float? (the game) |
3-9 | a guess for each thing: stone, apple, coin, cork | each answer in the next line
6  | reminder: remember the air for our ship |
10 | | the secret: how heavy it is for its size
11 | should a huge ship not sink? | 12: MAIN: a giant bowl full of air
13 | can something that sinks learn to float? | 16: yes, as a boat
17 | the child's task |
"""
import ep; from ep import *; import sets,props; from props import *
L=[('cap',"Welcome back, explorers! A huge ship is so heavy. Why does it float?"),('pip',"Ooh, let us play a game to find out! Does it sink, or does it float?"),
('cap',"Great idea! We drop something into the water. If it goes down, it sinks. If it stays on top, it floats. But first, we guess! Here is a stone."),('pip',"Stones are heavy. I think it will sink!"),
('cap',"Splash! You were right. It sinks to the bottom. Now, an apple."),('pip',"Hmm, apples are heavy too, but I think it floats."),('cap',"It floats! An apple has little pockets of air inside. Remember that for our big ship! Next, a tiny coin."),('pip',"It is so small and light. It must float!"),
('cap',"Surprise! It sinks. Small does not mean light. A coin is made of metal, and metal is very heavy for its size. And a cork?"),('pip',"It is small like the coin, but I think it floats."),
('cap',"You are good at this! Here is the secret. It is not about big or small. It is about how heavy something is for its size. Scientists call this density."),('pip',"But a huge ship is so heavy! Should it not sink?"),
('cap',"Great thinking, Pip! A ship is made of heavy steel, but it is shaped like a giant bowl full of air. So overall, it is light for its size, and it floats."),('cap',"But can something that sinks learn to float? Let us test it with clay. First, a round ball of clay."),('pip',"A ball of clay? Sink!"),
('cap',"Yes, it sinks. Now we squeeze the very same clay into a little boat."),('pip',"Whoa, it floats! It is the same clay!"),('cap',"The boat shape holds air, just like the huge ship. So now it is light for its size. Here is your challenge. Find things at home, guess first, and then test them in a bowl of water."),
('pip',"I bet the spoon will sink!"),('cap',"Three words to learn: sink, float, and density."),('cap',"Thanks for playing. See you next time!")]
ep.load('sink_or_float_v6',L,lead=.35); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
CS,CF=(.36,.66,1.),(.42,.88,.45); TB=sets.table(805,('d9a066','8f5a32')); X0,X1,RIM,FL,WL=720,1330,455,812,540; CX=(X0+X1)/2
# ---------- items ----------
def item(c,k,x,y,s=1.,rot=0.,m=0.):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(max(.001,s),max(.001,s)); c.set_line_join(1); ol=lambda w=9:(c.set_source_rgb(*INK),c.set_line_width(w),c.stroke())
    if k=='stone': c.new_path(); c.move_to(-66,30); c.curve_to(-78,-20,-40,-50,0,-48); c.curve_to(44,-50,74,-20,66,26); c.curve_to(50,50,-50,52,-66,30); c.set_source(rad(-20,-24,5,0,0,85,(0,hx('c3c8d4')),(1,hx('5d6475')))); c.fill_preserve(); ol(); [disc(c,q,p,r,(.42,.46,.55)) for q,p,r in((-28,8,6),(24,-16,5),(34,18,7),(-4,26,4))]
    elif k=='apple':
        c.new_path(); c.move_to(0,-38); c.curve_to(30,-62,72,-40,66,8); c.curve_to(60,52,28,66,0,54); c.curve_to(-28,66,-60,52,-66,8); c.curve_to(-72,-40,-30,-62,0,-38); c.set_source(rad(-24,-20,5,0,5,82,(0,hx('ff8d7a')),(.4,hx('ee3b35')),(1,hx('9c1426')))); c.fill_preserve(); ol(); line(c,[(0,-36),(8,-68)],12,INK); line(c,[(0,-38),(7,-64)],5,(.5,.32,.18)); c.save(); c.translate(26,-64); c.rotate(-.35); c.scale(1,.5); disc(c,0,0,22,(.42,.78,.32),6); c.restore(); c.set_source_rgba(1,1,1,.55); c.save(); c.translate(-32,-16); c.rotate(.5); c.scale(.5,1); c.new_path(); c.arc(0,0,15,0,7); c.fill(); c.restore()
    elif k=='cut': 
        item(c,'apple',0,0,1); c.save(); c.translate(0,4); c.scale(.86,.88); c.new_path(); c.move_to(0,-36); c.curve_to(30,-58,70,-38,64,8); c.curve_to(58,50,28,62,0,50); c.curve_to(-28,62,-58,50,-64,8); c.curve_to(-70,-38,-30,-58,0,-36); c.set_source(rad(0,0,5,0,0,70,(0,(1,.99,.86)),(1,(.99,.92,.66)))); c.fill(); c.restore(); r=random.Random(3)
        for _ in range(30): u=r.uniform(0,6.28); q=r.uniform(20,46); disc(c,q*math.cos(u),4+q*.92*math.sin(u),r.uniform(2.5,5.5),(.70,.90,1),1.6,(.35,.62,.85))
        [(c.save(),c.translate(e*7,4),c.rotate(e*.3),c.scale(.55,1),disc(c,0,0,8,(.42,.22,.12)),c.restore()) for e in(-1,1)]
    elif k=='coin': disc(c,0,0,38,hx('f2b632')[:3],8); c.set_source(lin(-30,-30,30,30,(0,hx('ffe794')),(1,hx('d08c14')))); c.new_path(); c.arc(0,0,33,0,7); c.fill(); c.new_path(); c.arc(0,0,25,0,7); c.set_source_rgba(.6,.38,.05,.8); c.set_line_width(4); c.stroke(); text(c,'1',0,0,34,(.62,.38,.05),1,0)
    elif k=='cork':
        c.new_path(); c.move_to(-26,-42); c.line_to(26,-42); c.line_to(22,42); c.line_to(-22,42); c.close_path(); c.set_source(lin(-26,0,26,0,(0,hx('e8bd84')),(.4,hx('d5a064')),(1,hx('9a6838')))); c.fill_preserve(); ol(8); r=random.Random(5); [disc(c,r.uniform(-19,18),r.uniform(-34,34),r.uniform(1.5,3.5),(.55,.35,.18)) for _ in range(13)]
    elif k in('clay','boat'):
        q=1. if k=='boat' else m; P=lambda a,b:(lerp(a[0],b[0],q),lerp(a[1],b[1],q)); c.new_path()  # ball -> boat
        c.move_to(*P((-56,0),(-112,-34))); c.curve_to(*P((-56,-31),(-60,-26)),*P((-31,-56),(-50,-24)),*P((0,-56),(0,-20))); c.curve_to(*P((31,-56),(50,-24)),*P((56,-31),(60,-26)),*P((56,0),(112,-34))); c.curve_to(*P((56,31),(98,30)),*P((31,56),(50,52)),*P((0,56),(0,52))); c.curve_to(*P((-31,56),(-50,52)),*P((-56,31),(-98,30)),*P((-56,0),(-112,-34))); c.close_path(); c.set_source(rad(-24,-26,5,0,6,lerp(74,125,q),(0,hx('ffab73')),(.5,hx('ee6f3c')),(1,hx('a83c1c')))); c.fill_preserve(); ol()
        if q>.6: c.new_path(); c.move_to(-92,-24); c.curve_to(-50,-14,50,-14,92,-24); c.curve_to(60,4,-60,4,-92,-24); c.close_path(); c.set_source_rgba(.45,.14,.06,(q-.6)*2.2); c.fill()
    elif k=='spoon': line(c,[(-18,0),(120,-6)],24,INK); line(c,[(-18,0),(118,-6)],11,hx('cfd6e2')[:3]); c.save(); c.translate(-52,0); c.scale(1.35,.85); c.new_path(); c.arc(0,0,34,0,7); c.restore(); c.set_source(lin(-90,-20,-20,25,(0,hx('f6f9ff')),(1,hx('8e9ab0')))); c.fill_preserve(); ol(8)
    c.restore()
def hand(x,y,k,p): u,f=map(math.radians,p); return x+k*(50+72*math.sin(u)+92*math.sin(f)),y+k*(-308+72*math.cos(u)+92*math.cos(f))
FLOATS={'apple':-6,'cork':2,'boat':-14}; REST={'stone':FL-44,'coin':FL-46,'clay':FL-54,'spoon':FL-26}
CPX,CPY,CPK=430,985,1.0; HOLD=((22,8),(72,96)); TOSS=((22,8),(140,168))
def state(t,t0,k,x=CX):
    """position of a tossed item, t0 = the moment it meets the water"""
    hx_,hy=hand(CPX,CPY,CPK,HOLD[1]); T=.55
    if t<t0-T: return hx_+16,hy-34,0
    if t<t0: u=(t-t0+T)/T; return lerp(hx_+16,x,u),lerp(hy-34,WL,u)-300*4*u*(1-u)*.62,u*(3 if k!='boat' else .0)
    q=t-t0
    if k in FLOATS: d=80*math.exp(-1.7*q)*math.sin(6.2*q)*(1 if k!='boat' else .35); return x+10*math.sin(q*1.2),WL+FLOATS[k]+d+4*math.sin(t*2.4),.16*math.sin(q*2.2)*math.exp(-.4*q)+(1.35 if k=='cork' else 0)*sm(.0,.6,q)
    D=1.15 if k!='coin' else 1.3; u=cl(q/D); y=lerp(WL,REST[k],u*(1.7-.7*u)); return x+(46*math.sin(q*6)*(1-u) if k=='coin' else 14*math.sin(q*4)*(1-u)),y,((1.2*math.sin(q*7)*(1-u)) if k=='coin' else .5*math.sin(q*3)*(1-u))
def tank(c,t,objs=(),hit=None,wlv=0):
    """glass tank: back wall, things, water in front, glass"""
    c.save(); c.translate(CX,FL+8); c.scale(1,.07); c.set_source(rad(0,0,200,0,0,390,(0,(0,0,0,.45)),(1,(0,0,0,0)))); c.arc(0,0,390,0,7); c.fill(); c.restore()
    c.set_source_rgba(.85,.96,1,.28); c.rectangle(X0,RIM,X1-X0,FL-RIM); c.fill(); A=0
    if hit and t>hit: A=26*math.exp(-1.9*(t-hit))
    surf=lambda x:WL+A*math.cos((abs(x-CX)*.035)-(t-(hit or 0))*11)*math.exp(-abs(x-CX)*.0022)+3*math.sin(x*.02+t*2)
    for k,x,y,s,r in objs: 
        if y>WL-120 or True: item(c,k,x,y,s,r)
    c.new_path(); c.move_to(X0,FL); [c.line_to(x,surf(x)) for x in range(X0,X1+1,10)]; c.line_to(X1,FL); c.close_path(); p=c.copy_path(); c.set_source(lin(0,WL,0,FL,(0,(.42,.80,1,.50)),(1,(.08,.42,.88,.62)))); c.fill_preserve(); c.save(); c.clip()
    for q in range(7): x=X0-60+q*110+30*math.sin(t*.7+q); c.new_path(); c.move_to(x,WL-20); c.line_to(x+34,WL-20); c.line_to(x+120,FL); c.line_to(x+50,FL); c.close_path(); c.set_source(lin(0,WL,0,FL,(0,(1,1,1,.24)),(1,(1,1,1,0)))); c.fill()
    r=random.Random(4); [disc(c,r.uniform(X0+20,X1-20),FL-((t*r.uniform(25,60)+r.random()*400)%(FL-WL)),r.uniform(2,5),(1,1,1,.45)) for _ in range(12)]; c.restore()
    c.new_path(); [c.line_to(x,surf(x)) for x in range(X0,X1+1,10)]; c.set_source_rgba(.95,1,1,.9); c.set_line_width(7); c.stroke()
    if hit and t>hit:
        q=t-hit; r=random.Random(int(hit*10))
        for _ in range(26): vx=r.uniform(-330,330); vy=-r.uniform(300,820); y=WL+vy*q+950*q*q; x=CX+vx*q; (disc(c,x,y,r.uniform(5,14)*(1-.3*q),(.62,.88,1,.95),3,(.2,.5,.85)) if y<WL+4 else None)
        for z in range(14): b=r.uniform(.05,.9); yb=REST['stone']-(q-b)*r.uniform(140,240); (disc(c,CX+r.uniform(-60,60)+8*math.sin(q*9+z),yb,r.uniform(4,10),(1,1,1,.35),2.5,(.85,.97,1)) if q>b and yb>WL+10 else None)
    c.set_line_join(1); c.new_path(); c.move_to(X0,RIM); c.line_to(X0,FL); c.line_to(X1,FL); c.line_to(X1,RIM); c.set_source_rgb(*INK); c.set_line_width(24); c.stroke_preserve(); c.set_source_rgba(.86,.96,1,1); c.set_line_width(11); c.stroke()
    c.set_source_rgba(1,1,1,.42); rrect(c,X0+30,RIM+24,16,230,8); c.fill(); rrect(c,X0+56,RIM+24,8,140,4); c.fill()
def yard(t,cm,cap_=None,pip_=None,objs=(),hit=None,after=None,dusk=0.,held=None):
    f=wood(t,cm,0,dusk,(1500,150)); f=fdraw(f,lambda c:boy(c,**cap_,shadow=0),cm,rim=RM) if cap_ else f; T=1-.4*dusk; f=over(f,plate(TB,cm,1.),tint=(T,T,T))
    def d(c):
        tank(c,t,objs,hit)
        if pip_: pip(c,**pip_)
        if after: after(c)
    return fdraw(f,d,cm,rim=RM,tint=(T,T*.95,T) if dusk else None)
def CAPD(t,arms,mo,ta,look): return dict(x=CPX,y=CPY,k=CPK,t=t,arms=arms,mouth=mo,talk=ta*.5,look=look)
def PIPD(t,mo=0,ta=0,look=(-.8,.3),x=1560,y=560): return dict(x=x,y=y,k=1.25,t=t,mouth=mo,talk=ta,look=look)
def arrow(c,x,y,L_,d,col,k):
    if k<=.02: return
    c.save(); c.translate(x,y); c.scale(k,k*d); c.new_path()
    for p in((-26,-L_/2),(26,-L_/2),(26,L_/2-60),(66,L_/2-60),(0,L_/2+20),(-66,L_/2-60),(-26,L_/2-60)): c.line_to(*p)
    c.close_path(); c.set_line_join(1); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke(); c.restore()
def verdict(c,sink,t,t0,x=1025,y=170): k=pop(t,t0); text(c,'IT SINKS!' if sink else 'IT FLOATS!',x,y,150,CS if sink else CF,1,.18,scale=k)
def tossarms(t,t0): return poses2(t,[(0,HOLD),(t0-.62,TOSS),(t0+.5,((22,8),(98,120)))])
def poses2(t,ks):
    P=[list(q) for q in ks[0][1]]
    for t0,q in ks[1:]:
        if t<=t0: break
        k=back((t-t0)/.35,1.2); P=[[lerp(P[i][j],q[i][j],k) for j in(0,1)] for i in(0,1)]
    return P
# ---------- scenes ----------
def s0(t,i):   # opens the main loop with the ship itself
    a,b=cut(0),cut(1); cm=cam(t,a,b,(960,560,1.0),(1010,540,1.12)); mo,ta=moth(i,t,'cap'); hu=W_(0,'HUGE')-.15; he=W_(0,'HEAVY')-.1; wy=W_(0,'WHY')-.15; fl=W_(0,'FLOAT')-.1
    f=sea(t,cm,lambda c:ship(c,lerp(1560,1180,sm(a-.6,he,t)),750+9*math.sin(t*2),1.08,0,t))
    f=fdraw(f,lambda c:(boy(c,390,1080,1.05,t,poses(t,[(0,'wave'),(hu,'both'),(he,'point'),(wy,'shrug')]),mo,(.1,0) if t<hu else (.9,-.1),talk=ta*.6,shadow=0),pip(c,665,395+14*math.sin(t*2),.95,t,0,(.9,.3))),cm,rim=((1,.95,.8),-4,3)); c=LA.clear()
    label(c,'SO HEAVY!',1200,120,130,(.80,.86,1),t,he,wy); label(c,'WHY DOES IT FLOAT?',1160,120,118,(1,.86,.25),t,wy); return over(f,LA.arr())
def s1(t,i):
    a,b=cut(1),cut(2); cm=cam(t,a,b,(1420,520,1.4),(1440,530,1.55)); mo,ta=moth(i,t,'pip'); f=yard(t,cm,None,dict(PIPD(t,mo,ta,(-.3,0),x=1500,y=500),k=1.45,rot=360*sm(a+.1,a+.8,t)))
    c=LA.clear(); label(c,'SINK',560,150,150,CS,t,W_(1,'SINK')-.1); label(c,'or',865,165,96,(1,1,1),t,W_(1,'OR')-.1); label(c,'FLOAT?',1290,150,150,CF,t,W_(1,'FLOAT')-.1); return over(f,LA.arr())
def s2(t,i):
    a,b=cut(2),cut(3); cm=cam(t,a,b,(930,560,1.05),(900,560,1.16)); mo,ta=moth(i,t,'cap'); dn=W_(2,'DOWN')-.15; tp=W_(2,'TOP')-.2; gs=W_(2,'GUESS')-.1; st=W_(2,'STONE')-.35; hit=W_(2,'WATER')-.05
    def af(c): arrow(c,CX-120,680,170,1,CS,pop(t,dn)*(1-sm(gs-.2,gs,t))); arrow(c,CX+120,610,170,-1,CF,pop(t,tp)*(1-sm(gs-.2,gs,t)))
    ar=poses2(t,[(0,((22,8),(22,8))),(W_(2,'DROP')-.2,TOSS),(dn,((22,8),(92,104))),(gs,((22,8),(48,205))),(st-.1,HOLD)]); hx_,hy=hand(CPX,CPY,CPK,HOLD[1])
    f=yard(t,cm,CAPD(t,ar,mo,ta,(.9,.2) if t<gs else (.1,-.2) if t<st else (.8,.4)),PIPD(t),hit=hit,after=lambda c:(af(c),item(c,'stone',hx_+16,hy-34,pop(t,st)) if t>st else 0)); c=LA.clear(); label(c,'SINKS',740,190,120,CS,t,W_(2,'SINKS')-.1,gs); label(c,'FLOATS',1290,190,120,CF,t,W_(2,'FLOATS')-.1,gs); label(c,'GUESS FIRST!',960,190,140,(1,.86,.2),t,gs,st); return over(f,LA.arr())
def vote(k,li,sink,word,sz=2.6,bg=0):
    def s(t,i):
        a,b=cut(li),cut(li+1); cm=cam(t,a,b,(960,540,1.0),(960,540,1.1)); f=macro(t,cm,bg); mo,ta=moth(i,t,'pip'); tv=W_(li,word)-.15; v=back(cl((t-tv)/.45),1.2); xs=430 if sink else 1490; X=lerp(960,xs,v*.33)
        f=glow(f,960,330,520,(190,255,255),.35)
        def d(c):
            q=pop(t,a+.05,.5); item(c,k,960,320+10*math.sin(t*2),sz*q,.10*math.sin(t*1.7))
            for x,s_,col,nm,dr in((430,sink,CS,'SINK',1),(1490,not sink,CF,'FLOAT',-1)):
                e=(1+.16*v) if s_ else (1-.14*v); al=1 if s_ else 1-.55*v; kk=pop(t,a+.15)*e; panel(c,x,640,430,330,lin(0,-165,0,165,(0,mix(col,(1,1,1),.35)),(1,mix(col,(0,0,.2),.25))),kk,edge=(1,1,1) if s_ and v>.3 else INK,ew=14 if s_ and v>.3 else 10); arrow(c,x,585,120,dr,(1,1,1),.8*kk); text(c,nm,x,725*1.0,92,(1,1,1),1,.2,scale=kk)
                if not s_ and v>.02: c.save(); c.translate(x,640); c.scale(kk+.001,kk+.001); rrect(c,-215,-165,430,330,44); c.set_source_rgba(.1,.2,.15,.45*v); c.fill(); c.restore()
            pip(c,X,680-60*math.sin(math.pi*cl(v)),1.35,t,mo,((-.9 if sink else .9)*cl(v),-.8*(1-cl(v))+.1),ta)
        return fdraw(f,d,cm,rim=((.8,1,.9),-4,3))
    return s
_b=lambda a,b,q,sd:props.macro([a,b]+q,sd)
MV=[MG,_b((.30,.60,.92),(.10,.22,.55),[(.55,.85,1),(.35,.6,1),(.8,.95,1),(.45,.5,.95)],5),_b((.62,.45,.90),(.28,.16,.50),[(.9,.6,.95),(.6,.5,1),(1,.8,.95),(.45,.4,.9)],6),_b((.98,.66,.30),(.62,.26,.18),[(1,.85,.4),(1,.6,.35),(1,.95,.7),(.95,.45,.4)],7),_b((.20,.68,.66),(.06,.30,.38),[(.5,.95,.85),(.25,.75,.75),(.85,1,.9),(.2,.55,.7)],8)]
def macro(t,cm,q=0): f=plate(MV[q],cm,.25); return glow(f,1500,60,1000,(160,230,255),.22)
def reveal(k,li,sink,hitw,nk,nw,extra=None,off=0.,verd=.35):
    def s(t,i):
        a,b=cut(li),cut(li+1); hit=W_(li,hitw)+off; hit=max(hit,a+.62); tn=W_(li,nw)-.3 if nk else 1e9; cm=cam(t,a,b,(930,560,1.08),(985,590,1.26)); mo,ta=moth(i,t,'cap'); x,y,r=state(t,hit,k); hx_,hy=hand(CPX,CPY,CPK,HOLD[1])
        ar=tossarms(t,hit) if t<tn-.35 else poses2(t,[(0,((22,8),(98,120))),(tn-.3,HOLD)]); ob=[(k,x,y,1.,r)]
        f=yard(t,cm,CAPD(t,ar,mo,ta,(.9,.2) if t<tn else (.8,.4)),PIPD(t,look=(-.8,.4 if not sink else .8)),ob if t>hit-.12 else (),hit,after=lambda c:(item(c,k,x,y,1.,r) if t<=hit-.12 else 0,item(c,nk,hx_+16,hy-34,pop(t,tn)*1.0) if t>tn else 0,extra(c,t) if extra else 0)); c=LA.clear()
        if t<tn-.1: verdict(c,sink,t,hit+verd)
        return over(f,LA.arr())
    return s
s4=reveal('stone',4,True,'SPLASH','apple','APPLE')
def s6(t,i):
    a,b=cut(6),cut(7); an=W_(6,'AN')-.15; nx=W_(6,'NEXT')-.2
    if t<an or t>=nx: return S6(t,i)
    cm=cam(t,an,nx,(960,540,1.0),(980,540,1.14)); f=macro(t,cm); mo,ta=moth(i,t,'cap'); p=W_(6,'POCKETS')-.15
    def d(c):
        boy(c,430,1060,1.2,t,poses(t,[(0,'open'),(p,'point')]),mo,(.9,-.2),talk=ta*.6,shadow=0); item(c,'apple' if t<p else 'cut',1130,540,3.8*(1+.08*math.exp(-5*max(0,t-p))),.05*math.sin(t*2))
        if t>p: r=random.Random(5); [(lambda q,u:disc(c,1130+(150+190*q)*math.cos(u),540+(150+190*q)*math.sin(u)-70*q,13*math.sin(math.pi*q)+.1,(.78,.94,1,.85*math.sin(math.pi*q)),4,(.3,.6,.9)))(((t*.5+r.random())%1),r.uniform(0,6.28)) for _ in range(20)]
    f=fdraw(f,d,cm,rim=((.8,1,.9),-4,3)); c=LA.clear(); label(c,'AIR INSIDE',1160,105,110,(.65,.90,1),t,W_(6,'AIR')-.1); return over(f,LA.arr())
S6=reveal('apple',6,False,'IT','coin','COIN')
S8=reveal('coin',8,True,'SURPRISE','cork','CORK',verd=.9)
def balance(c,x,y,tilt,left,right,k=1):
    c.save(); c.translate(x,y); c.scale(k,k); c.new_path(); c.move_to(-120,330); c.line_to(120,330); c.line_to(80,290); c.line_to(-80,290); c.close_path(); c.set_source(lin(0,290,0,330,(0,hx('ffd97a')),(1,hx('b97a20')))); c.set_line_join(1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke(); line(c,[(0,0),(0,292)],36,INK); line(c,[(0,0),(0,292)],18,hx('e8ad42')[:3]); dx,dy=330*math.cos(tilt),330*math.sin(tilt)
    for s_,it in((-1,left),(1,right)):
        px,py=s_*dx,s_*dy; line(c,[(px,py),(px-90,py+150)],6,INK); line(c,[(px,py),(px+90,py+150)],6,INK); it(c,px,py+150); c.new_path(); c.arc(px,py+145,112,.12*math.pi,.88*math.pi); c.close_path(); c.set_source(lin(px-100,0,px+100,0,(0,hx('ffe08a')),(1,hx('c98a28')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
    line(c,[(-dx,-dy),(dx,dy)],34,INK); line(c,[(-dx,-dy),(dx,dy)],16,hx('ffcf62')[:3]); disc(c,0,0,26,hx('fff0b8')[:3],9); c.restore()
def s8(t,i):
    sm_=W_(8,'SMALL')-.2; an=W_(8,'AND',1)-.15
    if t<sm_ or t>=an: return S8(t,i)
    cm=cam(t,sm_,an,(980,540,1.0),(1010,540,1.13)); f=macro(t,cm,2); mo,ta=moth(i,t,'cap'); me=W_(8,'METAL')-.2; tl=-.30*back(cl((t-me)/.7),2.2) if t>me else .03*math.sin(t*2)
    def d(c): boy(c,380,1060,1.15,t,poses(t,[(0,'shrug'),(me,'point')]),mo,(.9,-.1),talk=ta*.6,shadow=0); balance(c,1210,400,tl,lambda c,x,y:item(c,'coin',x,y-8,1.5),lambda c,x,y:item(c,'cork',x,y-20,1.0),1)
    f=fdraw(f,d,cm,rim=((.8,1,.9),-4,3)); c=LA.clear(); label(c,'SMALL is not always LIGHT',1080,130,84,(1,1,1),t,sm_+.1,me); label(c,'HEAVY for its size',1090,110,104,CS,t,W_(8,'HEAVY')-.1); return over(f,LA.arr())
DEN=sky((0,hx('1a2f74')),(1,hx('2f7fd0')))
def cube(c,x,y,s,col,n,seed,t,k):
    if k<=.02: return
    c.save(); c.translate(x,y); c.scale(k,k); d=s*.32; c.set_line_join(1)
    for pts,q in((((-s,-s),(s,-s),(s,s),(-s,s)),0),(((-s,-s),(-s+d,-s-d),(s+d,-s-d),(s,-s)),.3),(((s,-s),(s+d,-s-d),(s+d,s-d),(s,s)),-.25)): c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); c.set_source_rgb(*mix(col,(1,1,1) if q>0 else (0,0,.1),abs(q))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(10); c.stroke()
    r=random.Random(seed); g=int(math.ceil(math.sqrt(n)))
    for z in range(n): px=-s+ (z%g+.5)*2*s/g+r.uniform(-4,4)+3*math.sin(t*3+z); py=-s+(z//g+.5)*2*s/g+r.uniform(-4,4); disc(c,px,py,min(17,s/g*.72),mix(col,(0,0,.12),.55),0); disc(c,px-4,py-4,4,(1,1,1,.5))
    c.restore()
S10=reveal('cork',10,False,'YOU',None,'YOU',off=.55)
def s10(t,i):
    a,b=cut(10),cut(11); h=W_(10,'HERE')-.2
    if t<h: return S10(t,i)
    cm=cam(t,h,b,(960,540,1.0),(960,540,1.09)); f=plate(DEN,cm,.1); f=glow(f,960,480,900,(220,160,70),.4); mo,ta=moth(i,t,'cap'); ab=W_(10,'HOW')-.25; bg=W_(10,'BIG')-.15; de=W_(10,'DENSITY')-.15
    def d(c):
        boy(c,250,1010,.95,t,poses(t,[(0,'pointup'),(bg-.4,'shrug'),(ab,'point'),(de,'cheer')]),mo,(.9,-.2),talk=ta*.6,shadow=0); pip(c,1670,300,.9,t,0,(-.9,.4)); m=1-sm(ab-.15,ab+.1,t)
        if m>0.02 and t>bg-.6: item(c,'apple',830,470,2.3*pop(t,bg)*m,.05*math.sin(t*2)); item(c,'cork',1290,500,1.1*pop(t,W_(10,'SMALL')-.15)*m)
        if t>ab: cube(c,740,470,150,hx('8d9ab8')[:3],36,1,t,pop(t,ab)); cube(c,1290,470,150,hx('dca864')[:3],7,2,t,pop(t,ab+.25)); [text(c,s_,x,700,54,(1,1,1),1,.2,scale=pop(t,q)) for s_,x,q in(('metal: packed full',750,W_(10,'HEAVY')-.1),('cork: lots of air',1330,W_(10,'HEAVY')+.35))]; [text(c,s_,x,795,84,q,1,.2,scale=pop(t,W_(10,'SIZE')+w)) for s_,x,q,w in(('SINKS',760,CS,.1),('FLOATS',1310,CF,.35))]
    f=fdraw(f,d,cm,rim=((1,.9,.7),-4,3)); c=LA.clear(); 
    if t<ab: label(c,'BIG',830,190,130,(1,1,1),t,bg); label(c,'or small?',1290,200,84,(1,1,1),t,W_(10,'SMALL')-.15)
    label(c,'Same size!',1020,150,100,(1,.86,.25),t,ab+.5,de); label(c,'DENSITY',1020,150,160,(1,.86,.25),t,de); return over(f,LA.arr())
# ---------- sea ----------
SKS2=sky((0,hx('3f93e6')),(.7,hx('bfe6fb')),(1,hx('eafaff')))
def ship(c,x,y,s,cutv,t):
    c.save(); c.translate(x,y); c.rotate(.02*math.sin(t*1.3)); c.scale(s,s); c.set_line_join(1); ol=lambda w=11:(c.set_source_rgb(*INK),c.set_line_width(w),c.stroke())
    for q in range(4): w,h=300-52*q,58; rrect(c,-w/2-60,-190-h*q-h,w,h+4,10); c.set_source(lin(-150,0,110,0,(0,(1,1,1)),(1,(.80,.86,.94)))); c.fill_preserve(); ol(9); [disc(c,-w/2-60+38+z*46,-190-h*q-h/2,10,(.35,.68,.95),5) for z in range(int((w-40)/46))]
    for q,xx in enumerate((150,235)): rrect(c,xx-32,-330+q*16,64,150-q*16,8); c.set_source(lin(xx-32,0,xx+32,0,(0,hx('ff7d62')),(1,hx('b9362a')))); c.fill_preserve(); ol(9); c.set_source_rgb(.15,.17,.25); c.rectangle(xx-32,-330+q*16,64,24); c.fill(); [disc(c,xx+20+p*150,-350-p*130+q*14,16+44*p,(1,1,1,.55*(1-p))) for p in [((t*.28+z/4)%1) for z in range(4)]]
    P=lambda:(c.new_path(),c.move_to(-430,-190),c.line_to(450,-190),c.curve_to(420,-60,380,60,320,110),c.line_to(-330,110),c.curve_to(-390,60,-420,-60,-430,-190),c.close_path())
    P(); c.set_source(lin(0,-190,0,110,(0,hx('3d5fae')),(.55,hx('24407f')),(.56,hx('d64a3c')),(1,hx('96271f')))); c.fill_preserve(); ol(14)
    if cutv>0: 
        c.save(); c.translate(0,-40); c.scale(.86,.78); c.translate(0,40); P(); c.set_source_rgba(.80,.94,1,cutv); c.fill_preserve(); c.set_source_rgba(*INK,cutv); c.set_line_width(9); c.stroke(); c.restore(); r=random.Random(2); [disc(c,r.uniform(-300,300)+14*math.sin(t+z),-40+r.uniform(-100,95)+10*math.sin(t*1.4+z),r.uniform(8,20),(1,1,1,.55*cutv),3,(.45,.72,.92)) for z in range(26)]; text(c,'AIR',0,-36,130*1.0,(1,1,1),1,.2,scale=back(cutv))
    else: [disc(c,-330+z*82,-120,17,(.75,.92,1),7) for z in range(9)]
    c.restore()
def sea(t,cm,fn,front=.62):
    f=plate(SKS2,cm,.1); f=glow(f,1550,140,600,(170,230,255),.5); f=over(f,plate(CL,Cam(cm.cx-t*9,cm.cy,cm.z),.25,cv2.BORDER_CONSTANT))
    def wave(c,y,a,sp,c1,c2,al=1): c.new_path(); c.move_to(-300,1300); [c.line_to(x,y+a*math.sin(x*.011+t*sp)+a*.5*math.sin(x*.023-t*sp*1.3)) for x in range(-300,2230,16)]; c.line_to(2230,1300); c.close_path(); c.set_source(lin(0,y,0,1150,(0,c1+(al,)),(1,c2+(al,)))); c.fill()
    f=fdraw(f,lambda c:(wave(c,610,8,.8,(.36,.72,.95),(.10,.38,.75)),wave(c,655,11,1.0,(.25,.62,.92),(.07,.32,.70))),cm); f=fdraw(f,fn,cm,rim=((1,.95,.8),-4,3)); return fdraw(f,lambda c:(wave(c,735,14,1.25,(.30,.70,.97),(.05,.28,.66),front),wave(c,850,16,1.5,(.20,.58,.92),(.03,.22,.58),.8)),cm)
def s11(t,i):
    a,b=cut(11),cut(12); cm=cam(t,a,b,(960,560,1.0),(1000,540,1.08)); mo,ta=moth(i,t,'pip'); x=lerp(1700,1230,sm(a-.4,b,t)); f=sea(t,cm,lambda c:ship(c,x,740,1.15,0,t)); return fdraw(f,lambda c:pip(c,440,430,1.5,t,mo,(.9,-.1),ta),cm,rim=((1,.95,.8),-4,3))
def s12(t,i):
    a,b=cut(12),cut(13); cm=cam(t,a,b,(980,560,1.04),(1030,600,1.22)); mo,ta=moth(i,t,'cap'); bw=W_(12,'BOWL')-.2; fl=W_(12,'FLOATS')-.15; cv=sm(bw,bw+.4,t); f=sea(t,cm,lambda c:ship(c,1130,765+(9*math.sin(t*2)),1.03,cv,t),.42 if cv>0 else .62)
    f=fdraw(f,lambda c:boy(c,390,1080,1.05,t,poses(t,[(0,'cheer'),(W_(12,'HEAVY')-.2,'point'),(bw,'both'),(fl,'cheer')]),mo,(.9,-.1),talk=ta*.6,shadow=0),cm,rim=((1,.95,.8),-4,3)); c=LA.clear(); label(c,'HEAVY STEEL',1130,105,110,(.80,.86,1),t,W_(12,'HEAVY')-.1,bw); label(c,'LIGHT for its size',1090,105,104,(1,.86,.25),t,W_(12,'LIGHT')-.1,fl); label(c,'IT FLOATS!',1130,115,140,CF,t,fl); return over(f,LA.arr())
def s13(t,i):
    a,b=cut(13),cut(14); cm=cam(t,a,b,(930,560,1.08),(820,580,1.26)); mo,ta=moth(i,t,'cap'); tb=W_(13,'BALL')-.45; hx_,hy=hand(CPX,CPY,CPK,HOLD[1]); return yard(t,cm,CAPD(t,poses2(t,[(0,((62,108),(62,108))),(tb-.2,HOLD)]),mo,ta,(.6,.1)),PIPD(t),after=lambda c:item(c,'clay',hx_+16,hy-44,pop(t,tb)*1.05) if t>tb else 0)
S15=reveal('clay',15,True,'YES',None,'YES')
def s15(t,i):
    n=W_(15,'NOW')-.2; b=cut(16)
    if t<n: return S15(t,i)
    cm=cam(t,n,b,(960,540,1.0),(990,530,1.16)); f=macro(t,cm,4); mo,ta=moth(i,t,'cap'); q=W_(15,'SQUEEZE')-.1; m=back(cl((t-q)/(b-q-.5)),.5); w=math.sin((t-q)*13)*sm(q,q+.2,t)*(1-sm(b-.8,b-.5,t))
    def d(c): boy(c,420,1060,1.2,t,poses(t,[(0,'both'),(q,'hold')]),mo,(.9,0),talk=ta*.5,shadow=0); c.save(); c.translate(1160,500); c.scale(1+.09*w,1-.09*w); item(c,'clay',0,0,3.0,.04*w,cl(m,0,1.05)); c.restore(); [line(c,[(1160+e*(330+30*w),500),(1160+e*(400+30*w),500)],16,(1,1,1,.8*abs(w))) for e in(-1,1)]
    f=fdraw(f,d,cm,rim=((.8,1,.9),-4,3)); c=LA.clear(); label(c,'SAME CLAY',1120,130,120,(1,.70,.45),t,W_(15,'SAME')-.1); return over(f,LA.arr())
def s16(t,i):
    a,b=cut(16),cut(17); hit=a+.62; cm=cam(t,a,b,(1000,580,1.2),(1080,590,1.4)); mo,ta=moth(i,t,'pip'); x,y,r=state(t,hit,'boat'); f=yard(t,cm,CAPD(t,tossarms(t,hit),0,0,(.9,.2)),PIPD(t,mo,ta,(-.8,.3)),[('boat',x,y,1.15,r)] if t>hit-.12 else (),hit,after=lambda c:item(c,'boat',x,y,1.15,r) if t<=hit-.12 else 0); c=LA.clear(); verdict(c,False,t,W_(16,'FLOATS')); return over(f,LA.arr())
def s17(t,i):
    a,b=cut(17),cut(18); h=W_(17,'HERE')-.2; mo,ta=moth(i,t,'cap')
    if t<h:
        cm=cam(t,a,h,(1030,560,1.5),(1030,540,1.75)); ai=W_(17,'AIR')-.2; x,y,r=state(t,a-3,'boat')
        def af(c): 
            q=random.Random(3); k=sm(ai,ai+.4,t); [disc(c,x+q.uniform(-78,78),y-30-abs(q.gauss(0,16))+5*math.sin(t*3+z),q.uniform(5,12)*k+.01,(.9,.98,1,.8*k),3,(.35,.65,.92)) for z in range(16)]
        f=yard(t,cm,CAPD(t,poses(t,[(0,'point')]),mo,ta,(.9,.2)),None,[('boat',x,y,1.3,r)],a-3,after=af); c=LA.clear(); label(c,'AIR',cm.pt(x,0)[0],210,150,(.72,.92,1),t,ai); return over(f,LA.arr())
    cm=cam(t,h,b,(940,560,1.04),(970,560,1.15)); fd=W_(17,'FIND')-.1; gu=W_(17,'GUESS')-.1; te=W_(17,'TEST')-.1; f=wood(t,cm,0,0,(1500,150)); f=fdraw(f,lambda c:boy(c,CPX,CPY,CPK,t,poses(t,[(0,'open'),(gu,'think'),(te,'point')]),mo,(.8,.2) if t>fd else (.1,0),talk=ta*.6,shadow=0),cm,rim=RM); f=over(f,plate(TB,cm,1.))
    def d(c):
        c.save(); c.translate(1420,FL+30); c.scale(1,.09); c.set_source(rad(0,0,60,0,0,300,(0,(0,0,0,.45)),(1,(0,0,0,0)))); c.arc(0,0,300,0,7); c.fill(); c.restore(); r=lambda q:back(cl((t-q)/.45))
        X=1420; c.save(); c.translate(X,640); c.scale(1,.2); disc(c,0,0,245,(.93,.97,1),10); c.restore(); c.save(); c.translate(X,652+3*math.sin(t*2)); c.scale(1,.17); disc(c,0,0,216,(.40,.76,.98)); c.restore()
        if t>te: k,dy=('cork',math.sin(t*3)*5); item(c,'cork',X+70,640+dy,.95,1.3)
        c.new_path(); c.move_to(X-245,645); c.curve_to(X-235,860,X-120,872,X,872); c.curve_to(X+120,872,X+235,860,X+245,645); c.curve_to(X+180,712,X-180,712,X-245,645); c.close_path(); c.set_source(lin(X-240,0,X+240,0,(0,hx('ff9fc0')),(.4,hx('ff7aa8')),(1,hx('b83a72')))); c.set_line_join(1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke(); [disc(c,X+q*92,790-abs(q)*8,15,(1,.92,.96,.9)) for q in(-1.5,-.5,.5,1.5)]
        for z,(kd,x,y,s_,ro) in enumerate((('spoon',800,840,.95,-.05),('apple',980,800,.95,0),('coin',620,850,.9,0),('cork',1105,812,.85,0))): item(c,kd,x,y-60*(1-cl((t-fd-.18*z)/.3)),s_*r(fd+.18*z)*(1 if not(kd=='cork' and t>te) else 0),ro)
    f=fdraw(f,d,cm,rim=RM); c=LA.clear(); label(c,'YOUR CHALLENGE',960,150,130,(1,.86,.25),t,h+.15,gu); label(c,'1. Guess',760,150,110,CS,t,gu); label(c,'2. Test!',1240,150,110,CF,t,te); return over(f,LA.arr())
def s18(t,i):
    a,b=cut(18),cut(19); cm=cam(t,a,b,(1120,560,1.2),(1150,570,1.36)); mo,ta=moth(i,t,'pip'); hit=W_(18,'SINK')+.1; x,y,r=state(t,hit,'spoon'); 
    if t<hit: u=cl((t-hit+.35)/.35); x,y,r=lerp(1440,CX,u),lerp(400,WL,u)-90*4*u*(1-u),-.5+.5*u
    return yard(t,cm,None,PIPD(t,mo,ta,(-.8,.2),x=1540,y=420),[('spoon',x,y,1.,r)] if t>hit-.05 else (),hit,after=lambda c:item(c,'spoon',x,y,1.,r) if t<=hit-.05 else 0)
def s19(t,i):
    a,b=cut(19),cut(20); cm=cam(t,a,b,(930,530,1.),(990,545,1.05)); f=cv2.resize(cv2.GaussianBlur(cv2.resize(wood(t,cm,0),(960,540)),(0,0),4),(W,H)); c=LA.clear()
    def draw(c,j,p,t):
        if j<2:
            c.set_source(lin(0,-195,0,195,(0,hx('d9f2ff')),(.3,hx('d9f2ff')),(.31,hx('6cc4fb')),(1,hx('1c62c4')))); c.paint(); k=('stone','apple')[j]; y=lerp(-90,140,p) if j==0 else -62+26*math.exp(-3*p)*math.sin(p*9)+5*math.sin(t*2.5); item(c,k,0,y,1.15,.3*(1-p) if j==0 else .1*math.sin(t*2)); c.set_source_rgba(.25,.62,.98,.35); c.rectangle(-220,-78+3*math.sin(t*3),440,300); c.fill(); [disc(c,-60+z*30,150-((t*80+z*50)%220),6,(1,1,1,.6)) for z in range(5)] if j==0 else None; arrow(c,150,70 if j==0 else 60,110,1 if j==0 else -1,(1,1,1),.8)
        else: c.set_source(lin(0,-195,0,195,(0,hx('2a4aa0')),(1,hx('4d9be0')))); c.paint(); cube(c,-108,10,72,hx('8d9ab8')[:3],25,1,t,1+.08*math.sin(math.pi*p)); cube(c,92,10,72,hx('dca864')[:3],5,2,t,1+.08*math.sin(math.pi*p))
    vocab(c,t,a,[('SINK','to go down in water','2f7fe0',W_(19,'SINK')),('FLOAT','to stay on top','3aa84a',W_(19,'FLOAT')),('DENSITY','how heavy for its size','e8841b',W_(19,'DENSITY'))],draw); return over(f,LA.arr())
def s20(t,i):
    a,b=cut(20),TOTAL; cm=cam(t,a,b,(900,560,1.22),(960,540,1.0)); mo,ta=moth(i,t,'cap'); w=sm(a+.3,a+.7,t); ar=poses(t,[(0,'open'),(a+.3,'wave')]); ar=[ar[0],[ar[1][0],ar[1][1]+24*math.sin(t*10)*w]]; o=[(k,x,WL+FLOATS[k]+4*math.sin(t*2+x),s_,ro+.06*math.sin(t*1.8+x)) for k,x,s_,ro in(('apple',860,.9,0),('boat',1040,1.,0),('cork',1220,.9,1.35))]+[(k,x,REST[k],.9,0) for k,x in(('stone',900),('coin',1030),('spoon',1160))]
    f=yard(t,cm,CAPD(t,ar,mo,ta*.5,(.15,0)),PIPD(t,0,0,(0,0)),o,None,dusk=.6); c=LA.clear(); label(c,'See you next time!',960,170,120,(1,1,1),t,W_(20,'SEE')-.1); return over(f,LA.arr())
s3,s5,s7,s9,s14=vote('stone',3,True,'SINK',bg=3),vote('apple',5,False,'FLOATS',bg=1),vote('coin',7,False,'FLOAT',2.2,bg=2),vote('cork',9,False,'FLOATS',bg=4),vote('clay',14,True,'SINK',bg=1)
CUTS=[(0,s0)]+[(cut(k),globals()[f's{k}']) for k in range(1,21)]
def split(t0,fn): CUTS.append((t0,fn))
CUTS=sorted(CUTS,key=lambda q:q[0])
import numpy as _n
P='pop'; SP='splash'; SFX=[(P,W_(0,'HEAVY')-.1,.3),(P,W_(0,'FLOAT')-.1,.3),(P,W_(1,'SINK')-.1,.3),(P,W_(1,'FLOAT')-.1,.3),(SP,W_(2,'WATER')-.05,.4),(P,W_(2,'DOWN')-.15,.25),(P,W_(2,'TOP')-.2,.25),(P,W_(2,'STONE')-.35,.3)]+[(P,W_(l,w)-.15,.3) for l,w in((3,'SINK'),(5,'FLOATS'),(7,'FLOAT'),(9,'FLOATS'),(14,'SINK'))]+[(SP,max(W_(l,w)+o,cut(l)+.62),.5) for l,w,o in((4,'SPLASH',0),(6,'IT',0),(8,'SURPRISE',0),(10,'YOU',.55),(15,'YES',0))]+[(SP,cut(16)+.62,.5),(SP,W_(18,'SINK')+.1,.5),(P,W_(4,'APPLE')-.3,.3),(P,W_(6,'POCKETS')-.15,.3),(P,W_(6,'COIN')-.3,.3),(P,W_(8,'CORK')-.3,.3),('ding',W_(10,'DENSITY')-.15,.25),(P,W_(12,'BOWL')-.2,.3),('ding',W_(12,'FLOATS')-.15,.22),('ding',W_(16,'FLOATS'),.22),(P,W_(17,'GUESS')-.1,.25),(P,W_(17,'TEST')-.1,.25)]+[(P,W_(17,'FIND')-.1+.18*z,.2) for z in range(4)]+[(P,W_(19,w)-.1,.25) for w in('SINK','FLOAT','DENSITY')]
if __name__=='__main__': ep.main(CUTS,SFX,bright=(s19,s11,s12))
