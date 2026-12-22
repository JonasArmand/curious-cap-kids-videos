from props_body import *
L=[('cap',"What happens when you sneeze? Uh oh. Something is tickling my nose!"),('pip',"It is dust! And pollen! But how do we get them out?"),('cap',"My nose sends a message to my brain. Get it out! But what will the brain do?"),('pip',"It takes over! A deep breath, your chest squeezes, and then... Achoo!"),('cap',"A burst of air shoots out! But wait. Where did the dust go?"),('pip',"Into the air! So sneeze into your elbow, to keep your friends safe."),('cap',"Uh oh. Not again!")]
ep.load('what_happens_when_you_sneeze_v6',L,lead=.35,gap=.4,tail=1.0); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
NS=props.macro([(1,.70,.66),(.70,.28,.34),(1,.82,.76),(.98,.58,.58),(1,.9,.84),(.85,.42,.48)],5); BL=props.macro([(.30,.62,.96),(.12,.22,.60),(.55,.85,1),(.4,.65,1),(.8,.95,1),(.35,.5,.95)],7)
DC=[(.80,.76,.86),(1,.86,.30),(.62,.86,.55)]
def mst(c,t,x,y,rate=1): pass
def nosein(c,t,wig=0.):
    for q,(m,col) in enumerate(((1.0,(.93,.48,.52)),(.80,(.84,.36,.44)),(.60,(.70,.25,.36)),(.42,(.50,.14,.27)))): 
        c.new_path()
        for z in range(40): u=z*math.pi/20; R=m*(560+22*math.sin(u*5+q+t*.6)+wig*12*math.sin(t*30+z)); c.line_to(540+R*math.cos(u)*.92,900+R*math.sin(u)*1.12)
        c.close_path(); c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgba(.35,.06,.16,.55); c.set_line_width(12); c.stroke()
    r=random.Random(4)
    for z in range(22): u=r.uniform(0,6.28); R=r.uniform(470,540); x,y=540+R*math.cos(u)*.92,900+R*math.sin(u)*1.12; w=.3*math.sin(t*2.6+z)+wig*.5*math.sin(t*26+z); L_=r.uniform(120,190); a=math.atan2(900-y,540-x)+w; c.new_path(); c.move_to(x,y); c.curve_to(x+L_*.4*math.cos(a),y+L_*.4*math.sin(a),x+L_*.8*math.cos(a+w),y+L_*.8*math.sin(a+w),x+L_*math.cos(a+w*1.6),y+L_*math.sin(a+w*1.6)); c.set_source_rgb(.42,.16,.20); c.set_line_width(13); c.set_line_cap(1); c.stroke()
def s0(t,i):
    uh=W_(0,'UH')-.1; tk=W_(0,'SOMETHING')-.1; cm=cam(t,0,cut(1),(960,590,1.18),(955,565,1.0),.10); mo,ta=moth(i,t,'cap'); f=wood(t,cm,0,0,(1230,60)); f=fdraw(f,lambda c:(boy(c,845,930,.80,t,poses(t,[(-1,'rest'),(.1,'shrug')]),mo,(.35,-.05),talk=ta*.5,tilt=4*math.sin(t*9)),[dust(c,1000+46*math.cos(t*2.2+z*2.1),640+70*math.sin(t*2.9+z*2.1),.42*pop(t,uh+.1*z),t,z,col=(.22,.22,.34)) for z in range(3)],pip(c,1145,500,.9,t,0,(-.8,0),shadow=935)),cm,rim=RM); return screen(f,lambda c:top(c,'What happens when you','SNEEZE?',250,WH,GOLD,t,0,84,176) if t<tk else top(c,'something','TICKLES!',250,WH,(1,.72,.42),t,tk,86,170))
def s1(t,i):
    a,b=cut(1),cut(2); ti=a; ou=W_(1,'HOW')-.1; du,po=W_(1,'DUST')-.15,W_(1,'POLLEN')-.15; f=plate(NS,Cam(960,540,1.1),.3); mo,ta=moth(i,t,'pip')
    f=screen(f,lambda c:(nosein(c,t,sm(ti,ti+.2,t)),[dust(c,540+[-190,170,-40,230,-230][z]+22*math.sin(t*(3 if t<ti else 9)+z*2),lerp(1700,[760,820,1010,1040,1010][z],back(cl((t-a-.12*z)/.8),.8))+16*math.sin(t*7+z),1.25,t,z,col=DC[0] if z%2==0 else DC[1],arms=1) for z in range(5)],pip(c,870,1235,1.0,t,mo,(-.6,.7),ta)),rim=((1,.9,.85),-4,4)); return screen(f,lambda c:(top(c,'how do we get them','OUT?',190,WH,GOLD,t,ou,84,200) if t>ou else (text(c,'DUST',265,220,118,(.88,.84,1),1,.18,scale=pop(t,du)),text(c,'POLLEN',735,220,118,(1,.86,.3),1,.18,scale=pop(t,po)))))
def s2(t,i):
    a,b=cut(2),cut(3); g=W_(2,'GET')-.15; br=W_(2,'BRAIN')-.25; mo,ta=moth(i,t,'cap'); u=sm(a+.35,br+.1,t); cx,cy=500,1130; f=plate(BL,Cam(960,540,1.1),.3); PT=[(850,1110),(800,990),(715,880),(620,790),(545,700)]
    def cur(v): n=len(PT)-1; q=min(int(v*n),n-1); w=v*n-q; w=w*w*(3-2*w); return lerp(PT[q][0],PT[q+1][0],w),lerp(PT[q][1],PT[q+1][1],w)
    wd=W_(2,'WHAT')-.1
    def d(c):
        # simple head outline seen from the side, nose to the right
        c.new_path(); c.move_to(330,1700); c.curve_to(330,1500,240,1420,190,1200); c.curve_to(90,760,300,330,600,330); c.curve_to(900,340,960,620,905,860); c.curve_to(900,930,1010,1080,1000,1130); c.curve_to(990,1180,900,1170,890,1190); c.curve_to(900,1280,880,1330,850,1350); c.curve_to(850,1450,760,1470,690,1450); c.line_to(700,1700); c.close_path(); c.set_source(lin(200,300,950,1500,(0,(1,.97,.92)),(1,(.90,.84,.92)))); c.fill_preserve(); st(c,20)
        c.set_line_join(1); line(c,[cur(v/40) for v in range(41)],26,(.45,.58,.95,.75)); 
        for z in range(6): v=u-z*.035; (disc(c,*cur(max(0,v)),30-3*z,(1,.86,.2,.95-.14*z)) if 0<v<1 else None)
        dust(c,860,1105,.62,t,1,col=DC[1],arms=1); brain(c,545,560,1.15*(1+.12*pop(t,br,.3)*math.exp(-3*max(0,t-br))),t,'happy' if t<br else 'wow',0,1 if t>br else .1,ta if t>g else 0,(.4,.5) if t<br else (0,0),alarm=1 if t>br else 0)
        if t>br: [line(c,[(545+math.cos(q)*250,560+math.sin(q)*230),(545+math.cos(q)*300,560+math.sin(q)*280)],15,(1,.45,.35,.6+.4*math.sin(t*18))) for q in np.linspace(-2.7,-.45,6)]
    f=screen(f,d,rim=((1,.95,.85),-4,4)); return screen(f,lambda c:top(c,'what will the brain','DO?',105,WH,GOLD,t,wd,78,130) if t>wd else text(c,'GET IT OUT!',540,190,150,(1,.62,.42),1,.18,scale=pop(t,g)) if t>g else text(c,'message to the brain',540,190,84,WH,1,.18,scale=pop(t,W_(2,'MESSAGE')-.1)))
AC=W_(3,'ACHOO')+.12; C4=W_(4,'SHOOTS')-.05   # the sneeze stays on screen while Cap says 'a burst of air'
def puff(c,t,q,x,y,k=1.):
    r=random.Random(5)
    for z in range(46): v=r.uniform(380,1150)*k; a=r.uniform(-.34,.30); d=v*(1-math.exp(-2.6*q))/1.6; X,Y=x+d*math.cos(a),y+d*math.sin(a)+60*q*q; R=(16+44*r.random())*min(1,q*5)*(1+q*.8); c.set_source(rad(X-R*.2,Y-R*.3,1,X,Y,R,(0,(1,1,1,.85*max(0,1-q*.75))),(.7,(.90,.97,1,.6*max(0,1-q*.75))),(1,(.8,.92,1,0)))); c.new_path(); c.arc(X,Y,R,0,7); c.fill()
def s3(t,i):
    a,b=cut(3),cut(4); sq=W_(3,'CHEST')-.1; th=W_(3,'AND')-.05; q=t-AC; mo,ta=moth(i,t,'pip'); br=sm(a+.1,sq,t); hold=t<AC; tl=lerp(0,-17,sm(a+.2,th+.3,t)) if hold else 16*math.exp(-1.6*q); cm=cam(t,a,b,(930,560,1.05),(930,540,1.2)); 
    if q>0: cm.cx+=16*math.exp(-5*q)*math.sin(q*70); cm.cy+=12*math.exp(-5*q)*math.sin(q*61)
    f=wood(t,cm,0,0,(1230,60)); ar=poses(t,[(0,'rest'),(a+.3,'both'),(sq,'hold')]) if hold else POSE['cheer']
    def d(c):
        boy(c,800,930,.86*(1+.02*br),t,ar,(.35+.5*sm(th,AC,t)) if hold and t>a+.2 else (1.15 if not hold and q<.55 else 0 if hold else moth(4,t,'cap')[0]),(.3,-.7) if hold else (.8,.1),tilt=tl,eyes='shut' if (t>th-.1) else 'wide')
        if hold and t<sq: [line(c,[(lerp(1240,940,p),560+z*26-60),(lerp(1240,940,p)+50,560+z*26-60)],11,(1,1,1,.9*math.sin(math.pi*p))) for z in range(5) for p in [((t*1.3+z*.21)%1)]]
        if hold and t>sq: [line(c,[(800+e*(150-22*abs(math.sin(t*9))),700+w*30),(800+e*(110-22*abs(math.sin(t*9))),700+w*30)],15,(1,.75,.25)) for e in(-1,1) for w in(-1,1)]
        if q>0: puff(c,t,q,905,560); [dust(c,905+700*z_*(1-math.exp(-2.2*q)),560+(z-1.5)*120*(1-math.exp(-2*q)),.7,t,z,'sad',col=DC[z%2],rot=9*q,arms=1) for z,z_ in enumerate((.42,.6,.5,.36))]
        pip(c,1135,440 if hold else 440-90*min(1,q*4),.9,t,mo if hold else 0,(-.8,.3),ta,rot=0 if hold else 26*math.exp(-2*q))
    f=fdraw(f,d,cm,rim=RM); return screen(f,lambda c:(text(c,'ACHOO!',540+10*math.exp(-4*q)*math.sin(q*60),250,230,(1,.86,.2),1,.18,scale=back(cl(q/.18),2.5)) if q>0 else top(c,'deep','BREATH',180,WH,(.66,.90,1),t,W_(3,'DEEP')-.1,84,170) if t<sq else text(c,'SQUEEZE',540,240,170,(1,.72,.35),1,.18,scale=pop(t,sq))))
def s4(t,i):
    a,b=cut(4),cut(5); f=plate(BL,Cam(960+90*(t-a),540,1.15),.3); mo,ta=moth(i,t,'cap'); 
    def d(c):
        r=random.Random(8)
        for z in range(26): y=r.uniform(330,1330); p=(t*r.uniform(1.2,2.1)+r.random())%1; x=lerp(-200,1280,p); line(c,[(x,y),(x+r.uniform(90,220),y)],r.uniform(6,15),(1,1,1,.55))
        for z in range(14): p=(t*.8+z/14)%1; x=lerp(-150,1250,p); y=820+300*math.sin(z*2.1); R=60+40*math.sin(z); c.set_source(rad(x,y,1,x,y,R,(0,(1,1,1,.55)),(1,(1,1,1,0)))); c.new_path(); c.arc(x,y,R,0,7); c.fill()
        for z in range(5): dust(c,540+[-250,-60,150,270,60][z]+40*math.sin(t*3+z),820+[-200,-20,-190,120,190][z]+26*math.sin(t*4+z*2),1.35,t,z,'sad',col=DC[z%3],arms=1,rot=.5*math.sin(t*5+z))
    f=screen(f,d,rim=((1,.95,.9),-4,3)); cy=Cam(960,560,1.0); f=fdraw(f,lambda c:boy(c,755,1000,.62,t,poses(t,[(0,'cheer')]),mo,(.5,-.7),talk=ta*.5,shadow=0),cy); return screen(f,lambda c:top(c,'a burst of','AIR!',190,WH,(.66,.92,1),t,C4-.05,90,200) if t<W_(4,'WHERE')-.1 else top(c,'where did the','DUST GO?',190,WH,GOLD,t,W_(4,'WHERE')-.1,90,160))
def s5(t,i):
    a=cut(5); TOTAL=cut(6); el=W_(5,'ELBOW')-.2; cm=cam(t,a,TOTAL,(960,580,1.18),(960,565,1.0)); mo,ta=moth(i,t,'pip'); f=wood(t,cm,0,0,(1230,60)); k=back(cl((t-W_(5,'SNEEZE')+.25)/.35),.8); on=sm(el+.5,el+.75,t)
    def d(c):
        x,y,s_=830,930,.84; boy(c,x,y,s_,t,[[22,8],[22,8]] if k<.05 else [[22,8],[4,4]],0,(.3,.1) if t<el-.1 or t>el+1.1 else (0,0),tilt=8*k,eyes='shut' if el-.1<t<el+1.1 else 'auto')
        # the bent arm is drawn in front of the face, sleeve first; before 'sneeze' the normal arm shows
        if k>=.05:
         S_=(x+50*s_+4,y-308*s_); E_=(lerp(S_[0]+30,x+128*s_,k),lerp(S_[1]+90,y-374*s_,k)); H_=(lerp(E_[0]+10,x-70*s_,k),lerp(E_[1]+90,y-394*s_,k)); (c.new_path(),c.move_to(*S_),c.line_to(*E_),c.line_to(*H_),c.close_path(),c.set_source_rgb(.05,.45,.50),c.fill()) if k>.6 else None; [line(c,q_,w_,k_) for q_ in([S_,E_],[E_,H_]) for w_,k_ in((64*s_+10,INK),(64*s_-8,(.10,.70,.74)))]; line(c,[(lerp(S_[0],E_[0],.55),lerp(S_[1],E_[1],.55)),E_],64*s_-8,(.10,.70,.74)); line(c,[(E_[0]-10,E_[1]-12),(lerp(E_[0],H_[0],.7),lerp(E_[1],H_[1],.7)-12)],7,(.45,.93,.92)); disc(c,H_[0]-22*s_,H_[1],21*s_+3,INK)
        if el<t<el+1.: [line(c,[(x-150*s_*e_-10,y-560*s_+w*40),(x-190*s_*e_-10,y-575*s_+w*46)],10,(1,1,1,.8)) for e_ in(1,) for w in(0,1,2)]
        if t<W_(5,'SNEEZE')+.3: [dust(c,1000+(z-1)*95+16*math.sin(t*2+z),350+45*math.sin(t*2.6+z*2),.5*(1-sm(W_(5,'SNEEZE'),W_(5,'SNEEZE')+.3,t)),t,z,col=DC[z],arms=1) for z in range(3)]
        pip(c,1140,540,.95,t,mo,(-.5,.1),ta,shadow=935)
    f=fdraw(f,d,cm,rim=RM); return screen(f,lambda c:(top(c,'into your','ELBOW!',220,WH,(.62,1,.62),t,el,90,190),confetti(c,t-W_(5,'SAFE'),540,560,46,3,.7) if t>W_(5,'SAFE') else 0))
def s6(t,i):
    a=cut(6); cm=cam(t,a,ep.TOTAL,(945,560,1.12),(940,540,1.45)); mo,ta=moth(i,t,'cap'); k=sm(a+.2,ep.TOTAL-.3,t); f=wood(t,cm,0,0,(1230,60))
    f=fdraw(f,lambda c:(boy(c,845,930,.84,t,poses(t,[(0,'both')]),max(mo,.35*k),(.7*math.sin(t*3),-.1),talk=ta*.4,tilt=-15*k,eyes='wide'),[dust(c,1000+40*math.cos(t*2.2+z*2.1),620+60*math.sin(t*2.9+z*2.1),.46,t,z,col=DC[z],arms=1) for z in range(3)],pip(c,1120,470,.85,t,0,(-.8,.4))),cm,rim=RM); return screen(f,lambda c:top(c,'uh oh...','NOT AGAIN!',220,WH,(1,.72,.42),t,W_(6,'NOT')-.12,96,150))
P='pop'; SFX=[(P,.05,.3),(P,W_(0,'SOMETHING')-.1,.28),(P,W_(1,'HOW')-.1,.28),(P,W_(2,'WHAT')-.1,.28),(P,W_(6,'NOT')-.12,.3),(P,W_(1,'DUST')-.15,.25),(P,W_(1,'POLLEN')-.15,.25),('shim',cut(2)+.35,.14),('ding',W_(2,'BRAIN')-.2,.2),(P,W_(2,'GET')-.15,.3),(P,W_(3,'DEEP')-.1,.25),(P,W_(3,'CHEST')-.1,.25),('splash',AC,.55),(P,C4,.25),(P,W_(4,'WHERE')-.1,.25),(P,W_(5,'ELBOW')-.2,.3),('ding',W_(5,'SAFE'),.22)]
if __name__=='__main__': ep.main([(0,s0)]+[(C4 if k==4 else cut(k),globals()[f's{k}']) for k in range(1,7)],SFX,bright=(s4,))
