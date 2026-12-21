import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.environ['CCK_LAND']='1'
from bglib import *
def tree(img,x,by,h,cols,seed=0):
    r=random.Random(seed); s,c=layer(); w=h*.09
    c.move_to(x-w,by); c.curve_to(x-w*.6,by-h*.4,x-w*.5,by-h*.6,x-w*.3,by-h*.75); c.line_to(x+w*.3,by-h*.75); c.curve_to(x+w*.5,by-h*.6,x+w*.6,by-h*.4,x+w,by); c.close_path(); c.set_source_rgb(*rgb('5a3a22')); c.fill()
    for k,(pal,n,sp,rr) in enumerate(((cols[0],40,1.0,(.16,.26)),(cols[1],40,.8,(.12,.2)),(cols[2],30,.55,(.07,.13)))):
        for _ in range(n):
            a=r.uniform(0,6.28); q=math.sqrt(r.random())*sp; c.set_source_rgb(*rgb(pal))
            c.arc(x+math.cos(a)*h*.42*q,by-h*.9+math.sin(a)*h*.34*q-k*h*.03,r.uniform(*rr)*h,0,7); c.fill()
    return over(img,arr(s))
GR=[('3f8f3a','57a847','7cc25a'),('2f7a3a','47994a','6db85a')]
def fence(img,y):
    s,c=layer(); c.set_source_rgb(*rgb('d9b98a'))
    for x in range(0,W,70): c.rectangle(x,y,52,190); c.fill()
    c.set_source_rgb(*rgb('b8946a')); c.rectangle(0,y+40,W,22); c.fill(); c.rectangle(0,y+120,W,22); c.fill()
    return over(img,arr(s))
def flowers(img,n,seed):
    r=random.Random(seed); s,c=layer()
    for _ in range(n):
        x=r.uniform(0,W); y=r.uniform(940,1070); c.set_source_rgb(*rgb(r.choice(['ff6f91','ffd23f','ffffff','b57bff']))); c.arc(x,y,r.uniform(6,12),0,7); c.fill()
    return over(img,arr(s))
# A sunny backyard
i=sky([(0,'6fb5ee'),(.6,'cde8f5'),(1,'fff6dc')],740); i=glow(i,1500,170,420); i=cloud(i,420,210,1.0,.9); i=cloud(i,1150,130,.7,.8)
i=hill(i,660,40,1.2,'a9cfa0','cfe5c3',blur=3)
for n,x in enumerate(range(60,1900,300)): i=tree(i,x+(n%2)*40,720,300+(n*41)%100,GR[n%2],n)
i=fence(i,640); i=hill(i,820,25,2.0,'8fc24a','5f9a33',0,blur=1.5); i=flowers(grass(i,930),90,1); finish(i,'s_A.jpg')
# B water bokeh
s,c=layer(); g=cairo.LinearGradient(0,0,0,H); [g.add_color_stop_rgb(o,*rgb(h)) for o,h in((0,'8fe0f5'),(.5,'3aa8d9'),(1,'0f5a9a'))]; c.set_source(g); c.paint(); i=arr(s)[...,:3]
s,c=layer(); r=random.Random(4)
for _ in range(60):
    c.set_source_rgba(1,1,1,r.uniform(.12,.4)); c.arc(r.uniform(0,W),r.uniform(0,H),r.uniform(12,70),0,7); c.fill()
i=over(i,cv2.GaussianBlur(arr(s),(0,0),5))
s,c=layer()
for k in range(8):
    x=150+k*230; g=cairo.LinearGradient(x,0,x+200,H*.8); g.add_color_stop_rgba(0,1,1,1,.28); g.add_color_stop_rgba(1,1,1,1,0); c.set_source(g); c.move_to(x,0); c.line_to(x+80,0); c.line_to(x+330,H*.8); c.line_to(x+150,H*.8); c.close_path(); c.fill()
i=over(i,cv2.GaussianBlur(arr(s),(0,0),8)); finish(i,'s_B.jpg')
# C backyard evening
i=sky([(0,'4b4a9c'),(.5,'e8798c'),(1,'ffc16a')],740); i=glow(i,400,720,560,(1,.8,.5)); i=cloud(i,1300,230,1,.6)
i=hill(i,670,45,1.0,'6a5a8f','8a6a9a',blur=3)
for n,x in enumerate(range(60,1900,300)): i=tree(i,x+(n%2)*40,730,290+(n*41)%100,('2f4a5a','3a5a64','2a4150'),n+9)
i=fence(i,650); i=hill(i,830,25,2.0,'4f7a4a','2f5a3a',0); i=grass(i,940); finish(i,'s_C.jpg')
