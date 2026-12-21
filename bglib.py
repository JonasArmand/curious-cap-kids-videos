import math,random,numpy as np,cv2,cairocffi as cairo
import os
W,H=(1920,1080) if os.environ.get('CCK_LAND')=='1' else (1080,1920); rnd=random.Random(11)
import os; os.makedirs('backgrounds',exist_ok=True)
def layer(): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); return s,cairo.Context(s)
def arr(s): s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4).copy()
def over(img,l): inv=cv2.merge([255-l[...,3]]*3); return cv2.add(cv2.multiply(img,inv,scale=1/255),l[...,:3])
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))
def sky(stops,y1=1500):
    s,c=layer(); g=cairo.LinearGradient(0,0,0,y1)
    for o,h in stops: g.add_color_stop_rgb(o,*rgb(h))
    c.set_source(g); c.paint(); return arr(s)[...,:3]
def glow(img,x,y,r,col=(1,.95,.75)):
    s,c=layer(); g=cairo.RadialGradient(x,y,0,x,y,r)
    for o,a in((0,1),(.12,.95),(.16,.4),(.5,.12),(1,0)): g.add_color_stop_rgba(o,*col,a)
    c.set_source(g); c.paint(); return over(img,arr(s))
def cloud(img,x,y,sc,a=.95):
    s,c=layer()
    for _ in range(40):
        dx=rnd.uniform(-190,190); r=rnd.uniform(35,95)*(1-abs(dx)/330)
        cx,cy=x+dx*sc,y-r*sc*.55+rnd.uniform(-12,12)
        g=cairo.RadialGradient(cx-r*sc*.25,cy-r*sc*.35,0,cx,cy,r*sc)
        g.add_color_stop_rgba(0,1,1,1,a); g.add_color_stop_rgba(.7,.95,.96,1,a*.85); g.add_color_stop_rgba(1,.8,.87,.98,0)
        c.set_source(g); c.arc(cx,cy,r*sc,0,7); c.fill()
    return over(img,cv2.GaussianBlur(arr(s),(0,0),4))
def hill(img,base,amp,ph,top,bot,trees=0,tc='3f8536',blur=1.5):
    s,c=layer(); f=lambda x: base+amp*math.sin(x/230+ph)+amp*.35*math.sin(x/90+ph*2)
    for _ in range(trees):
        x=rnd.uniform(0,W); y=f(x)+8; r=rnd.uniform(16,34); c.set_source_rgb(*rgb(tc))
        for dx,dy,k in((0,-r,1),(-r*.6,-r*.35,.7),(r*.6,-r*.4,.75),(0,-r*1.7,.7)): c.arc(x+dx,y+dy,r*k,0,7); c.fill()
    c.move_to(0,H)
    for x in range(0,W+8,8): c.line_to(x,f(x))
    c.line_to(W,H); c.close_path()
    g=cairo.LinearGradient(0,base-amp,0,base+520); g.add_color_stop_rgb(0,*rgb(top)); g.add_color_stop_rgb(1,*rgb(bot)); c.set_source(g); c.fill()
    return over(img,cv2.GaussianBlur(arr(s),(0,0),blur))
def stars(img,n):
    s,c=layer()
    for _ in range(n):
        c.set_source_rgba(1,1,1,rnd.uniform(.4,1)); c.arc(rnd.uniform(0,W),rnd.uniform(0,1500),rnd.uniform(1.5,4.5),0,7); c.fill()
    return over(img,arr(s))
def finish(img,name):
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    v=1-.22*np.clip(((xx-W/2)/(W*.75))**2+((yy-H*.55)/(H*.68))**2-.25,0,1)
    img=np.clip(img*v[...,None]+np.random.default_rng(3).normal(0,2.2,(H,W,1)),0,255).astype(np.uint8)
    cv2.imwrite('backgrounds/'+name,img,[1,93])
def grass(img,y0=1560):
    s,c=layer()
    for _ in range(3000):
        x=rnd.uniform(-20,W+20); y=rnd.uniform(y0,H); k=(y-y0)/(H-y0); l=(30+60*k)*(.5+rnd.random()); lean=rnd.uniform(-.4,.4)*l
        c.set_source_rgb(*rgb(rnd.choice(['2f7d24','4a9a2c','6fb634','93cc40']))); c.move_to(x-4,y); c.curve_to(x-2,y-l*.5,x+lean*.4,y-l*.85,x+lean,y-l); c.curve_to(x+lean*.5,y-l*.7,x+5,y-l*.4,x+8,y); c.fill()
    return over(img,arr(s))
