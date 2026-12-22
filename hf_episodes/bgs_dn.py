import sys,os; sys.path.insert(0,os.getcwd()); os.environ['CCK_LAND']='1'
from bglib import *
OUT='../hf_episodes/day_and_night/assets/'
os.makedirs('backgrounds',exist_ok=True)
def poly(img,pts,col1,col2=None,blur=1.2):
    s,c=layer(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
    if col2: g=cairo.LinearGradient(0,min(p[1] for p in pts),0,max(p[1] for p in pts)); g.add_color_stop_rgb(0,*rgb(col1)); g.add_color_stop_rgb(1,*rgb(col2)); c.set_source(g)
    else: c.set_source_rgb(*rgb(col1))
    c.fill(); return over(img,cv2.GaussianBlur(arr(s),(0,0),blur))
def disk(img,x,y,r,c1,c2):
    s,c=layer(); g=cairo.RadialGradient(x-r*.3,y-r*.3,r*.1,x,y,r); g.add_color_stop_rgb(0,*rgb(c1)); g.add_color_stop_rgb(1,*rgb(c2)); c.set_source(g); c.arc(x,y,r,0,7); c.fill(); return over(img,cv2.GaussianBlur(arr(s),(0,0),1.2))
# garden at sunset
i=sky([(0,'4a4390'),(.45,'f0805c'),(1,'ffd98a')],1000); i=glow(i,1400,640,560,(1,.85,.55)); i=disk(i,1400,650,140,'fff6c0','ffd23f')
for x,y,sc_,a in((330,260,1.7,.55),(1560,190,1.4,.5),(900,380,1.2,.45)): i=cloud(i,x,y,sc_,a)
i=hill(i,800,40,2.0,'356f45','1f4a2c',trees=14,tc='1f4a2c',blur=2); i=hill(i,900,22,.6,'3f8f4a','2a6a35',blur=1.5); i=grass(i,930); finish(i,OUT+'bg_garden.jpg')
# space
i=sky([(0,'070a24'),(1,'151a52')],1080); i=stars(i,260); i=glow(i,40,440,640,(1,.85,.4)); i=disk(i,40,440,250,'fff3b0','ffb020'); finish(i,OUT+'bg_space.jpg')
# room
i=sky([(0,'f0dcb4'),(1,'dcbf8c')],760)
i=poly(i,[(120,130),(500,130),(500,430),(120,430)],'bfe3f7','8fc6ea',1.2)
i=poly(i,[(100,110),(520,110),(520,135),(100,135)],'9a6b3a',None,1); i=poly(i,[(100,425),(520,425),(520,450),(100,450)],'9a6b3a',None,1)
i=poly(i,[(298,130),(322,130),(322,430),(298,430)],'9a6b3a',None,1); i=poly(i,[(120,268),(500,268),(500,292),(120,292)],'9a6b3a',None,1)
i=poly(i,[(0,740),(1920,740),(1920,1080),(0,1080)],'c58a52','8a5a30',1.5); i=poly(i,[(0,725),(1920,725),(1920,752),(0,752)],'d9a56a',None,1)
i=glow(i,300,500,520,(1,.95,.7)); finish(i,OUT+'bg_room.jpg')
# night
i=sky([(0,'050820'),(1,'2b2f7a')],1000); i=stars(i,220); i=glow(i,1450,250,420,(.8,.85,1)); i=disk(i,1450,250,110,'fffbe8','e9e3c0')
i=hill(i,820,35,1.1,'1b2a5a','0e1840',trees=18,tc='0e1840',blur=2); i=hill(i,930,20,3.0,'13204a','0a1238',blur=1.5); finish(i,OUT+'bg_night.jpg')
# quiz / vocab
i=sky([(0,'5fa8ec'),(.7,'cfe8f7'),(1,'f4fbff')],1000); i=glow(i,1560,150,420)
for x,y,sc_,a in((380,330,2.0,.95),(1000,200,1.6,.9),(1500,430,1.8,.95),(720,700,1.2,.85)): i=cloud(i,x,y,sc_,a)
i=hill(i,960,35,1.5,'a7d07a','7fb85a',blur=2); finish(i,OUT+'bg_quiz.jpg')
# garden split: sky layer (no sun) + foreground hills/grass with alpha
def sky_only():
    i=sky([(0,'4a4390'),(.45,'f0805c'),(1,'ffd98a')],1000)
    for x,y,sc_,a in((330,260,1.7,.55),(1560,190,1.4,.5),(900,380,1.2,.45)): i=cloud(i,x,y,sc_,a)
    return i
def fg(base):
    i=base.copy()
    i=hill(i,800,40,2.0,'356f45','1f4a2c',trees=14,tc='1f4a2c',blur=.01); i=hill(i,900,22,.6,'3f8f4a','2a6a35',blur=.01); i=grass(i,930); return i
sk=sky_only(); finish(sk,OUT+'bg_garden_sky.jpg')
b=fg(np.zeros((H,W,3),np.uint8)); w=fg(np.full((H,W,3),255,np.uint8))
a=1-(w.astype(np.float32)-b.astype(np.float32)).mean(2)/255; a=np.clip(a,0,1)
col=np.where(a[...,None]>.01,b/np.maximum(a[...,None],.01),0).clip(0,255)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-.22*np.clip(((xx-W/2)/(W*.75))**2+((yy-H*.55)/(H*.68))**2-.25,0,1)
col=col*v[...,None]
cv2.imwrite('hf_episodes/day_and_night/assets/fg_garden.png',np.dstack([col,a*255]).astype(np.uint8))
