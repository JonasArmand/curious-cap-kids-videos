"""Thumbnails (1280x720) for long videos: one big face, one question, at most 4 words, nothing in the lower right corner (time badge).
Run: KOKORO_DIR=<models> CCK_LAND=1 python3 toon/thumbs.py"""
import os,random,math
from toon import *; import sys,day_night as D, props, sets, sinkfloat as SF, drippy as DR, leaves as LV
from ep import Cam as C2
L1=Layer(); OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','thumbs'); os.makedirs(OUT,exist_ok=True)
def put(f,fn,rim=((1,.95,.85),-6,3)): c=L1.clear(); fn(c); return over(f,L1.arr(),rim=rim)
def words(f,rows): return put(f,lambda c:[(c.save(),c.translate(x,y),c.rotate(r),text(c,s,0,0,z,col,1,.2),c.restore()) for s,x,y,z,col,r in rows],None)
def rays(c,x,y,n,col,r=2300):
    for q in range(n): u=q*2*math.pi/n+.08; w=math.pi/n*.5; c.new_path(); c.move_to(x,y); c.line_to(x+r*math.cos(u-w),y+r*math.sin(u-w)); c.line_to(x+r*math.cos(u+w),y+r*math.sin(u+w)); c.close_path(); c.set_source_rgba(*col); c.fill()
def save(f,n): f=grade(f,0,.14); f=cv2.resize(f,(1280,720),interpolation=cv2.INTER_AREA); f=cv2.convertScaleAbs(f,alpha=1.05,beta=2); cv2.imwrite(f'{OUT}/{n}.jpg',f,[1,93])
YL,WH,GR,CY,OR=(1,.86,.12),(1,1,1),(.45,.95,.42),(.60,.92,1),(1,.62,.25); T=.9
ONLY=sys.argv[1:]   # names to save; none = all
_save=save
def save(f,n): return _save(f,n) if not ONLY or n in ONLY else None
# 1 sink or float
f=props.macro([(.30,.72,1),(.08,.30,.78),(.6,.9,1),(.35,.65,1),(.85,.97,1)],4); f=plate(f,Cam(960,540,1.05),.3)
def d(c):
    c.save(); c.translate(1290,700); c.scale(1.42,1.42); c.translate(-SF.CX,-640); SF.tank(c,2.,()); c.restore()
    SF.item(c,'apple',1130,540,1.75,-.18); SF.item(c,'coin',1470,530,1.9,.2)
    for x,y in((1130,335),(1470,335)): text(c,'?',x,y,130,WH,1,.2)
    boy(c,430,1330,1.72,T,((22,8),(100,120)),.95,(.95,.35),eyes='wide')
f=put(f,d); f=words(f,[('SINK?',905,140,165,OR,-.03),('FLOAT?',1530,140,165,GR,.02)]); save(f,'sink_or_float')
# 2 drippy
f=plate(DR.SKB,Cam(960,540,1.),.1); f=put(f,lambda c:rays(c,1250,620,18,(1,1,1,.13)),None)
f=over(f,plate(DR.CW[2],Cam(960,560,1.),.6))
def d(c):
    r=random.Random(5)
    for x,y,s in((760,300,1.),(900,820,.9),(1660,430,1.1),(1610,800,.8),(90,560,.9),(1800,180,.8)): [line(c,[(x+e*16,y-120*s),(x+e*16,y-190*s)],9,(1,1,1,.75)) for e in(-1,0,1)]; DR.buddy(c,x,y,s*1.15,T,1)
    [line(c,[(1250+e*95,210-abs(e)*-40),(1250+e*95,70-abs(e)*-40)],16,(1,1,1,.85)) for e in(-1,0,1)]
    DR.drip(c,1250,640,2.75,T,.10,mood='wow',look=(-.3,.7),arms=1.)
    boy(c,400,1420,1.62,T,((22,8),(100,130)),.9,(.95,-.1),eyes='wide')
f=put(f,d); f=words(f,[('WHERE DOES',545,130,142,WH,-.03),('IT GO?',540,300,205,YL,-.03)]); save(f,'drippy')
# 3 leaves
f=plate(props.MA,Cam(960,540,1.05),.3); f=glow(f,1290,560,900,(110,200,255),.5)
def half(c,col,x0,w): c.save(); c.rectangle(x0,-50,w,1200); c.clip(); LV.leaf(c,0,0,1,0,col) if 0 else LV.leaf(c,1290,405,1.62,.06,col); c.restore()
def d(c):
    half(c,LV.GRN,900,392); half(c,LV.ORG,1292,600)
    boy(c,440,1370,1.72,T,((22,8),(98,112)),1.,(.95,-.15),eyes='wide'); pip(c,1690,690,1.25,.6,.5,(-.8,-.5))
f=put(f,d); f=words(f,[('WHO',300,125,185,WH,-.03),('PAINTED IT?',1230,125,185,YL,-.01)]); save(f,'leaves')
# 4 day and night
f=plate(D.SKY1,Cam(960,540,1.),.1)*0; f[:]=(74,26,18); f=cv2.add(f,sets.stars(420,6)[MY:MY+H,MX:MX+W] if sets.stars(420,6).shape[0]>H else sets.stars(420,6)); f=glow(f,1960,430,900,(90,190,255),.9)
g=globe(15,18,sun=(.92,.15,.36)); f=place_globe(f,g,1270,650,375,14)
f=put(f,lambda c:(disc(c,1850,190,170,(1,.80,.22),14),[line(c,[(1850+205*math.cos(u),190+205*math.sin(u)),(1850+270*math.cos(u),190+270*math.sin(u))],26,(1,.80,.22)) for u in np.arange(1.0,3.6,.36)],boy(c,400,1430,1.66,T,((22,8),(110,140)),.95,(.95,-.1),eyes='wide')),((1,.85,.6),6,2))
f=words(f,[('WHERE DOES',530,115,142,WH,-.02),('THE SUN GO?',530,265,142,YL,-.02)]); save(f,'day_and_night')
# 5 small as an ant
import props_ant as PA
f=PA.meadow(T,Cam(960,540,1.15),None,0); f=glow(f,1250,480,900,(150,240,255),.45)
def d(c): PA.ant(c,1470,1425,3.55,T,-1,flower=True,look=(.5,.5),shadow=0); boy(c,390,1010,.92,T,((108,150),(108,150)),.95,(.95,-.5),eyes='wide')
f=put(f,d,((.65,1,.95),-6,3)); f=words(f,[('SMALL AS',440,120,150,WH,-.03),('AN ANT?',440,275,170,YL,-.03)]); save(f,'ant')
# 6 swallow a seed
import props_seed as PS
f=props.wood(T,Cam(960,540,1.1),0,0,(1500,150))
def d(c):
    X,Y,K=1360,1420,2.0
    for e in(-1,1): c.save(); c.translate(X+e*112*K,Y-440*K); c.rotate(e*(1.5 if e<0 else .8)); PS.sprout(c,0,0,1.45,1,T+e); c.restore()
    boy(c,X,Y,K,T,((22,8),(22,8)),.75,(-.8,.35)); PS.seed(c,430,760,1.75,T,-.12)
f=put(f,d,((.55,.85,1.),-6,3)); f=words(f,[('TREE IN',470,125,165,WH,-.03),('MY TUMMY?',510,285,140,YL,-.03)]); save(f,'seed')
# 7 never slept
if not ONLY or 'never_slept' in ONLY:
    import props_night as PN
    f=plate(PN.BEDR,Cam(960,540,1.2),.6); f=glow(f,1330,560,900,(150,200,255),.40)
    def d(c): boy(c,1330,1420,1.85,T,((108,150),(22,8)),0,(-.5,.1),eyes='tired',frown=True); PN.sock(c,1330,1420,1.85,T); PN.clock(c,430,700,1.75,3)
    f=put(f,d,((1,.8,.6),-6,3)); f=words(f,[('NEVER',420,130,185,WH,-.03),('SLEPT?',430,300,185,YL,-.03)]); save(f,'never_slept')
# 8 dancing raisins
if not ONLY or 'raisins' in ONLY:
    import raisin_props as RP
    f=plate(RP.UND,Cam(960,540,1.05),.3); f=glow(f,1330,560,1000,(255,230,170),.4)
    def d(c): RP.rising(c,T,16,3); RP.raisin(c,1330,640,4.0,T,1,1,(-.4,.1),'wow',-.12); boy(c,340,1420,1.55,T,((22,8),(108,150)),.95,(.95,-.2),eyes='wide')
    f=put(f,d); f=words(f,[('RAISINS CAN',560,120,150,WH,-.02),('DANCE?',500,290,190,YL,-.03)]); save(f,'raisins')
# 9 popcorn
if not ONLY or 'popcorn' in ONLY:
    import corn_props as CO
    f=plate(CO.TEAL,Cam(960,540,1.05),.3); f=glow(f,1330,600,1000,(170,240,255),.5)
    def d(c): CO.burst(c,1290,640,.2,0,900,18); CO.kernel(c,480,740,2.5,T,(.8,-.1),'wow',.9,-.08); CO.fluff(c,1290,650,3.3,T,(-.5,0),'happy',sd=1)
    f=put(f,d); f=words(f,[('WHY DOES',500,130,150,WH,-.03),('IT POP?',500,290,185,YL,-.03)]); save(f,'popcorn')
