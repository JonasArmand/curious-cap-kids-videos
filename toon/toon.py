"""Curious Cap Kids v5: live rigged Cap and Pip, 3D globe, lighting. Everything is drawn per frame."""
import math,os,numpy as np,cv2,cairocffi as cairo
V=os.environ.get('CCK_V')=='1'; W,H=(1080,1920) if V else (1920,1080); FPS=30; BZ=1.43 if V else 1.; A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets/')
INK=(.05,.05,.07); cv2.setNumThreads(1)
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def sm(a,b,x): k=cl((x-a)/(b-a)); return k*k*(3-2*k)
def lerp(a,b,k): return a+(b-a)*k
def back(x,s=1.7): x=cl(x); x-=1; return 1+(s+1)*x**3+s*x*x
def pop(t,t0,d=.45): return 0. if t<=t0 else back((t-t0)/d)
def hx(h,a=1): return tuple(int(h[i:i+2],16)/255 for i in(0,2,4))+(a,)
# ---------- surfaces ----------
class Layer:
    def __init__(s,w=W,h=H): s.w,s.h=w,h; s.s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); s.c=cairo.Context(s.s)
    def clear(s): c=s.c; c.identity_matrix(); c.reset_clip(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.set_operator(cairo.OPERATOR_OVER); return c
    def arr(s): s.s.flush(); return np.frombuffer(s.s.get_data(),np.uint8).reshape(s.h,s.w,4)
def over(f,l,tint=None,rim=None):
    """premultiplied BGRA over frame, cropped to its box; tint=(b,g,r), rim=((b,g,r),dx,dy)"""
    a=l[...,3]; x,y,w,h=cv2.boundingRect(a)
    if not w: return f
    x0,y0=max(0,x-2),max(0,y-2); x1,y1=min(W,x+w+2),min(H,y+h+2); l=l[y0:y1,x0:x1]; a=l[...,3]; rgb=l[...,:3].copy()
    if rim:
        col,dx,dy=rim; M=np.float32([[1,0,dx],[0,1,dy]]); e=cv2.subtract(a,cv2.warpAffine(a,M,(a.shape[1],a.shape[0]),borderMode=cv2.BORDER_REPLICATE)); e=cv2.GaussianBlur(e,(0,0),1.6)
    if tint is not None: rgb=cv2.multiply(rgb,np.array([*tint,0],np.float64))
    if rim: rgb=cv2.min(cv2.add(rgb,cv2.merge([cv2.multiply(e,float(k)) for k in col])),cv2.merge([a]*3))
    R=f[y0:y1,x0:x1]; f[y0:y1,x0:x1]=cv2.add(cv2.multiply(R,cv2.merge([255-a]*3),scale=1/255),rgb); return f
def additive(f,small,k=1.):  # small = uint8 BGR of any size
    return cv2.add(f,cv2.multiply(cv2.resize(small,(W,H)),k) if k!=1 else cv2.resize(small,(W,H)))
_g={}
def glow(f,x,y,r,col,k=1.):
    key=(round(r),col)
    if key not in _g:
        n=128; yy,xx=np.mgrid[0:n,0:n].astype(np.float32); d=np.hypot(xx-63.5,yy-63.5)/63.5; g=np.clip(1-d,0,1)**2.2; _g[key]=(g[...,None]*np.array(col,np.float32)).astype(np.float32)
    s=_g[key]; q=4; R=int(r/q); X,Y=int(x/q)-R,int(y/q)-R; g=cv2.resize(s,(2*R,2*R)); sml=np.zeros((H//q,W//q,3),np.uint8)
    a,b,c,d=max(0,Y),min(H//q,Y+2*R),max(0,X),min(W//q,X+2*R)
    if a>=b or c>=d: return f
    sml[a:b,c:d]=np.clip(g[a-Y:b-Y,c-X:d-X]*k,0,255); return cv2.add(f,cv2.resize(sml,(W,H)))
# ---------- camera ----------
class Cam:
    def __init__(s,cx=960,cy=540,z=1.): s.cx,s.cy,s.z=cx,cy,z
    def m(s,d=1.):  # affine for a layer at depth d (0 = infinitely far, 1 = the character plane)
        z=(1+(s.z-1)*(.35+.65*d))*BZ; cx=960+(s.cx-960)*d; cy=540+(s.cy-540)*d; return z,W/2-cx*z,H/2-cy*z
    def ctx(s,c,d=1.): z,tx,ty=s.m(d); c.translate(tx,ty); c.scale(z,z)
    def pt(s,x,y,d=1.): z,tx,ty=s.m(d); return x*z+tx,y*z+ty
MX,MY=240,135   # painted layers cover world -240..2160 x -135..1215
def plate(img,cam,d,border=cv2.BORDER_REPLICATE):
    z,tx,ty=cam.m(d); k=2400/img.shape[1]; return cv2.warpAffine(img,np.float32([[z*k,0,tx-MX*z],[0,z*k,ty-MY*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=border)
# ---------- drawing ----------
def line(c,p,w,col): 
    c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*(col if len(col)==4 else col+(1,))); c.set_line_width(w); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.stroke()
def disc(c,x,y,r,col,out=0,oc=INK):
    c.new_path(); c.arc(x,y,r,0,7); c.set_source_rgba(*(col if len(col)==4 else col+(1,)))
    if out: c.fill_preserve(); c.set_source_rgb(*oc); c.set_line_width(out); c.stroke()
    else: c.fill()
def lin(x0,y0,x1,y1,*st):
    g=cairo.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgba(o,*(k if len(k)==4 else k+(1,))) for o,k in st]; return g
def rad(x0,y0,r0,x1,y1,r1,*st):
    g=cairo.RadialGradient(x0,y0,r0,x1,y1,r1); [g.add_color_stop_rgba(o,*(k if len(k)==4 else k+(1,))) for o,k in st]; return g
def rrect(c,x,y,w,h,r):
    c.new_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def text(c,s,x,y,size,col=(1,1,1),a=1,out=.17,font='Nunito Black',align=.5,scale=1.,oc=INK):
    if a<=0 or scale<=.01: return 0
    c.save(); c.select_font_face(font); c.set_font_size(size); e=c.text_extents(s); c.translate(x,y); c.scale(scale,scale); c.move_to(-e[4]*align,size*.35); c.text_path(s); c.set_line_join(1)
    if out: c.set_source_rgba(*oc,a); c.set_line_width(size*out); c.stroke_preserve()
    c.set_source_rgba(*col[:3],a); c.fill(); c.restore(); return e[4]
# ---------- Cap (same figure as kit.figure, with jointed arms and one seamless shirt) ----------
# arm = (upper, fore) in degrees, 0 = straight down, 90 = straight out, 180 = up
POSE={'rest':((22,8),(22,8)),'wave':((22,8),(98,162)),'point':((22,8),(92,104)),'pointup':((22,8),(120,142)),'open':((62,108),(62,108)),'cheer':((108,150),(108,150)),
      'shrug':((40,120),(40,120)),'think':((22,8),(48,205)),'hold':((22,8),(84,92)),'both':((78,96),(78,96))}
CAPC=dict(shirt=((.25,.88,.86),(.03,.5,.56)),mid=(.1,.7,.74),hair=None)
GIRL=dict(shirt=((1,.62,.5),(.85,.25,.3)),mid=(.95,.42,.4),hair=((.42,.25,.14),(.25,.13,.07)))
def poses(t,keys):
    """keys = [(time,pose name)]; springy blend"""
    P=POSE[keys[0][1]]; P=[list(P[0]),list(P[1])]
    for t0,n in keys[1:]:
        if t<=t0: break
        k=back((t-t0)/.42,1.4); q=POSE[n]; P=[[lerp(P[i][j],q[i][j],k) for j in(0,1)] for i in(0,1)]
    return P
def boy(c,x,y,k,t,arms,mouth=0.,look=(0,0),d=1,talk=0.,walk=None,look2=CAPC,shadow=.35,tilt=0.,hop=0.,helmet=False,float_=False,sh_dx=0.,eyes='auto',frown=False):
    """d=1 faces right. Arm index 0 = back/left on screen, 1 = right on screen."""
    c.save(); c.translate(x,y); c.scale(k,k)
    if shadow: 
        c.save(); c.translate(sh_dx,0); c.scale(1+abs(sh_dx)/140,.2); c.set_source(rad(0,0,30,0,0,150,(0,(0,0,0,shadow*1.5)),(.6,(0,0,0,shadow)),(1,(0,0,0,0)))); c.arc(0,0,150,0,7); c.fill(); c.restore()
    c.translate(0,-hop)
    br=math.sin(t*2.6); bob=3*br-6*talk*abs(math.sin(t*7)); hip=(0,-170+bob*.4); n=-350+bob; sw=2.2*math.sin(t*1.7)
    for s in(-1,1):
        if walk is not None:
            ph=walk+(0 if s>0 else math.pi); fx=52*math.sin(ph); fy=-6-34*max(0,math.cos(ph)); kn=(hip[0]+(fx*.5)+16*d*max(0,math.cos(ph)),(hip[1]+fy)/2)
        elif float_: fx=s*38+10*math.sin(t*1.6+s); fy=-14+10*math.sin(t*1.9+s*2); kn=(s*36,-90)
        else: fx=s*55; fy=-6; kn=(s*42,-85+bob*.3)
        line(c,[hip,kn,(fx,fy),(fx+(33*d if walk is not None else s*33),fy+2)],20,INK)
    c.translate(sw,0); g_=[]
    for i,s in((0,-1),(1,1)):
        ua,fa=arms[i]; S=(s*50,n+42); u=math.radians(ua+2.5*math.sin(t*2.1+i*1.7)+7*talk*math.sin(t*6.1+i)); f=math.radians(fa+4*math.sin(t*2.4+i)+14*talk*math.sin(t*6.1+i*2))
        E=(S[0]+s*72*math.sin(u),S[1]+72*math.cos(u)); Hn=(E[0]+s*92*math.sin(f),E[1]+92*math.cos(f)); g_.append((s,S,E,Hn,u)); line(c,[S,E,Hn],20,INK); disc(c,*Hn,18,INK)
    # shirt: torso and sleeves are outlined together and then filled together = one garment
    def torso(): c.new_path(); c.move_to(-46,n+6); c.line_to(46,n+6); c.curve_to(66,n+12,70,n+30,70,n+52); c.line_to(76,n+205); c.curve_to(30,n+213,-30,n+213,-76,n+205); c.line_to(-70,n+52); c.curve_to(-70,n+30,-66,n+12,-46,n+6); c.close_path()
    def sleeve(s,S,E,u):
        ux,uy=s*math.sin(u),math.cos(u); px,py=-uy,ux; L=60; a,b=25,31; B=(S[0]-ux*8,S[1]-uy*8); T=(S[0]+ux*L,S[1]+uy*L)
        c.new_path(); c.move_to(B[0]+px*a,B[1]+py*a); c.line_to(T[0]+px*b,T[1]+py*b); c.curve_to(T[0]+ux*7+px*12,T[1]+uy*7+py*12,T[0]+ux*7-px*12,T[1]+uy*7-py*12,T[0]-px*b,T[1]-py*b); c.line_to(B[0]-px*a,B[1]-py*a); c.arc(B[0],B[1],a,math.atan2(-py,-px),math.atan2(py,px)) if s>0 else c.arc_negative(B[0],B[1],a,math.atan2(-py,-px),math.atan2(py,px)); c.close_path()
    c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(22)
    for s,S,E,Hn,u in g_: sleeve(s,S,E,u); c.stroke()
    torso(); c.stroke()
    grad=lin(-100,n,100,n+205,(0,look2['shirt'][0]),(1,look2['shirt'][1]))
    for s,S,E,Hn,u in g_: sleeve(s,S,E,u); c.set_source(grad); c.fill()
    torso(); c.set_source(grad); c.fill()
    for s,S,E,Hn,u in g_:   # soft armpit fold + sleeve shade
        r=cl((math.degrees(u)-30)/90); c.set_line_cap(1); c.set_source_rgba(.02,.25,.3,.38); c.set_line_width(5); x0=s*(66-10*r); c.move_to(x0,n+66-14*r); c.curve_to(x0-s*4,n+80,x0-s*8,n+92,x0-s*6,n+106-20*r); c.stroke()
    c.save(); torso(); c.clip(); c.set_source(rad(0,n-30,60,0,n-30,125,(0,(0,.15,.2,.5)),(1,(0,.15,.2,0)))); c.paint(); c.restore()   # head shadow on the shirt
    # head
    c.translate(0,n); c.rotate(math.radians(tilt+1.6*math.sin(t*1.9)+3.5*talk*math.sin(t*4.3))); hy=-105; lx,ly=look; fx=lx*24; fy=ly*16
    if look2['hair']:
        c.set_source(lin(0,-240,0,40,(0,look2['hair'][0]),(1,look2['hair'][1])))
        c.new_path(); c.arc(0,hy-12,138,math.pi*.93,math.pi*2.07); c.curve_to(150,hy+90,120,hy+130,92,hy+122); c.line_to(-92,hy+122); c.curve_to(-120,hy+130,-150,hy+90,-136,hy+20); c.close_path(); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    disc(c,0,hy,125,(1,.98,.95),13)
    c.save(); c.new_path(); c.arc(0,hy,119,0,7); c.clip(); c.set_source(rad(-45,hy-50,10,0,hy,130,(0,(1,1,1,0)),(.7,(.55,.6,.8,0)),(1,(.35,.4,.7,.38)))); c.paint(); c.set_source(rad(60,hy+70,5,60,hy+70,90,(0,(1,.8,.6,.22)),(1,(1,.8,.6,0)))); c.paint()
    if not look2['hair']: c.set_source(lin(0,hy-52,0,hy-14,(0,(.25,.2,.35,.35)),(1,(.25,.2,.35,0)))); c.paint()     # cap shadow on the face
    c.restore()
    blink=(t*1.0+x*.013)%3.1<.13 if eyes=='auto' else eyes=='shut'
    for s in(-1,1):
        ex,ey=s*44+fx,hy+fy
        if blink or (eyes=='one' and s<0): line(c,[(ex-13,ey),(ex+13,ey)],9,INK)
        else: disc(c,ex,ey,14.5,INK); disc(c,ex+4+lx*2,ey-5,4.6,(1,1,1))
        if eyes=='tired' and not blink: c.new_path(); c.rectangle(ex-21,ey-22,42,22); c.set_source_rgb(.95,.90,.90); c.fill(); line(c,[(ex-19,ey-1),(ex+19,ey-1)],7,INK); line(c,[(ex-13,ey+25),(ex+11,ey+26)],5,(.70,.62,.78))
        disc(c,s*78+fx*.7,hy+36+fy*.7,18,(1,.55,.55,.55))
    mx,my=fx,hy+50+fy
    if mouth<.12 and frown: c.new_path(); c.arc(mx,my+44,40,1.28*math.pi,1.72*math.pi); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    elif mouth<.12: c.new_path(); c.arc(mx,my-24,42,.25*math.pi,.75*math.pi); c.set_line_cap(1); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    else:
        mw=22+10*mouth; mh=12+36*mouth; c.new_path(); c.move_to(mx-mw,my); c.curve_to(mx-mw*.5,my-6,mx+mw*.5,my-6,mx+mw,my); c.curve_to(mx+mw,my+mh,mx-mw,my+mh,mx-mw,my); c.close_path(); p=c.copy_path(); c.set_source_rgb(.32,.05,.07); c.fill_preserve()
        c.save(); c.clip(); disc(c,mx,my+mh*.95,mw*.72,(.95,.42,.45)); c.restore(); c.new_path(); c.append_path(p); c.set_line_join(1); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if look2['hair']:
        c.new_path(); c.move_to(-118,hy-22); c.curve_to(-70,hy-40,-30,hy-70,10,hy-100); c.curve_to(50,hy-62,90,hy-40,118,hy-22); c.curve_to(108,hy-160,-108,hy-160,-118,hy-22); c.close_path(); c.set_source(lin(0,hy-140,0,hy-20,(0,look2['hair'][0]),(1,look2['hair'][1]))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(9); c.stroke()
        for s in(-1,1): disc(c,s*118,hy-92,17,(1,.8,.25),7)
    else:
        c.new_path(); c.arc(0,hy-52,100,math.pi,2*math.pi); c.close_path(); c.set_source(lin(-90,hy-150,90,hy-52,(0,(1,.92,.3)),(1,(.9,.6,.02)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
        c.set_source_rgba(1,1,1,.35); c.set_line_width(9); c.set_line_cap(1); c.new_path(); c.arc(-6,hy-56,76,math.pi*1.12,math.pi*1.38); c.stroke(); disc(c,0,hy-152,9,(1,.85,.2),6)
        b=d*(1 if abs(lx)<2 else 1); line(c,[(b*40,hy-55),(b*165,hy-48)],34,INK); line(c,[(b*40,hy-55),(b*165,hy-48)],18,(1,.8,.08)); line(c,[(b*50,hy-58),(b*158,hy-52)],5,(1,.95,.55))
    if helmet:
        c.new_path(); c.arc(0,hy-14,192,0,7); c.set_source(rad(-60,hy-90,20,0,hy-14,192,(0,(1,1,1,.05)),(.8,(.6,.85,1,.07)),(1,(.75,.92,1,.42)))); c.fill_preserve(); c.set_source_rgba(.85,.95,1,.85); c.set_line_width(6); c.stroke()
        c.set_source_rgba(1,1,1,.75); c.set_line_width(12); c.arc(0,hy-14,164,math.pi*1.12,math.pi*1.32); c.stroke()
    c.restore()
# ---------- Pip ----------
def pip(c,x,y,k,t,mouth=0.,look=(0,0),talk=0.,shadow=None,flap=1.,rot=0.,helmet=False,eyes='auto'):
    fy=14*math.sin(t*3.2)*flap; 
    if shadow is not None:
        c.save(); c.translate(x,shadow); s=k*(1-fy/90); c.scale(s,s*.2); c.set_source(rad(0,0,10,0,0,90,(0,(0,0,0,.4)),(1,(0,0,0,0)))); c.arc(0,0,90,0,7); c.fill(); c.restore()
    c.save(); c.translate(x,y+fy-8*talk*abs(math.sin(t*7))); sq=1+.03*math.sin(t*6.4)+.04*talk*math.sin(t*14); c.scale(k/sq,k*sq); c.rotate(math.radians(rot+4*math.sin(t*2.3)+5*talk*math.sin(t*5)))
    for s in(-1,1):
        a=s*(.25+.62*math.sin(t*(13+8*talk))*flap); c.save(); c.translate(s*58,4); c.rotate(-a if s>0 else -a); c.translate(s*32,0); c.scale(1,.5); c.new_path(); c.arc(0,0,48,0,7); c.restore(); c.set_source(lin(0,-40,0,40,(0,(.35,.62,1)),(1,(.12,.33,.78)))); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    line(c,[(0,-70),(6*math.sin(t*5),-98)],7,INK); disc(c,6*math.sin(t*5),-102,9,(1,.4,.5),5)
    disc(c,0,0,72,(.35,.62,1),9); c.save(); c.new_path(); c.arc(0,0,67,0,7); c.clip(); c.set_source(rad(-22,-28,6,0,0,74,(0,(.72,.88,1,.75)),(.5,(.4,.66,1,.0)),(1,(.05,.15,.55,.5)))); c.paint(); c.restore()
    c.save(); c.new_path(); c.arc(0,0,67,0,7); c.clip(); c.new_path(); c.arc(0,24,47,0,7); c.set_source(lin(0,-20,0,72,(0,(.86,.94,1)),(1,(.6,.76,.96)))); c.fill(); c.restore()
    lx,ly=look; blink=(t+1.3)%2.7<.12 if eyes=='auto' else eyes=='shut'
    for s in(-1,1):
        if blink or (eyes=='one' and s<0): line(c,[(s*26+lx*6-12,-14),(s*26+lx*6+12,-14)],7,INK)
        else: disc(c,s*26+lx*6,-14+ly*3,16,(1,1,1),6); disc(c,s*26+lx*12,-13+ly*8,7.5,INK); disc(c,s*26+lx*12+2.5,-16+ly*8,2.6,(1,1,1))
    bx=lx*8; o=16*mouth; c.set_line_join(1)
    if o>1.5: c.new_path(); c.move_to(bx-13,14); c.line_to(bx+13,14); c.line_to(bx,20+o*1.25); c.close_path(); c.set_source_rgb(.75,.2,.12); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.new_path(); c.move_to(bx-17,10-o*.25); c.line_to(bx+17,10-o*.25); c.line_to(bx,29-o*.2); c.close_path(); c.set_source_rgb(1,.62,.1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    if helmet:
        c.new_path(); c.arc(0,-14,118,0,7); c.set_source(rad(-40,-60,10,0,-14,118,(0,(1,1,1,.04)),(.8,(.6,.85,1,.06)),(1,(.75,.92,1,.4)))); c.fill_preserve(); c.set_source_rgba(.85,.95,1,.85); c.set_line_width(5); c.stroke()
    c.restore()
# ---------- globe ----------
TEX=cv2.imread(A+'earth.jpg'); CITY=cv2.imread(A+'city.png',0); TH,TW=TEX.shape[:2]; _grid={}
def globe(lon0,view,sun=(-.94,0,.34),N=640,night=.17,city=1.,atm=0):
    """returns premultiplied BGRA NxN (radius .47N), lit from sun (world axes: x right, y north, z to the viewer meridian)"""
    if N not in _grid:
        r=.47*N; yy,xx=np.mgrid[0:N,0:N].astype(np.float32); x=(xx-N/2+.5)/r; y=-(yy-N/2+.5)/r; d2=x*x+y*y; z=np.sqrt(np.clip(1-d2,0,1)); d=np.sqrt(d2); a=np.clip((1-d)*r+.5,0,1); _grid[N]=(x,y,z,a,d)
    x,y,z,a,d=_grid[N]; v=math.radians(view); cv,sv=math.cos(v),math.sin(v); yw=y*cv+z*sv; zw=-y*sv+z*cv
    mx=(np.degrees(np.arctan2(x,zw))+lon0)*(TW/360)+TW/2; mx=np.mod(mx,TW).astype(np.float32); my=((90-np.degrees(np.arcsin(np.clip(yw,-1,1))))*(TH/180)).astype(np.float32)
    col=cv2.remap(TEX,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32)
    ns=x*sun[0]+yw*sun[1]+zw*sun[2]; k=np.clip((ns+.10)/.30,0,1); k=k*k*(3-2*k); dif=k*(.72+.36*np.clip(ns,0,1))
    warm=np.clip(1-np.abs(ns-.06)/.13,0,1)*.5
    f=col*dif[...,None]+col*(1-k)[...,None]*np.array([night*2.3,night*1.45,night],np.float32)+np.array([20,75,165],np.float32)*(warm*k)[...,None]
    if city: ci=cv2.remap(CITY,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP).astype(np.float32)*((1-k)*city); f+=ci[...,None]*np.array([.38,.78,1.],np.float32)
    f*=(.62+.38*np.clip(z*2.2,0,1))[...,None]                               # limb darkening = volume
    sp=np.clip(1-np.hypot(x+.42,y-.42)/.34,0,1)**2*70*k; f+=sp[...,None]      # soft highlight
    if atm: f+=(np.clip((d-.80)/.2,0,1)**2*(.25+.75*k)*150)[...,None]*np.array([1.,.75,.4],np.float32)
    o=np.dstack([np.clip(f,0,255),np.full_like(a,255)])*a[...,None]; return o.astype(np.uint8)
def place_globe(f,g,x,y,R,ink=0):
    N=g.shape[0]; s=R/(.47*N); M=np.float32([[s,0,x-s*(N/2-.5)],[0,s,y-s*(N/2-.5)]])
    if ink: cv2.circle(f,(int(x*16),int(y*16)),int((R+ink)*16),(18,13,13),-1,cv2.LINE_AA,4)
    if s<.6: g=cv2.resize(g,(N//2,N//2),interpolation=cv2.INTER_AREA); n=N//2; s=R/(.47*n); M=np.float32([[s,0,x-s*(n/2-.5)],[0,s,y-s*(n/2-.5)]])
    return over(f,cv2.warpAffine(g,M,(W,H),flags=cv2.INTER_LINEAR))
def on_globe(lat,h,view,R,alt=1.):
    """screen offset, depth and lat/hour-angle normal for a point h degrees east of the viewer meridian"""
    la,h,v=map(math.radians,(lat,h,view)); wx,wy,wz=math.cos(la)*math.sin(h),math.sin(la),math.cos(la)*math.cos(h); y=wy*math.cos(v)-wz*math.sin(v); z=wy*math.sin(v)+wz*math.cos(v); return wx*R*alt,-y*R*alt,z,(wx,wy,wz)
# ---------- grade ----------
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); _r=np.hypot((xx-W/2)/(W*.62),(yy-H/2)/(H*.72)); VIG=cv2.merge([(255*(1-.42*np.clip((_r-.45)/.75,0,1)**1.8)).astype(np.uint8)]*3)
_rn=np.random.default_rng(1); GR=[cv2.merge([np.clip(_rn.normal(6,2.6,(H,W)),0,14).astype(np.uint8)]*3) for _ in range(5)]; SIX=np.full((H,W,3),6,np.uint8)
def grade(f,i,bloom=.32):
    s=cv2.resize(f,(W//4,H//4),interpolation=cv2.INTER_AREA); s=cv2.subtract(s,(120,120,120,0)); s=cv2.GaussianBlur(s,(0,0),11); f=cv2.add(f,cv2.multiply(cv2.resize(s,(W,H)),bloom*2))
    f=cv2.multiply(f,VIG,scale=1/255); return cv2.subtract(cv2.add(f,GR[i%5]),SIX)
