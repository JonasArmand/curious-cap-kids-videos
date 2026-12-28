"""Shot helpers for every new video (long, and shorts with CCK_V=1 set first). `from shots import *`, then load(...), @shot(time) def name(t,i,a,b), run(SFX,bright=(...)).
`python3 toon/<x>.py auto /tmp/a.jpg` = one contact sheet with every shot (two pictures of long shots), time written on each."""
import os,sys,random; import ep; from ep import *; import props,sets; from props import *; from props_body import st
os.environ['CCK_V']='1' if V else '0'   # props_body pulls in short_common, which would turn the render processes of a long video vertical
GOLD=(1,.86,.25); WHT=(1,1,1); R0=((0,'rest'),); INF=1e9; SH=[]
SFXN=lambda name,li,w,o=-.05,g=.28,n=0:(name,W_(li,w,n)+o,g)
def mix3(a,b,k): return tuple(lerp(x,y,k) for x,y in zip(a[:3],b[:3]))
def load(name,L,**k): ep.load(name,L,**k); return ep.S,ep.E,ep.TOTAL
def C(c,t,i,x,y,k,keys=R0,look=(0,0),**kw): mo,ta=moth(i,t,'cap'); boy(c,x,y,k,t,poses(t,keys),kw.pop('mouth',mo),look,talk=kw.pop('talk',ta*.6),**kw)
def P(c,t,i,x,y,k,look=(0,0),**kw): mo,ta=moth(i,t,'pip'); pip(c,x,y,k,t,kw.pop('mouth',mo),look,kw.pop('talk',ta),**kw)
def labs(f,*q): c=LA.clear(); [label(c,s,x,y,z,col,t,t0,t1) for t,s,x,y,z,col,t0,t1 in q]; return over(f,LA.arr())
def shot(t0):
    def w(fn): SH.append((t0,fn)); return fn
    return w
def oval(c,x,y,rx,ry,col,out=0): c.save(); c.translate(x,y); c.scale(rx,ry); c.new_path(); c.arc(0,0,1,0,7); c.restore(); (c.set_source_rgba(*(col if len(col)==4 else tuple(col)+(1,))) if isinstance(col,tuple) else c.set_source(col)); c.fill_preserve() if out else c.fill(); st(c,out) if out else None
def shade(c,x,y,rx,a=.35): c.save(); c.translate(x,y); c.scale(1,.2); c.set_source(rad(0,0,rx*.2,0,0,rx,(0,(0,0,0,a)),(1,(0,0,0,0)))); c.arc(0,0,rx,0,7); c.fill(); c.restore()
def poly(c,pts,col,out=0):
    c.new_path(); [c.line_to(*p) for p in pts]; c.close_path(); c.set_source_rgba(*(col if len(col)==4 else tuple(col)+(1,))) if isinstance(col,tuple) else c.set_source(col); c.set_line_join(1); c.fill_preserve() if out else c.fill(); st(c,out) if out else None
def blurred(f,s=5): return cv2.resize(cv2.GaussianBlur(cv2.resize(f,(W//2,H//2)),(0,0),s),(W,H))
def run(SFX,bright=()):
    SH.sort(key=lambda q:q[0]); CUTS=[]; br=[]
    for k,(a,f) in enumerate(SH):
        b=SH[k+1][0] if k+1<len(SH) else ep.TOTAL
        def w(t,i,f=f,a=a,b=b): return f(t,i,a,b)
        CUTS.append((a,w)); br.append(w) if f.__name__ in bright else None
    v=sys.argv[1:]
    if v and v[0]=='auto':
        T=[]
        for k,(a,f) in enumerate(SH): b=SH[k+1][0] if k+1<len(SH) else ep.TOTAL-.8; T+=[a+(b-a)*q for q in((.3,.88) if b-a>4.2 else (.72,))]
        if len(v)>2: T=[float(q) for q in v[2:]]
        sys.argv[1:]=['sheet',v[1]]+[f'{q:.2f}' for q in T]; ep.main(CUTS,SFX,bright=tuple(br)); m=cv2.imread(v[1]); w2,h2=W//2,H//2
        tl=[m[:,q*w2:(q+1)*w2] for q in range(len(T))] if V else [m[q//2*h2:(q//2+1)*h2,q%2*w2:(q%2+1)*w2] for q in range(len(T))]; n=6 if V else 5; o=[]
        for q,x in zip(T,tl): x=cv2.resize(x,(324,576) if V else (384,216),interpolation=cv2.INTER_AREA); cv2.putText(x,f'{q:.1f}',(5,16),0,.5,(0,0,0),3); cv2.putText(x,f'{q:.1f}',(5,16),0,.5,(255,255,255),1); o.append(x)
        while len(o)%n: o.append(o[0]*0)
        cv2.imwrite(v[1],np.vstack([np.hstack(o[q:q+n]) for q in range(0,len(o),n)]),[1,90]); print('total',round(ep.TOTAL,1),'shots',len(SH)); return
    ep.main(CUTS,SFX,bright=tuple(br))
