"""Shared builder for Curious Cap Kids: 30 s, 1080x1920, stick figure + captions.
An episode file does: from kit import *; then build(name, scene, texts, imgs)."""
import os,sys,subprocess,re,math,numpy as np,soundfile as sf,cairocffi as cairo,cv2
from kokoro_onnx import Kokoro
M=os.environ.get('KOKORO_DIR','models'); D=os.environ.get('BG_DIR','backgrounds')
LAND=os.environ.get('CCK_LAND')=='1'
W,H=(1920,1080) if LAND else (1080,1920); R=24000
CAPY=30 if LAND else 230
SHADE=os.environ.get('CCK_SHADE')=='1'
cache={}
def caption(words,hi,col=(1,.84,.1)):
    key=(tuple(words),hi,col)
    if key in cache: return cache[key]
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,420); c=cairo.Context(surf)
    c.select_font_face('DejaVu Sans',0,cairo.FONT_WEIGHT_BOLD)
    for size in ((84,76,68,60) if LAND else (100,88,76,66)):
        c.set_font_size(size); wid=lambda s:c.text_extents(s)[4]
        lines=[[]]
        for i,w in enumerate(words):
            if lines[-1] and wid(' '.join([words[x] for x in lines[-1]]+[w]))>(W-140): lines.append([])
            lines[-1].append(i)
        if len(lines)<=2: break
    c.set_line_join(1)
    for li,l in enumerate(lines):
        x=(W-wid(' '.join(words[i] for i in l)))/2; y=130+li*int(size*1.28)
        for i in l:
            c.move_to(x,y); c.text_path(words[i]); c.set_source_rgb(.04,.05,.08); c.set_line_width(22); c.stroke_preserve()
            c.set_source_rgb(*(col if i==hi else (1,1,1))); c.fill()
            x+=wid(words[i]+' ')
    surf.flush()
    b=np.frombuffer(surf.get_data(),np.uint8).reshape(420,W,4).copy()
    cache[key]=(b[...,:3],255-b[...,3:4]); return cache[key]
def draw(f,t):
    for i,cp in enumerate(caps):
        s,e,w,hi=cp[:4]; col=cp[4] if len(cp)>4 else (1,.84,.1)
        nxt=caps[i+1][0] if i+1<len(caps) else 1e9
        if s<=t<min(nxt,e+.35):
            rgb,inv=caption(w,hi,col); roi=f[CAPY:CAPY+420]
            f[CAPY:CAPY+420]=cv2.add(cv2.multiply(roi,np.repeat(inv,3,2),scale=1/255),rgb)
            return

surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(surf)
ease=lambda t:(lambda t:t*t*(3-2*t))(max(0,min(1,t)))
INK=(.05,.05,.07)
def line(pts,w,col):
    c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(*col); c.set_line_width(w); c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.stroke()
def disc(x,y,r,col,out=10):
    c.arc(x,y,r,0,7); c.set_source_rgba(*col); c.fill_preserve()
    if out: c.set_source_rgba(*INK); c.set_line_width(out); c.stroke()
    else: c.new_path()
def figure(x,y,t,pose,look=0,wow=False):
    bob=6*math.sin(t*3)
    c.save(); c.translate(x,y); c.scale(1,.22); c.arc(0,0,130,0,7); c.set_source_rgba(0,0,0,.35); c.fill(); c.restore()
    hip=(x,y-170+bob*.4); neck=(x,y-350+bob)
    for s in(-1,1): line([hip,(x+s*42,y-85),(x+s*55,y-6),(x+s*88,y-4)],20,INK+(1,))
    sh=(x,neck[1]+40)
    arms={'wave':[[(-100,70),(-120,150)],[(105,-10),(150+28*math.sin(t*9),-105)]],
          'point':[[(-100,70),(-120,150)],[(110,-35),(205,-115)]],
          'open':[[(-120,30),(-205,-25)],[(120,30),(205,-25)]],
          'cheer':[[(-115,-30),(-150,-150+10*math.sin(t*7))],[(115,-30),(150,-150-10*math.sin(t*7))]]}[pose]
    for a in arms: line([sh]+[(sh[0]+dx,sh[1]+dy) for dx,dy in a],20,INK+(1,))
    for a in arms: disc(sh[0]+a[1][0],sh[1]+a[1][1],17,INK+(1,),0)
    # shirt
    c.new_path(); n=neck[1]
    for i,(dx,dy) in enumerate([(-55,8),(55,8),(108,68),(72,100),(60,82),(72,205),(-72,205),(-60,82),(-72,100),(-108,68)]):
        (c.line_to if i else c.move_to)(x+dx,n+dy)
    c.close_path()
    if SHADE:
        g=cairo.LinearGradient(x-100,n,x+100,n+205); g.add_color_stop_rgb(0,.25,.88,.86); g.add_color_stop_rgb(1,.03,.5,.56); c.set_source(g)
    else: c.set_source_rgb(.08,.72,.74)
    c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    hx,hy=x+look*8,neck[1]-105
    disc(hx,hy,125,(1,.98,.95,1),13)
    if SHADE:
        c.save(); c.new_path(); c.arc(hx,hy,121,0,7); c.clip(); g=cairo.RadialGradient(hx-45,hy-50,10,hx,hy,130); g.add_color_stop_rgba(0,1,1,1,.0); g.add_color_stop_rgba(.7,.55,.6,.8,.0); g.add_color_stop_rgba(1,.35,.4,.7,.38); c.set_source(g); c.paint()
        g=cairo.RadialGradient(hx+60,hy+70,5,hx+60,hy+70,90); g.add_color_stop_rgba(0,1,.8,.6,.22); g.add_color_stop_rgba(1,1,.8,.6,0); c.set_source(g); c.paint(); c.restore()
    blink=(t%2.7)<.12
    for s in(-1,1):
        ex,ey=hx+s*44+look*22,hy-2
        if blink: line([(ex-13,ey),(ex+13,ey)],9,INK+(1,))
        else: disc(ex,ey,14,INK+(1,),0); disc(ex+4,ey-5,4,(1,1,1,1),0)
        disc(hx+s*76+look*14,hy+34,17,(1,.55,.55,.55),0)
    if wow: disc(hx+look*22,hy+55,22,(.25,.04,.05,1),7)
    else:
        c.arc(hx+look*22,hy+25,42,.25*math.pi,.75*math.pi); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    # cap
    c.new_path(); c.arc(hx,hy-52,100,math.pi,2*math.pi); c.close_path()
    if SHADE:
        g=cairo.LinearGradient(hx-90,hy-150,hx+90,hy-52); g.add_color_stop_rgb(0,1,.92,.3); g.add_color_stop_rgb(1,.9,.6,.02); c.set_source(g)
    else: c.set_source_rgb(1,.8,.08)
    c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    d=1 if look>=0 else -1
    line([(hx+d*40,hy-55),(hx+d*165,hy-48)],34,INK+(1,)); line([(hx+d*40,hy-55),(hx+d*165,hy-48)],18,(1,.8,.08,1))
def dot(x,y,r,col,a=1):
    g=cairo.RadialGradient(x,y,0,x,y,r*2.4)
    g.add_color_stop_rgba(0,*col,a*.9); g.add_color_stop_rgba(.4,*col,a*.45); g.add_color_stop_rgba(1,*col,0)
    c.set_source(g); c.arc(x,y,r*2.4,0,7); c.fill(); disc(x,y,r,col+(a,),0)
def wave(a,b,amp,wl,col,phase,prog):
    dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
    pts=[]
    for i in range(0,int(L*prog),6):
        o=amp*math.sin(i/wl*2*math.pi-phase)*min(1,i/80)
        pts.append((a[0]+ux*i-uy*o,a[1]+uy*i+ux*o))
    if len(pts)>1: line(pts,20,(0,0,0,.35)); line(pts,11,col+(1,))
_k=None
def _tts():
    global _k
    if _k is None: _k=Kokoro(M+'/kokoro-v1.0.onnx',M+'/voices-v1.0.bin')
    return _k
def trim(s):
    i=np.where(np.abs(s)>.01)[0]; return s[max(0,i[0]-400):i[-1]+1200]
def speak(texts,wav):
    voice=np.zeros(R*30,np.float32); cp=[]
    for n,t in enumerate(texts):
        parts=re.findall(r'[^.?!,]+[.?!,]',t); sp=.95
        while True:
            a=[trim(_tts().create(p,voice='am_michael',speed=sp,lang='en-us')[0]) for p in parts]
            gaps=[int(R*(.08 if p[-1]==',' else .28)) for p in parts]
            total=sum(map(len,a))+sum(gaps[:-1])
            if total<=R*5.6: break
            sp+=.05
        print(n+1,round(total/R,2),'s speed',round(sp,2))
        pos=R*6*n+int(R*.2)
        for p,s,g in zip(parts,a,gaps):
            voice[pos:pos+len(s)]+=s
            words=p.split(); groups=[words[i:i+3] for i in range(0,len(words),3)]
            if len(groups)>1 and len(groups[-1])==1: last=groups.pop(); groups[-1]+=last
            wl=[len(w)+1 for w in words]; t0=pos/R; dur=(len(s)-1200)/R; acc=0; j=0
            for gr in groups:
                for hi,w in enumerate(gr):
                    st=t0+dur*acc/sum(wl); acc+=wl[j]; j+=1
                    cp.append((st,t0+dur*acc/sum(wl),[x.strip(',.').upper() for x in gr],hi))
            pos+=len(s)+g
    sf.write(wav,voice,R); return cp
def rain(t,a=1,x0=0,x1=W,top=680):
    for i in range(90):
        x=x0+((i*.7548)%1)*(x1-x0); y=top+((i*.618+t*.9)%1)*(1600-top)
        line([(x,y),(x-10,y+42)],7,(.8,.92,1,a*.9))
def salt(x,y,r=13,a=1):
    c.save(); c.translate(x,y); c.rotate(.7); c.rectangle(-r,-r,2*r,2*r); c.set_source_rgba(1,1,1,a); c.fill_preserve(); c.set_source_rgba(.1,.12,.2,a); c.set_line_width(4); c.stroke(); c.restore()
def cloud(x,y,s,a=1):
    L=((-110,20,80),(0,-30,120),(120,15,90),(10,40,100))
    for dx,dy,r in L:
        c.new_path(); c.arc(x+dx*s,y+dy*s,r*s+8,0,7); c.set_source_rgba(.1,.15,.3,a); c.fill()
    for dx,dy,r in L:
        c.new_path(); c.arc(x+dx*s,y+dy*s,r*s,0,7); c.set_source_rgba(.95,.97,1,a); c.fill()
def build(name,scene,texts,imgs):
    """texts: 5 narration lines (6 s each). imgs: 5 pairs (background file name in BG_DIR, zoom>=1).
    scene(i,p,t): draws scene i at progress p (0..1) and time t. --still writes a contact sheet only."""
    global caps
    cache.clear(); caps=speak(texts,name+'.wav')
    bgs=[cv2.resize(cv2.imread(os.path.join(D,f)),(W,H),interpolation=cv2.INTER_CUBIC) for f,_ in imgs]
    def frame(i,f,t):
        p=f/143; z=imgs[i][1]+.07*p
        # anchored bottom-left so the AI-generated label stays in the picture
        img=cv2.warpAffine(bgs[i],np.float32([[z,0,0],[0,z,H*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.restore()
        scene(i,p,t); surf.flush()
        b=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)
        img=cv2.add(cv2.multiply(img,cv2.merge([255-b[...,3]]*3),scale=1/255),cv2.cvtColor(b,cv2.COLOR_BGRA2BGR))
        draw(img,t); return img
    if '--still' in sys.argv:
        cv2.imwrite('sheet_'+name+'.png',np.hstack([cv2.resize(frame(i,95,(i*144+95)/24),(360,640)) for i in range(5)])); return
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',name+'.wav','-af','loudnorm=I=-15:TP=-2,aresample=48000,apad','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t','30','-movflags','+faststart',name+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(5):
        for f in range(144): ff.stdin.write(frame(i,f,(i*144+f)/24).tobytes())
    ff.stdin.close()
    if ff.wait()==0: os.replace(name+'.tmp.mp4',name+'.mp4'); print('ok',name)
