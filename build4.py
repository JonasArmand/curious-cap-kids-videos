"""Style v4: any length, landscape or portrait, several speakers, continuous narration.
build4.build(name, scene, lines, bgs, voices, cam=None, sfx=[], bgdir='backgrounds')
 lines = [(speaker, text), ...]  (one scene per line)   bgs = ['file.jpg' or 'file.jpg|flip', ...] per line
 voices = {'cap':('am_michael',1.0,(1,.84,.1)), 'pip':('af_heart',1.05,(1,.45,.7))}
 scene(i,p,t,speaking)  draws foreground of scene i; p = progress 0..1 in the scene, t = global seconds, speaking = speaker name
 sfx = [(scene_index, seconds_into_scene, 'pop'|'ding')]"""
import kit, math, numpy as np, soundfile as sf, cv2, cairocffi as cairo, subprocess, os, sys
from kit import W,H,R,surf,c,ease,draw
from build2 import music,whoosh,ding,pop,place
FPS=30; SR=R
def speak4(lines,voices,wav,lead=.6,gap=.65,tail=2.6,extra={}):   # extra = {line: more seconds of silence after it}
    k=kit._tts(); a=[]
    for sp,t in lines:
        v,spd,_=voices[sp]; a.append(kit.trim(k.create(t,voice=v,speed=spd,lang='en-us')[0]))
    TOTAL=lead+sum(len(x)/R for x in a)+gap*(len(a)-1)+sum(extra.values())+tail
    voice=np.zeros(int(R*TOTAL)+R,np.float32); starts=[]; cp=[]; pos=lead
    for ln,((sp,t),x) in enumerate(zip(lines,a)):
        col=voices[sp][2]; dur=len(x)/R; starts.append(pos); voice[int(pos*R):int(pos*R)+len(x)]+=x
        words=t.split(); groups=[words[i:i+3] for i in range(0,len(words),3)]
        if len(groups)>1 and len(groups[-1])==1: l=groups.pop(); groups[-1]+=l
        wl=[len(w)+1 for w in words]; acc=0; j=0; real=dur-.05
        for gr in groups:
            for hi,w in enumerate(gr):
                st=pos+real*acc/sum(wl); acc+=wl[j]; j+=1
                cp.append((st,pos+real*acc/sum(wl),[q.strip(',.!?').upper() for q in gr],hi,col))
        pos+=dur+gap+extra.get(ln,0)
    voice=voice[:int(TOTAL*R)]; sf.write(wav,voice,R); return voice,starts,[s+len(x)/R for s,x in zip(starts,a)],cp,TOTAL
def make_grade():
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    v=1-.34*np.clip(((xx-W/2)/(W*.62))**2+((yy-H*.5)/(H*.66))**2-.12,0,1.4); vig=np.dstack([v]*3)
    rays=np.zeros((H,W,3),np.float32)
    for k in range(6):
        x0=W*(.05+k*.19); m=np.clip(1-np.abs((xx-x0)-yy*.55)/(W*.045),0,1)**2; rays+=m[...,None]*np.array([.55,.7,1.0],np.float32)*10
    rays=np.roll(rays,0,1); gr=[np.random.default_rng(k).normal(0,4.5,(H,W,1)).astype(np.float32) for k in range(6)]
    return vig,rays,gr
def grade(img,t,G):
    vig,rays,gr=G; f=img.astype(np.float32)
    sm=cv2.resize(img,(W//4,H//4),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(sm,(0,0),9).astype(np.float32); b=cv2.resize(np.clip(b-110,0,255),(W,H))
    f=f+.55*b+np.roll(rays,int(t*20)%W,1)*(.6+.4*math.sin(t*.7))
    f=f*vig*np.array([1.0,.99,.96],np.float32)+gr[int(t*24)%6]
    return np.clip(f,0,255).astype(np.uint8)
def title_card(t,parts,lead):
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.restore()
    k=lambda a,b:ease((t-a)/b)
    c.select_font_face('DejaVu Sans',0,cairo.FONT_WEIGHT_BOLD); c.set_font_size(34); lab=parts[0]; w=c.text_extents(lab)[4]
    c.set_source_rgba(.35,.6,1,k(.1,.5)); c.move_to(W/2-w/2-len(lab)*4,H/2-130); 
    for ch in lab: c.show_text(ch); c.rel_move_to(8,0)
    x=W/2; 
    a_t,b_t=parts[1],parts[2]; c.select_font_face('DejaVu Serif',0,0); c.set_font_size(120); w1=c.text_extents(a_t+' ')[4]
    c.select_font_face('DejaVu Serif',1,0); c.set_font_size(120); w2=c.text_extents(b_t)[4]
    x0=W/2-(w1+w2)/2; y=H/2+20
    c.select_font_face('DejaVu Serif',0,0); c.set_font_size(120); c.move_to(x0,y+(1-k(.3,.6))*30); c.set_source_rgba(1,1,1,k(.3,.6)); c.show_text(a_t)
    c.select_font_face('DejaVu Serif',1,0); c.set_font_size(120); c.move_to(x0+w1,y+(1-k(.9,.6))*30); c.set_source_rgba(1,.62,.2,k(.9,.6)); c.show_text(b_t)
def build(name,scene,lines,bgs,voices,cam=None,sfx=(),bgdir='backgrounds',title=None):
    LEAD=3.6 if title else .6
    kit.cache.clear(); voice,starts,ends,kit.caps,TOTAL=speak4(lines,voices,name+'.wav',lead=LEAD); n=len(lines); GR=make_grade()
    bnd=[0]+[s-.5 for s in starts[1:]]+[TOTAL]
    if title: bnd[0]=0; print('total',round(TOTAL,1),'s')
    mix=voice.astype(np.float64).copy(); mu=music(int(TOTAL)+1); mus=np.zeros_like(mix); m=min(mix.size,mu.size); mus[:m]=mu[:m]
    mus*=np.minimum(1,(TOTAL-np.arange(mix.size)/SR)/2.5).clip(0,1)
    vv=np.convolve(np.abs(mix),np.ones(int(.3*SR))/(.3*SR),'same'); duck=1-.6*np.clip(vv/.06,0,1)
    mix=mix+.15*mus*duck
    for i in range(1,n): place(mix,whoosh(.6),bnd[i]-.3,.22)
    for si,off,kind in sfx: place(mix,ding() if kind=='ding' else pop(),bnd[si]+off,.3)
    mix=mix/max(1,np.abs(mix).max()); sf.write(name+'.mix.wav',mix,SR)
    imgs=[]
    for b in bgs:
        f,_,fl=b.partition('|'); im=cv2.resize(cv2.imread(os.path.join(bgdir,f)),(W,H),interpolation=cv2.INTER_CUBIC)
        imgs.append(cv2.flip(im,1) if fl else im)
    cam=cam or [((1.05,1.18) if i%3==0 else (1.19,1.06) if i%3==1 else (1.08,1.15))+((.15+.7*(i%2))*(1 if i%2 else -1),) for i in range(n)]
    def layer(i,p,t):
        (z0,z1),pan=cam[i][:2],cam[i][2]; q=ease(p); z=z0+(z1-z0)*q
        tx=-(z-1)*W*(q*pan if pan>=0 else 1-q*(-pan))
        sw=math.sin(t*.9+i)*6; sv=math.cos(t*.7+i)*4
        img=cv2.warpAffine(imgs[i],np.float32([[z,0,tx+sw],[0,z,H*(1-z)*.55+sv]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        # parallax: nearer grass/ground strip moves faster than the sky
        zn=1+(z-1)*1.7; txn=tx*1.7+sw*1.6; yn=H*(1-zn)*.55+sv*1.4
        near=cv2.warpAffine(imgs[i],np.float32([[zn,0,txn],[0,zn,yn]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        ym=np.clip((np.arange(H,dtype=np.float32)/H-.66)/.12,0,1)[:,None,None]; img=(img*(1-ym)+near*ym).astype(np.uint8)
        c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.restore()
        scene(i,p,t,lines[i][0]); surf.flush(); b=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)
        zf=1+(z-1)*1.2; b=cv2.warpAffine(b,np.float32([[zf,0,tx*1.2+sw*1.2+W*(1-zf)*.5*0],[0,zf,H*(1-zf)*.8+sv*1.2]]),(W,H))
        return cv2.add(cv2.multiply(img,cv2.merge([255-b[...,3]]*3),scale=1/255),cv2.cvtColor(b,cv2.COLOR_BGRA2BGR))
    def frame(t):
        i=max(k for k in range(n) if t>=bnd[k]-1e-9); p=(t-bnd[i])/(bnd[i+1]-bnd[i]); img=layer(i,p,t); XF=.5
        if i<n-1 and t>bnd[i+1]-XF:
            a=ease((t-(bnd[i+1]-XF))/XF); img=cv2.addWeighted(img,1-a,layer(i+1,0,t),a,0)
        if title and t<LEAD:
            bg=np.zeros((H,W,3),np.uint8); bg[:]=(38,24,18); title_card(t,title,LEAD); surf.flush(); b=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)
            card=cv2.add(cv2.multiply(bg,cv2.merge([255-b[...,3]]*3),scale=1/255),cv2.cvtColor(b,cv2.COLOR_BGRA2BGR)); a=ease((t-(LEAD-.7))/.7)
            img=cv2.addWeighted(card,1-a,img,a,0) if a>0 else card
        img=grade(img,t,GR); draw(img,t); return img
    if '--still' in sys.argv:
        ts=[(bnd[i]*.35+bnd[i+1]*.65) for i in range(n)]
        base=ts
        if title: ts=[1.9]+ts[:3]+[ts[3],ts[6],ts[8],ts[13]]
        if os.environ.get('STILLS'): ts=[base[int(k)] for k in os.environ['STILLS'].split(',')]
        if title: tw,th=(480,270) if W>H else (270,480); cols=4
        fr=[cv2.resize(frame(t),(tw,th)) for t in ts]
        while len(fr)%cols: fr.append(np.zeros_like(fr[0]))
        cv2.imwrite('sheet4.png',np.vstack([np.hstack(fr[r:r+cols]) for r in range(0,len(fr),cols)])); print('bnd',[round(x,1) for x in bnd]); return
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',name+'.mix.wav','-af','loudnorm=I=-15:TP=-2,aresample=48000,apad','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{TOTAL:.2f}','-movflags','+faststart',name+'.tmp.mp4'],stdin=subprocess.PIPE)
    for f in range(int(TOTAL*FPS)): ff.stdin.write(frame(f/FPS).tobytes())
    ff.stdin.close()
    if ff.wait()==0: os.replace(name+'.tmp.mp4',name+'.mp4'); print('ok',name)
