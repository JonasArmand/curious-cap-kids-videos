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
def speak4(lines,voices,wav,lead=.6,gap=.65,tail=2.6):
    k=kit._tts(); a=[]
    for sp,t in lines:
        v,spd,_=voices[sp]; a.append(kit.trim(k.create(t,voice=v,speed=spd,lang='en-us')[0]))
    TOTAL=lead+sum(len(x)/R for x in a)+gap*(len(a)-1)+tail
    voice=np.zeros(int(R*TOTAL)+R,np.float32); starts=[]; cp=[]; pos=lead
    for (sp,t),x in zip(lines,a):
        col=voices[sp][2]; dur=len(x)/R; starts.append(pos); voice[int(pos*R):int(pos*R)+len(x)]+=x
        words=t.split(); groups=[words[i:i+3] for i in range(0,len(words),3)]
        if len(groups)>1 and len(groups[-1])==1: l=groups.pop(); groups[-1]+=l
        wl=[len(w)+1 for w in words]; acc=0; j=0; real=dur-.05
        for gr in groups:
            for hi,w in enumerate(gr):
                st=pos+real*acc/sum(wl); acc+=wl[j]; j+=1
                cp.append((st,pos+real*acc/sum(wl),[q.strip(',.!?').upper() for q in gr],hi,col))
        pos+=dur+gap
    voice=voice[:int(TOTAL*R)]; sf.write(wav,voice,R); return voice,starts,[s+len(x)/R for s,x in zip(starts,a)],cp,TOTAL
def build(name,scene,lines,bgs,voices,cam=None,sfx=(),bgdir='backgrounds'):
    kit.cache.clear(); voice,starts,ends,kit.caps,TOTAL=speak4(lines,voices,name+'.wav'); n=len(lines)
    bnd=[0]+[s-.5 for s in starts[1:]]+[TOTAL]; print('total',round(TOTAL,1),'s')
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
    cam=cam or [(1.08+.04*(i%2),1.16-.04*(i%2),(.2+.6*(i%2))*(1 if i%3 else -1)) for i in range(n)]
    def layer(i,p,t):
        z0,z1,pan=cam[i]; q=ease(p); z=z0+(z1-z0)*q
        tx=-(z-1)*W*(q*pan if pan>=0 else 1-q*(-pan))
        img=cv2.warpAffine(imgs[i],np.float32([[z,0,tx],[0,z,H*(1-z)*.55]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.restore()
        scene(i,p,t,lines[i][0]); surf.flush(); b=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)
        return cv2.add(cv2.multiply(img,cv2.merge([255-b[...,3]]*3),scale=1/255),cv2.cvtColor(b,cv2.COLOR_BGRA2BGR))
    def frame(t):
        i=max(k for k in range(n) if t>=bnd[k]-1e-9); p=(t-bnd[i])/(bnd[i+1]-bnd[i]); img=layer(i,p,t); XF=.5
        if i<n-1 and t>bnd[i+1]-XF:
            a=ease((t-(bnd[i+1]-XF))/XF); img=cv2.addWeighted(img,1-a,layer(i+1,0,t),a,0)
        draw(img,t); return img
    if '--still' in sys.argv:
        ts=[(bnd[i]*.35+bnd[i+1]*.65) for i in range(n)]; tw,th=(480,270) if W>H else (270,480); cols=4
        fr=[cv2.resize(frame(t),(tw,th)) for t in ts]
        while len(fr)%cols: fr.append(np.zeros_like(fr[0]))
        cv2.imwrite('sheet4.png',np.vstack([np.hstack(fr[r:r+cols]) for r in range(0,len(fr),cols)])); print('bnd',[round(x,1) for x in bnd]); return
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',name+'.mix.wav','-af','loudnorm=I=-15:TP=-2,aresample=48000,apad','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',f'{TOTAL:.2f}','-movflags','+faststart',name+'.tmp.mp4'],stdin=subprocess.PIPE)
    for f in range(int(TOTAL*FPS)): ff.stdin.write(frame(f/FPS).tobytes())
    ff.stdin.close()
    if ff.wait()==0: os.replace(name+'.tmp.mp4',name+'.mp4'); print('ok',name)
