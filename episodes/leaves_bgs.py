import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.environ['CCK_LAND']='1'
from bglib import *
P=lambda *a:a
def tree(img,x,by,h,cols,seed=0):
    r=random.Random(seed); s,c=layer(); w=h*.09
    c.move_to(x-w,by); c.curve_to(x-w*.6,by-h*.4,x-w*.5,by-h*.6,x-w*.3,by-h*.75); c.line_to(x+w*.3,by-h*.75); c.curve_to(x+w*.5,by-h*.6,x+w*.6,by-h*.4,x+w,by); c.close_path(); c.set_source_rgb(*rgb('5a3a22')); c.fill()
    for k,(pal,n,sp,rr) in enumerate(((cols[0],40,1.0,(.16,.26)),(cols[1],40,.8,(.12,.2)),(cols[2],30,.55,(.07,.13)))):
        for _ in range(n):
            a=r.uniform(0,6.28); q=math.sqrt(r.random())*sp; c.set_source_rgb(*rgb(pal))
            c.arc(x+math.cos(a)*h*.42*q,by-h*.9+math.sin(a)*h*.34*q-k*h*.03,r.uniform(*rr)*h,0,7); c.fill()
    return over(img,arr(s))
def leaves(img,n,y0,y1,seed=3,cols=('d9792b','e8a02f','c4452a','f0c040','b5331e')):
    r=random.Random(seed); s,c=layer()
    for _ in range(n):
        x=r.uniform(0,W); y=r.uniform(y0,y1); k=.5+.9*(y-y0)/(y1-y0); c.save(); c.translate(x,y); c.rotate(r.uniform(0,6.28)); c.scale(k,k*.55)
        c.arc(0,0,16,0,7); c.set_source_rgb(*rgb(r.choice(cols))); c.fill(); c.restore()
    return over(img,arr(s))
AUT=[('d9792b','e8a02f','f0c040'),('c4452a','d9792b','e8a02f'),('e8a02f','f0c040','b5c93a'),('b5331e','c4452a','d9792b')]
# A park morning
i=sky([(0,'6fb5ee'),(.55,'cde8f5'),(1,'fff1d6')],760); i=glow(i,330,210,430)
i=cloud(i,1350,230,1.1,.9); i=cloud(i,760,150,.7,.8)
i=hill(i,640,40,1.4,'b6cfc0','cfe0c5',blur=3)
for n,x in enumerate(range(80,1900,230)): i=tree(i,x+(n%3)*30,700+(n%2)*30,300+(n*53)%110,AUT[n%4],n)
i=hill(i,790,30,2.6,'a7c957','7aa23a',0,blur=1.5); i=hill(i,900,25,.4,'8fb83e','4f7d2a',0)
i=leaves(i,420,830,1075); finish(grass(i,930),'l_A.jpg')
# B close leaf bokeh
s,c=layer(); g=cairo.LinearGradient(0,0,W,H); [g.add_color_stop_rgb(o,*rgb(h)) for o,h in((0,'f4c97a'),(.5,'e9a152'),(1,'b9602f'))]; c.set_source(g); c.paint(); i=arr(s)[...,:3]
s,c=layer(); r=random.Random(8)
for _ in range(70):
    c.set_source_rgba(*rgb(r.choice(['ffd966','f08a24','9bbb3c','ffe9a8','c4452a'])),r.uniform(.25,.6)); c.arc(r.uniform(0,W),r.uniform(0,H),r.uniform(25,120),0,7); c.fill()
i=over(i,cv2.GaussianBlur(arr(s),(0,0),7))
s,c=layer(); c.set_source_rgb(*rgb('4a2f1c')); c.move_to(W,300); c.curve_to(1500,380,1200,330,800,430); c.line_to(800,470); c.curve_to(1200,380,1500,430,W,360); c.fill(); i=over(i,cv2.GaussianBlur(arr(s),(0,0),3)); finish(i,'l_B.jpg')
# C inside leaf cells (two variants)
def cells(seed,pale,dots):
    r=random.Random(seed); s,c=layer(); c.set_source_rgb(*rgb('2f7d3a' if not pale else '6e9a33')); c.paint()
    for row in range(-1,7):
        for col in range(-1,11):
            cx=col*230+(115 if row%2 else 0)+r.uniform(-8,8); cy=row*190+r.uniform(-8,8)
            c.new_path()
            for k in range(6): a=k*math.pi/3+.5; c.line_to(cx+math.cos(a)*118,cy+math.sin(a)*112)
            c.close_path(); g=cairo.RadialGradient(cx,cy,10,cx,cy,120); g.add_color_stop_rgb(0,*rgb('c7e88a' if not pale else 'e6e69a')); g.add_color_stop_rgb(1,*rgb('7cc055' if not pale else 'b9c85a')); c.set_source(g); c.fill_preserve(); c.set_source_rgb(*rgb('e9f7cc')); c.set_line_width(9); c.stroke()
            for _ in range(5):
                x=cx+r.uniform(-62,62); y=cy+r.uniform(-58,58); c.save(); c.translate(x,y); c.rotate(r.uniform(0,3)); c.scale(1,.6); c.arc(0,0,r.uniform(14,22),0,7); c.restore(); c.set_source_rgb(*rgb('2c6b2f')); c.fill()
            if dots:
                for _ in range(3):
                    c.set_source_rgb(*rgb(r.choice(['f08a24','f2c230','e8651c']))); c.arc(cx+r.uniform(-70,70),cy+r.uniform(-65,65),r.uniform(6,10),0,7); c.fill()
    return cv2.GaussianBlur(arr(s)[...,:3],(0,0),1.2)
finish(cells(1,False,False),'l_C.jpg'); finish(cells(2,True,True),'l_C2.jpg')
# D dusk, short cold days
i=sky([(0,'26396e'),(.5,'a1578a'),(1,'f6a05a')],820); i=stars(i,70); i=glow(i,1350,800,520,(1,.7,.4))
i=hill(i,760,50,.8,'5b4678','3b3058',blur=3)
for n,x in enumerate(range(60,1900,260)): i=tree(i,x,860,260+(n*47)%90,[('3a2f55',)*1][0:1]*3 if False else ('34294d','3d3158','2f2646'),n+20)
i=hill(i,930,25,2.2,'2f2a48','1f1b33'); finish(i,'l_D.jpg')
# E surprise party forest
i=sky([(0,'8cc7f0'),(1,'fff0c8')],800); i=glow(i,960,120,600)
r=random.Random(5)
for n in range(15): i=tree(i,r.uniform(0,W),r.uniform(760,880),r.uniform(380,560),AUT[n%4],n+40)
s,c=layer()
for k in range(9):
    x=250+k*190; g=cairo.LinearGradient(x,0,x+160,H*.9); g.add_color_stop_rgba(0,1,.95,.7,.22); g.add_color_stop_rgba(1,1,.95,.7,0); c.set_source(g); c.move_to(x,0); c.line_to(x+90,0); c.line_to(x+330,H*.9); c.line_to(x+150,H*.9); c.close_path(); c.fill()
i=over(i,cv2.GaussianBlur(arr(s),(0,0),9)); i=hill(i,930,20,1.1,'d9792b','a85a1c'); i=leaves(i,600,900,1075,9); finish(i,'l_E.jpg')
# F soil cross-section
i=sky([(0,'9bd3f0'),(1,'e8f6ff')],430); s,c=layer(); g=cairo.LinearGradient(0,470,0,H); g.add_color_stop_rgb(0,*rgb('86593a')); g.add_color_stop_rgb(1,*rgb('3d2616')); c.set_source(g); c.rectangle(0,455,W,H); c.fill()
r=random.Random(2)
for _ in range(260): c.set_source_rgba(*rgb(r.choice(['a3774f','5a3a22','c19a6b','2e1b0e'])),.8); c.arc(r.uniform(0,W),r.uniform(480,H),r.uniform(3,12),0,7); c.fill()
c.set_source_rgba(*rgb('e0c9a0'),.9); c.set_line_cap(1)
for x0 in (300,760,1180,1600):
    c.set_line_width(9); c.move_to(x0,470)
    for k in range(1,7): c.curve_to(x0+r.uniform(-60,60),470+k*55,x0+r.uniform(-70,70),470+k*75,x0+r.uniform(-90,90),470+k*95)
    c.stroke()
c.set_source_rgb(*rgb('4f9a33')); c.rectangle(0,440,W,36); c.fill(); i=over(i,arr(s)); i=grass(i,470) if False else i; finish(i,'l_F.jpg')
# G sunset
i=sky([(0,'4b3a8c'),(.5,'e0728a'),(1,'ffb35a')],760); i=glow(i,960,720,640,(1,.8,.5)); i=cloud(i,480,260,1.0,.6); i=cloud(i,1450,340,.9,.55)
i=hill(i,700,50,.3,'8a4a7a','5c3366',blur=3)
for n,x in enumerate(range(100,1900,330)): i=tree(i,x,840,300+(n*61)%80,('3a2a4a','45325a','33253f'),n+60)
i=hill(i,900,30,1.9,'3a2a4a','241a30'); i=tree(i,230,1040,620,('2b1f3a','372846','241a30'),99); i=leaves(i,120,940,1070,4); finish(i,'l_G.jpg')
# H pine forest
def pine(img,x,by,h,seed):
    s,c=layer(); c.set_source_rgb(*rgb('4a2f1c')); c.rectangle(x-h*.03,by-h*.15,h*.06,h*.15); c.fill()
    for k in range(6):
        w=h*(.34-.04*k); y=by-h*.12-k*h*.14; col=('1f5a35','286a3f','2f7a47')[k%3]; c.set_source_rgb(*rgb(col)); c.move_to(x-w,y); c.line_to(x,y-h*.3); c.line_to(x+w,y); c.close_path(); c.fill()
    return over(img,arr(s))
i=sky([(0,'86bde8'),(1,'eaf6f8')],800); i=glow(i,1500,180,420); i=cloud(i,500,200,1.0,.85)
i=hill(i,620,45,2.0,'9db7c9','c3d6d0',blur=3)
r=random.Random(12)
for n in range(9): i=pine(i,r.uniform(0,W),r.uniform(700,780),r.uniform(260,340),n)
i=hill(i,800,30,.7,'5f8f4a','3f6b34')
for n in range(8): i=pine(i,150+n*250+r.uniform(-40,40),r.uniform(900,1000),r.uniform(520,680),n+20)
finish(grass(hill(i,960,20,1.2,'6b4a2a','3d2a16'),1010),'l_H.jpg')
