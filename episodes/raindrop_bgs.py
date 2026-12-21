import sys,os;sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.environ['CCK_LAND']='1'
from bglib import *
def poly(img,pts,col1,col2=None,blur=1.2):
    s,c=layer(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
    if col2: g=cairo.LinearGradient(0,min(p[1] for p in pts),0,max(p[1] for p in pts)); g.add_color_stop_rgb(0,*rgb(col1)); g.add_color_stop_rgb(1,*rgb(col2)); c.set_source(g)
    else: c.set_source_rgb(*rgb(col1))
    c.fill(); return over(img,cv2.GaussianBlur(arr(s),(0,0),blur))
# A: bright sky with big clouds
i=sky([(0,'5fa8ec'),(.7,'cfe8f7'),(1,'f4fbff')],1000); i=glow(i,1560,150,420)
for x,y,sc_,a in((380,330,2.0,.95),(1000,200,1.6,.9),(1500,430,1.8,.95),(720,640,1.2,.85)): i=cloud(i,x,y,sc_,a)
i=hill(i,960,35,1.5,'a7d07a','7fb85a',blur=2); finish(i,'r_A.jpg')
# S: stormy sky
i=sky([(0,'4a5568'),(.6,'7d8a9a'),(1,'aab5c2')],1000)
for x,y,sc_ in((300,260,2.4),(1000,180,2.8),(1650,300,2.4),(700,520,1.8),(1400,560,1.8)): i=cloud(i,x,y,sc_,.9)
s,c=layer(); c.set_source_rgba(.2,.25,.35,.45); c.paint(); i=over(i,arr(s)); i=hill(i,990,30,1.2,'6b7d6a','4b5d4a'); finish(i,'r_S.jpg')
# B: mountain slope with flowers
i=sky([(0,'7fbcf0'),(1,'e6f4fb')],900); i=cloud(i,1500,200,1.2,.9); i=cloud(i,500,150,.9,.85)
i=poly(i,[(0,700),(500,520),(1000,640),(1500,430),(1920,560),(1920,1080),(0,1080)],'9db4c8','6f8aa6',3)
i=poly(i,[(0,260),(1920,860),(1920,1080),(0,1080)],'6fb04a','3f7d2f',1.5)
s,c=layer(); r=random.Random(3)
for _ in range(120):
    x=r.uniform(0,W); y=260+x*.31+r.uniform(40,500)
    if y<1080: c.set_source_rgb(*rgb(r.choice(['ff6f91','ffd23f','ffffff','b57bff']))); c.arc(x,y,r.uniform(5,10),0,7); c.fill()
for _ in range(14):
    x=r.uniform(100,1800); y=260+x*.31+r.uniform(60,420); c.set_source_rgb(*rgb(r.choice(['8d8d94','a6a6ae']))); c.arc(x,y,r.uniform(14,34),0,7); c.fill()
i=over(i,arr(s)); finish(i,'r_B.jpg')
# C: river meadow
i=sky([(0,'6fb5ee'),(1,'e8f6ff')],760); i=cloud(i,1400,170,1.0,.9); i=cloud(i,420,230,.8,.8)
i=hill(i,600,45,1.2,'a9cfa0','cfe5c3',blur=3); i=hill(i,720,30,2.0,'7fb85a','5f9a33',blur=1.5)
s,c=layer(); g=cairo.LinearGradient(0,700,0,H); g.add_color_stop_rgb(0,*rgb('4fa8e0')); g.add_color_stop_rgb(1,*rgb('2f78c0')); c.set_source(g)
c.move_to(0,760); c.curve_to(500,720,800,860,1200,820); c.curve_to(1500,790,1700,860,1920,840); c.line_to(1920,1080); c.line_to(0,1080); c.close_path(); c.fill()
i=over(i,arr(s)); finish(i,'r_C.jpg')
# D: sea
i=sky([(0,'4f9fe8'),(.6,'bfe3f7'),(1,'fff1cf')],620); i=glow(i,1450,560,500); i=cloud(i,420,200,1.0,.9); i=cloud(i,1200,130,.7,.8)
s,c=layer(); g=cairo.LinearGradient(0,600,0,H); g.add_color_stop_rgb(0,*rgb('3aa8d8')); g.add_color_stop_rgb(1,*rgb('0f5a9a')); c.set_source(g); c.rectangle(0,600,W,H); c.fill()
r=random.Random(7)
for _ in range(60):
    x=r.uniform(0,W); y=r.uniform(630,1070); c.set_source_rgba(1,1,1,.35); c.set_line_width(5); c.move_to(x,y); c.curve_to(x+25,y-12,x+55,y-12,x+80,y); c.stroke()
i=over(i,arr(s)); finish(i,'r_D.jpg')
# E: hot sunny sky
i=sky([(0,'3f95ea'),(.55,'9ed4f5'),(1,'fff2c8')],1000); i=glow(i,300,160,600,(1,.95,.7)); i=cloud(i,1300,300,1.4,.7)
i=hill(i,980,35,1.1,'a7d07a','7fb85a',blur=2); finish(i,'r_E.jpg')
