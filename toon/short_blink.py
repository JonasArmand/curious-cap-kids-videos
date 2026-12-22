from props_body import *
L=[('cap',"What if you never blinked? Try it with me. Three. Two. One!"),('pip',"Hey! Dust is landing on my eye. Who cleans it?"),('cap',"Your blink! It spreads your tears like a wiper, and sweeps the dust away. But what if the wiper stops?"),('pip',"Then your eyes get dry, itchy, and blurry! So how often do we blink?"),('cap',"Most grown ups blink about fifteen times every minute, without even thinking."),('pip',"Wait! Did you just blink?")]
ep.load('what_if_you_never_blinked_loops',L,lead=.35,gap=.4,tail=1.6); S,E,TOTAL=ep.S,ep.E,ep.TOTAL
bg=lambda a,b,q,sd:props.macro([a,b]+q,sd)
B1=bg((.98,.72,.58),(.80,.42,.42),[(1,.85,.7),(1,.65,.55),(1,.92,.8),(.95,.55,.55)],3); B2=bg((.98,.78,.38),(.72,.36,.14),[(1,.9,.55),(1,.7,.3),(.95,.55,.25),(1,.95,.75)],9); BV=bg((.36,.42,.92),(.16,.14,.48),[(.6,.65,1),(.45,.4,.95),(.75,.85,1),(.55,.35,.9)],6)
EX,EY=540,860; EK=1.12
N3=[W_(0,w)-.08 for w in('THREE','TWO','ONE')]; DX=[(-250,10),(-120,-110),(30,90),(170,-90),(275,40),(-20,-20)]
def scr(f0,t,z=1.05): return plate(f0,Cam(960+10*math.sin(t*.6),540,z),.3)
def s0(t,i):
    cm=cam(t,0,cut(1),(955,560,1.0),(925,520,1.32),.10); mo,ta=moth(i,t,'cap'); f=wood(t,cm,0,0,(1230,60)); f=fdraw(f,lambda c:(boy(c,845,930,.80,t,poses(t,[(-1,'rest'),(.1,'both')]),mo,(.1+.05*math.sin(t*30),0),talk=ta*.3,eyes='wide'),pip(c,1108,560,.88,t,0,(-.8,0),shadow=935)),cm,rim=RM); return screen(f,lambda c:top(c,'What if you never','BLINKED?',250,WH,GOLD,t,0,92,164) if t<N3[0]-.55 else (text(c,'try it with me!',540,230,96,WH,1,.18,scale=pop(t,N3[0]-.55)),[text(c,str(3-z),540,480,300,GOLD,1,.14,scale=pop(t,a)*(1 if t<(N3+[99])[z+1] else 0)) for z,a in enumerate(N3)]))
def s1(t,i):
    a,b=cut(1),cut(2); f=scr(B1,t); te=W_(1,'WHO')-.1; k=.6; z=1+.05*sm(a,b,t); mo,ta=moth(i,t,'pip'); f=screen(f,lambda c:(eye(c,EX,EY,EK*z,t,0,(.55*math.sin((t-a)*1.7),.25*math.sin(t*1.3)),0,k),pip(c,850,1215,1.1,t,mo,(-.5,-.9),ta),[dust(c,EX+x+7*math.sin(t*3+z),lerp(-120,EY+y,back(cl((t-a-.1-.17*z)/.6),.7))+6*math.sin(t*2.3+z),.80,t,z) for z,(x,y) in enumerate(DX)]),rim=((1,.95,.8),-4,4)); return screen(f,lambda c:top(c,'who cleans','MY EYE?',210,WH,(.62,.9,1),t,te,84,160))
def s2(t,i):
    a,b=cut(2),cut(3); f=scr(B1,t); wi=W_(2,'WIPER')-.25; sw=W_(2,'SWEEPS')-.15; s2_=W_(2,'WIPER',1)-.35; sp=W_(2,'STOPS')-.05; B=[W_(2,'BLINK')-.05,wi+.1,sw]; lid=0
    for q in B: u=(t-q)/.42; lid=max(lid,math.sin(math.pi*u)**.8 if 0<u<1 else 0)
    def d(c):
        eye(c,EX,EY,EK*1.04,t,min(1,lid*1.03),(0,.1),.0,1); r=random.Random(3)
        for z in range(6):
            x,y=EX+[-250,-120,30,170,275,-20][z],EY+[10,-110,90,-90,40,-20][z]; t0=-9; q=(t-sw-.12)
            if q<0: (dust(c,x+7*math.sin(t*3+z),y+6*math.sin(t*2.3+z),.80*pop(t,t0),t,z) if lid<.55 or z==9 else None)
            else: dust(c,x+(520 if x>EX else -520)*q*1.3,y+720*q*q+260*q,.80,t,z,'sad',rot=5*q*(1 if x>EX else -1),arms=1)
        k=pop(t,wi)*(1-sm(sw-.3,sw-.05,t)) if t<sw else pop(t,s2_)
        if k>.02: # car window with a wiper
            c.save(); c.translate(540,1270-40); c.scale(k*.92,k*.92); rrect(c,-300,-125,600,240,52); c.set_source(lin(0,-125,0,115,(0,(.62,.86,1)),(1,(.86,.96,1)))); c.fill_preserve(); st(c,20); an=-1.0*math.cos((min(t,sp)-(wi if t<sw else s2_))*7); [droplet(c,-220+z*74,-60+(z*47)%130,1.6,.9 if (z*74-220)*math.copysign(1,math.cos((t-wi)*7))>0 or 1 else 0) for z in range(7)]; c.set_line_cap(1); line(c,[(0,122),(math.sin(an)*215,122-math.cos(an)*215)],24,INK); line(c,[(0,122),(math.sin(an)*215,122-math.cos(an)*215)],9,(.55,.58,.68)); c.restore()
    f=screen(f,d,rim=((1,.95,.8),-4,4)); return screen(f,lambda c:(top(c,'what if it','STOPS?',210,WH,(1,.62,.45),t,sp,84,170) if t>sp-.05 else None if t>s2_ else top(c,'like a','WIPER!',210,WH,GOLD,t,wi,84,170) if wi<t<sw-.05 else top(c,'sweeps the','DUST AWAY',210,WH,GOLD,t,sw,84,150) if t>sw else top(c,'every','BLINK',210,WH,GOLD,t,W_(2,'BLINK')-.05,84,170) if t>W_(2,'BLINK')-.05 else None))
def s3(t,i):
    a,b=cut(3),cut(4); dr,it,bl=W_(3,'DRY')-.15,W_(3,'ITCHY')-.15,W_(3,'BLURRY')-.15; of=W_(3,'HOW')-.1; k=sm(a,dr+.2,t); f=scr(B2,t); f=glow(f,540,120,900,(120,215,255),.35*k); sh=9*math.sin(t*44)*(sm(it,it+.1,t)-sm(it+.55,it+.7,t)); mo,ta=moth(i,t,'pip')
    f=screen(f,lambda c:(sunny(c,860,520,78,t),eye(c,EX+sh,EY+40,EK*1.02,t,.16+.05*math.sin(t*5),(0,.05),k,0),pip(c,850,1250,1.05,t,mo,(-.5,-.9),ta),[dust(c,x+sh,y+8*math.sin(t*3+z),.72*pop(t,it+.05*z),t,z,arms=1) for z,(x,y) in enumerate(((300,830),(760,980),(480,1060)))]),rim=((.6,.85,1),-4,4))
    if bl<t<of: e=6+13*sm(bl,bl+.35,t)*(.8+.2*math.sin(t*5)); f=cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),e/4),(W,H))
    return screen(f,lambda c:[text(c,s_,540,y,z,col,1,.18,scale=pop(t,q)*(1 if t<e_ else 0)) for s_,y,z,col,q,e_ in(('DRY',250,210,(1,.80,.35),dr,it),('ITCHY',250,200,(1,.62,.45),it,bl),('BLURRY',250,190,WH,bl,of),('how often',190,96,WH,of,99),('DO WE BLINK?',320,118,GOLD,of+.1,99))])
def s4(t,i):
    a,b=cut(4),cut(5); ab=W_(4,'ABOUT')-.1; f=scr(BV,t); cm=cam(t,a,b,(960,580,1.0),(960,575,1.08)); n=int(cl((t-ab)/(b-ab-.7))*15); ph=(cl((t-ab)/(b-ab-.7))*15)%1; mo,ta=moth(i,t,'cap'); sh='shut' if t>ab and n<15 and ph<.38 else 'wide'
    f=fdraw(f,lambda c:(boy(c,850,1015,.86,t,poses(t,[(0,'shrug'),(ab,'point')]),mo,(.3,-.2),talk=ta*.5,shadow=.35,eyes=sh),pip(c,1150,690,.95,t,0,(-.5,-.4),eyes=sh)),cm,rim=((1,.9,.8),-4,3))
    def h(c):
        if t<ab: return
        k=pop(t,ab); x,y=540,300; c.new_path(); c.arc(x,y,190*k,0,7); c.set_source_rgb(1,1,1); c.fill_preserve(); st(c,16); c.new_path(); c.arc(x,y,150*k,-math.pi/2,-math.pi/2+2*math.pi*n/15+.001); c.set_source_rgb(1,.72,.12); c.set_line_width(30); c.set_line_cap(0); c.stroke(); text(c,str(n),x,y-10,170,(.15,.16,.36),1,0,scale=k*(1+.12*math.exp(-9*ph))); text(c,'blinks a minute',540,565,78,WH,1,.2,scale=k)
    return screen(f,h)
def s5(t,i):
    a=cut(5); cm=cam(t,a,TOTAL,(1000,560,1.25),(960,565,1.02)); mo,ta=moth(i,t,'pip'); w=W_(5,'BLINK')+.05; sh='shut' if 0<t-w<.28 or .55<t-w<.8 else 'wide'; f=wood(t,cm,0,0,(1230,60)); f=fdraw(f,lambda c:(boy(c,845,930,.80,t,poses(t,[(0,'rest'),(a+.2,'point')]),0,(.1,0),eyes=sh),pip(c,1130,540,1.0,t,mo,(-.1,0),ta,shadow=935,eyes=sh)),cm,rim=RM); return screen(f,lambda c:top(c,'Did you just','BLINK?',240,WH,GOLD,t,a+.1,96,190))
P='pop'; SFX=[(P,.05,.3),(P,W_(1,'WHO')-.1,.28),(P,N3[0],.3),(P,N3[1],.3),('ding',N3[2],.22),(P,W_(2,'STOPS')-.05,.28),(P,W_(3,'HOW')-.1,.25),(P,W_(2,'BLINK')-.05,.25),(P,W_(2,'WIPER')-.25,.28),('shim',W_(2,'SWEEPS')-.15,.16),(P,W_(3,'DRY')-.15,.28),(P,W_(3,'ITCHY')-.15,.28),(P,W_(3,'BLURRY')-.15,.28),('ding',cut(5)-.65,.22),(P,W_(5,'BLINK')+.05,.3)]
if __name__=='__main__': ep.main([(0,s0)]+[(cut(k),globals()[f's{k}']) for k in range(1,6)],SFX,bright=(s1,s2,s3))
