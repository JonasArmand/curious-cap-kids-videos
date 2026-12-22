from short_common import *
L=[('cap',"Why is the sea salty?"),('pip',"Rain falls on rocks, and washes tiny bits of salt out of them."),('cap',"Rivers carry that salt all the way to the sea."),('pip',"Then the sun lifts the water back up, but the salt stays behind!"),('cap',"That went on for millions of years, so all that salt added up."),('pip',"So please do not drink it. Yuck!")]
ep.load('why_is_the_sea_salty_v5',L,lead=.35,gap=.4,tail=1.6); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
AQ=(.62,.88,1.); SA=sets.stars(10,1)*0
def salt(c,x,y,s,t,z=0,rot=0.,mood='happy',hop=0.,arms=0.,a=1.):
    if s<=.01 or a<=.01: return
    c.save(); c.translate(x,y-hop); c.rotate(rot+.08*math.sin(t*2+z)); c.scale(s,s); c.set_line_join(1); d=22
    for e in(-1,1): u=lerp(.6,-1.05,arms)+.3*math.sin(t*(7 if arms>.5 else 2.5)+e+z); line(c,[(e*46,10),(e*(46+34*math.cos(u)),10+34*math.sin(u))],12,INK+(a,)); line(c,[(e*20,46),(e*24,68)],11,INK+(a,))
    for pts,col in((((-46,-46),(46,-46),(46,46),(-46,46)),None),(((-46,-46),(-46+d,-46-d),(46+d,-46-d),(46,-46)),(1,1,1)),(((46,-46),(46+d,-46-d),(46+d,46-d),(46,46)),(.74,.82,.95))):
        c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); c.set_source(lin(-46,-46,46,46,(0,(1,1,1,a)),(1,(.86,.92,1,a)))) if col is None else c.set_source_rgba(*col,a); c.fill_preserve(); c.set_source_rgba(*INK,a); c.set_line_width(8); c.stroke()
    bl=(t+z*.7)%3<.12
    for e in(-1,1): (line(c,[(e*17-6,-6),(e*17+6,-6)],5,INK+(a,)) if bl else (disc(c,e*17,-6,7.5,INK+(a,)),disc(c,e*17+2,-9,2.6,(1,1,1,a)))); disc(c,e*32,10,7,(1,.55,.62,.55*a))
    c.new_path(); (c.arc(0,8,11,.1*math.pi,.9*math.pi) if mood=='happy' else c.arc(0,10,13,0,math.pi)); 
    if mood!='happy': c.close_path(); c.set_source_rgba(.4,.06,.1,a); c.fill_preserve()
    c.set_source_rgba(*INK,a); c.set_line_width(5); c.stroke(); c.restore()
def beach(t,cm,dusk=0): 
    f=plate(SKB,cm,.1); f=glow(f,840,330,700,(150,225,255),.6); f=over(f,plate(CL,Cam(cm.cx-t*9+300,cm.cy-60,cm.z),.25,cv2.BORDER_CONSTANT))
    def d(c): waves(c,640,6,.8,t,(.42,.78,.97),(.14,.46,.80)); waves(c,730,9,1.1,t,(.28,.68,.95),(.09,.38,.76)); c.new_path(); c.move_to(-300,1400); [c.line_to(x,855+16*math.sin(x*.006+.6)+10*math.sin(t*1.4)) for x in range(-300,2330,20)]; c.line_to(2330,1400); c.close_path(); c.set_source_rgba(1,1,1,.9); c.fill(); c.new_path(); c.move_to(-300,1400); [c.line_to(x,874+16*math.sin(x*.006+.6)+8*math.sin(t*1.4)) for x in range(-300,2330,20)]; c.line_to(2330,1400); c.close_path(); c.set_source(lin(0,870,0,1215,(0,hx('f7e2ad')),(1,hx('dcae68')))); c.fill(); r=random.Random(3); [disc(c,r.uniform(560,1360),r.uniform(910,1210),r.uniform(2,4),(.78,.6,.35,.6)) for _ in range(60)]; star(c,1215,1080,46,(1,.55,.42)); star(c,640,1120,34,(1,.72,.35))
    return fdraw(f,d,cm)
def star(c,x,y,r,col): c.new_path(); [c.line_to(x+(r if q%2==0 else r*.48)*math.cos(q*math.pi/5-1.3),y+(r if q%2==0 else r*.48)*math.sin(q*math.pi/5-1.3)) for q in range(10)]; c.close_path(); c.set_line_join(1); c.set_source_rgb(*col); c.set_line_width(14); c.stroke_preserve(); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
def s0(t,i):
    cm=cam(t,0,cut(1),(960,590,1.14),(960,565,1.0),.10); mo,ta=moth(i,t,'cap'); f=beach(t,cm); f=fdraw(f,lambda c:(boy(c,845,1010,.80,t,poses(t,[(-1,'rest'),(.1,'shrug')]),mo,(.8,-.1),talk=ta*.6),pip(c,1180,640,1.05,t,0,(-.4,.3),shadow=1010)),cm,rim=RM); return screen(f,lambda c:top(c,'Why is the sea','SALTY?',270,WH,AQ,t,0,96,170))
def rock(c,x,y,s,seed=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.set_line_join(1); c.new_path(); c.move_to(-230,150); c.curve_to(-250,20,-150,-60,-90,-120); c.curve_to(-20,-190,90,-160,130,-90); c.curve_to(200,-50,250,40,235,150); c.close_path(); c.set_source(lin(-150,-150,150,150,(0,hx('b9c0d2')),(1,hx('5c6378')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(13); c.stroke(); [line(c,p,7,(.35,.38,.48)) for p in(((-90,-110),(-60,-30),(-100,40)),((60,-140),(40,-70),(90,10),(70,80)),((-10,20),(30,60)))]; c.restore()
SP=[(870,640),(1010,560),(1080,680),(950,720),(1130,600)]
def s1(t,i):
    a,b=cut(1),cut(2); wa=W_(1,'WASHES')-.2; cm=cam(t,a,b,(960,600,1.12),(960,580,1.0)); mo,ta=moth(i,t,'pip'); f=plate(SKG,cm,.1); f=over(f,plate(CGR[0],Cam(960+t*6,900,1),.35,cv2.BORDER_CONSTANT)); f=over(f,plate(HB,cm,.45),tint=(.82,.78,.74)); f=over(f,plate(HM,Cam(cm.cx,cm.cy-60,cm.z),.75),tint=(.8,.76,.72))
    def d(c):
        c.new_path(); c.rectangle(-300,900,2700,500); c.set_source(lin(0,900,0,1200,(0,hx('6fae62')),(1,hx('2f6d42')))); c.fill(); rock(c,990,760,1.25)
        for z,(x,y) in enumerate(SP):  # water runs over the rock, salt pops out and rides along
            t0=wa+.22*z; q=t-t0
            if q<0: [disc(c,x+e*9,y+w,6,(1,1,1,.9)) for e,w in((-1,0),(1,5),(0,-9))]
            else: u=cl(q/1.6); X=x+(230 if x>960 else -230)*u**1.3*.9; Y=y-90*4*u*(1-u)*.6+(955-y)*u*u; salt(c,X,Y,.95*back(cl(q/.3)),t,z,rot=3*u*(1 if x>960 else -1)*(1-u),mood='laugh',arms=1)
        [ (c.new_path(),c.move_to(x,600),c.curve_to(x-20,700,x+20,800,x+e,930),c.set_source_rgba(.45,.78,1,.75),c.set_line_width(16),c.set_line_cap(1),c.stroke()) for x,e in((900,-30),(1050,10),(1160,40))]; rain(c,t,120,2,.75,1300,54); pip(c,745,400,1.1,t,mo,(.8,.7),ta)
    f=fdraw(f,d,cm,rim=((.95,.92,.85),-4,3),tint=(.96,.94,.92)); return screen(f,lambda c:top(c,'rain washes out','SALT',160,WH,WH,t,W_(1,'SALT')-.1,90,190))
def s2(t,i):
    a,b=cut(2),cut(3); cm=cam(t,a,b,(940,570,1.0),(990,565,1.08)); mo,ta=moth(i,t,'cap'); f=day(t,cm); f=over(f,plate(HB,Cam(cm.cx+(t-a)*40,cm.cy+40,cm.z),.35)); f=over(f,plate(HM,Cam(cm.cx+(t-a)*60,cm.cy-40,cm.z),.65)); u=sm(a,b,t); se=W_(2,'SEA')-.3
    f=fdraw(f,lambda c:waves(c,800,9,1.8,t,(.36,.74,1.),(.08,.38,.82)),cm)
    def d(c): 
        X=lerp(850,960,u); Y=775+12*math.sin(t*3.2); c.save(); c.translate(X,Y); c.rotate(.05*math.sin(t*2.6)); [salt(c,x,y,.85,t,z,mood='laugh',arms=1,hop=22*abs(math.sin(t*5+z))) for z,(x,y) in enumerate(((-120,-40),(-10,-44),(105,-40)))]; c.new_path(); c.move_to(-235,-14); c.curve_to(-120,30,120,30,245,-18); c.curve_to(190,110,-170,112,-235,-14); c.close_path(); c.set_line_join(1); c.set_source(lin(0,-20,0,90,(0,hx('9be36a')),(1,hx('2f8a45')))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke(); line(c,[(-200,6),(200,4)],5,(.85,1,.7)); c.restore(); pip(c,lerp(1130,1190,u),480+20*math.sin(t*2),1.05,t,0,(-.6,.7)); [droplet(c,(z*190+t*330)%1200+480,800+10*math.sin(t*3+z),1.9,.9) for z in range(6)]
    f=fdraw(f,d,cm,rim=((1,.95,.8),-4,3)); f=fdraw(f,lambda c:waves(c,868,10,2.2,t,(.28,.66,.97),(.05,.30,.72),.86),cm); return screen(f,lambda c:top(c,'rivers carry it','TO THE SEA',170,WH,AQ,t,W_(2,'RIVERS')+.1 if t<se else .001+W_(2,'RIVERS'),92,150))
def under(t,cm,n,seed=4,lift=None):
    f=np.zeros((H,W,3),np.uint8); 
    def d(c): c.set_source(lin(0,-140,0,1220,(0,(.48,.86,1)),(.35,(.16,.60,.95)),(1,(.03,.20,.58)))); c.rectangle(-300,-200,2600,1600); c.fill(); [ (c.new_path(),c.move_to(560+z*150+30*math.sin(t*.6+z),-200),c.line_to(640+z*150+30*math.sin(t*.6+z),-200),c.line_to(520+z*170,1250),c.line_to(400+z*170,1250),c.close_path(),c.set_source(lin(0,-200,0,1100,(0,(1,1,1,.28)),(1,(1,1,1,0)))),c.fill()) for z in range(6)]; c.new_path(); c.move_to(-300,1400); [c.line_to(x,1090+18*math.sin(x*.012)) for x in range(-300,2330,20)]; c.line_to(2330,1400); c.close_path(); c.set_source(lin(0,1080,0,1220,(0,hx('e9cf95')),(1,hx('a88350')))); c.fill()
    return fdraw(f,d,cm)
def s3(t,i):
    a,b=cut(3),cut(4); li=W_(3,'LIFTS')-.1; st=W_(3,'STAYS')-.2; cm=cam(t,a,b,(960,560,1.0),(960,580,1.1)); mo,ta=moth(i,t,'pip'); f=plate(SKB,cm,.1); f=glow(f,770,430,900,(110,215,255),.75); f=fdraw(f,lambda c:(sunny(c,1190,350,82,t),waves(c,700,7,.9,t,(.36,.76,.98),(.04,.24,.62))),cm)
    def d(c):
        for z,(x,y) in enumerate(((690,770),(860,800),(1040,770),(1220,800))): 
            u=sm(li+.12*z,li+1.5+.12*z,t); drip(c,x,lerp(y-60,300+(z%2)*110,u)+8*math.sin(t*2+z),.62,t,ghost=sm(.05,.3,u),mood='laugh',arms=u,a=1-sm(.92,1,u)*.3)
            salt(c,x+20,lerp(y+30,y+215,sm(li+.1*z,li+.9,t))+8*math.sin(t*2.4+z),.95,t,z,arms=0 if t<st else 1,hop=26*abs(math.sin(t*5+z)) if t>st else 0,mood='happy' if t<st else 'laugh')
        c.new_path(); c.move_to(400,1400); [c.line_to(x,712+7*math.sin(x*.02+t*1.6)) for x in range(400,1531,12)]; c.line_to(1530,1400); c.close_path(); c.set_source(lin(0,700,0,1200,(0,(.30,.72,1,.34)),(1,(.03,.22,.62,.55)))); c.fill()
    f=fdraw(f,d,cm,rim=((1,.95,.8),-4,3)); f=fdraw(f,lambda c:pip(c,1190,520,.95,t,mo,(-.7,.3),ta),cm); return screen(f,lambda c:(top(c,'water goes','UP',150,WH,AQ,t,li,90,190) if t<st else top(c,'but the salt','STAYS',150,WH,WH,t,st,90,180)))
def s4(t,i):
    a,b=cut(4),cut(5); mi=W_(4,'MILLIONS')-.2; ad=W_(4,'ADDED')-.2; cm=cam(t,a,b,(960,560,1.0),(960,590,1.12)); f=under(t,cm,0); r=random.Random(8); k=sm(mi,ad+.5,t); n=int(4+34*k)
    def d(c): 
        P=[(r.uniform(610,1310),r.uniform(340,1060),r.uniform(.45,.95)) for _ in range(38)]; P=sorted(enumerate(P[:n]),key=lambda q:q[1][1]); [salt(c,x+14*math.sin(t+z),y+12*math.sin(t*1.7+z),s_*pop(t,mi+(ad+.5-mi)*max(0,z-4)/34,.35) if z>=4 else s_,t,z,mood='laugh' if t>ad else 'happy',arms=1 if t>ad else 0) for z,(x,y,s_) in P]; [disc(c,600+(z*97)%740,1200-((t*110+z*173)%1300),6+z%4*3,(1,1,1,.3),3,(.85,.97,1)) for z in range(12)]
    f=fdraw(f,d,cm,rim=((1,.98,.85),-3,4)); yr=int(300*sm(mi,ad+.3,t))
    return screen(f,lambda c:(top(c,'millions of years' if t>mi else '','SALTY!' if t>ad else '',160,GOLD,WH,t,mi if t<ad else ad,96,190)))
def s5(t,i):
    a=cut(5); yk=W_(5,'YUCK')-.1; cm=cam(t,a,TOTAL,(990,580,1.18),(960,565,1.0)); mo,ta=moth(i,t,'pip'); f=beach(t,cm); wob=7*math.sin(t*26)*(1-sm(yk+.6,yk+1.1,t)) if t>yk else 0
    def d(c):
        boy(c,845,1010,.80,t,poses(t,[(0,'rest'),(a+.1,'think'),(yk,'shrug')]),0 if t<yk else .9,(.5,.3) if t<yk else (0,-.2),tilt=wob)
        if t<yk: x,y=965,770-20*sm(a+.2,yk,t); c.save(); c.translate(x,y); c.rotate(-.35*sm(a+.3,yk,t)); c.set_line_join(1); c.new_path(); c.move_to(-40,-56); c.line_to(40,-56); c.line_to(31,56); c.line_to(-31,56); c.close_path(); c.set_source(lin(0,-56,0,56,(0,(.86,.96,1)),(.3,(.45,.82,1)),(1,(.12,.46,.92)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke(); c.restore()
        else: r=random.Random(5); q=t-yk; [droplet(c,900+vx*q,770+vy*q+900*q*q,r_,cl(1.4-q)) for vx,vy,r_ in [(r.uniform(40,520),-r.uniform(100,520),r.uniform(1.2,2.4)) for _ in range(20)]]
        pip(c,1185,560,1.2,t,mo,(-.8,.2),ta,shadow=1010); [salt(c,x,1090,.62,t,z,mood='laugh',arms=1,hop=26*abs(math.sin(t*5+z))) for z,x in enumerate((930,1040))]
    f=fdraw(f,d,cm,rim=RM); return screen(f,lambda c:(top(c,'please do','NOT DRINK IT',230,WH,(1,.62,.35),t,W_(5,'PLEASE'),90,130) if t<yk else top(c,'','YUCK!',170,WH,(.72,1,.42),t,yk,60,210)))
P='pop'; SFX=[(P,.05,.3)]+[('drip',W_(1,'WASHES')-.2+.22*z,.35) for z in range(5)]+[(P,W_(1,'SALT')-.1,.28),(P,W_(2,'RIVERS')+.1,.25),('shim',W_(3,'LIFTS')-.1,.18),(P,W_(3,'STAYS')-.2,.3),(P,W_(4,'MILLIONS')-.2,.28),('ding',W_(4,'ADDED')-.2,.22),('splash',W_(5,'YUCK')-.1,.4)]
if __name__=='__main__': ep.main([(0,s0)]+[(cut(k),globals()[f's{k}']) for k in range(1,6)],SFX,bright=(s3,))
