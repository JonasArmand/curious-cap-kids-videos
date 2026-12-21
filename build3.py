"""Style v3: continuous narration (whole sentences, natural pauses), scene cuts follow the voice,
dissolve transitions, 30 fps, music + sfx. Use: build3.build(name, sc, texts, bg_files, cam, sky_scenes, sfx)
sfx = [(scene_index, seconds_into_scene, 'pop'|'ding'), ...]"""
import kit, random, math, re, numpy as np, soundfile as sf, cv2, cairocffi as cairo, subprocess, os, sys
from kit import W,H,R,surf,c,ease,draw
from build2 import music,whoosh,ding,pop,place
FPS=30; SR=R; TOTAL=30.0
def speak2(texts,wav,lead=.45,tail=1.6):
    k=kit._tts(); sp=1.0
    while True:
        a=[kit.trim(k.create(t,voice='am_michael',speed=sp,lang='en-us')[0]) for t in texts]
        d=[len(x)/R for x in a]; free=TOTAL-lead-tail-sum(d); gap=free/(len(a)-1)
        if gap>=.55 or sp>1.25: break
        sp+=.04
    gap=min(gap,1.0); print('speed',round(sp,2),'gap',round(gap,2))
    voice=np.zeros(int(R*TOTAL),np.float32); starts=[]; cp=[]; pos=lead
    for t,x,dur in zip(texts,a,d):
        starts.append(pos); voice[int(pos*R):int(pos*R)+len(x)]+=x
        words=t.split(); groups=[words[i:i+3] for i in range(0,len(words),3)]
        if len(groups)>1 and len(groups[-1])==1: l=groups.pop(); groups[-1]+=l
        wl=[len(w)+1 for w in words]; acc=0; j=0; real=dur-.05
        for gr in groups:
            for hi,w in enumerate(gr):
                st=pos+real*acc/sum(wl); acc+=wl[j]; j+=1
                cp.append((st,pos+real*acc/sum(wl),[q.strip(',.!?').upper() for q in gr],hi))
        pos+=dur+gap
    sf.write(wav,voice,R); return voice,starts,cp
def build(name,scene,texts,bgfiles,cam,sky_scenes,sfx):
    kit.cache.clear(); voice,starts,kit.caps=speak2(texts,name+'.wav')
    n=len(texts); bnd=[0]+[s-.45 for s in starts[1:]]+[TOTAL]
    mix=voice.astype(np.float64).copy(); mu=music(); mus=np.zeros_like(mix); mus[:mu.size]=mu
    vv=np.convolve(np.abs(mix),np.ones(int(.3*SR))/(.3*SR),'same'); duck=1-.6*np.clip(vv/.06,0,1)
    mix=mix+.15*mus*duck
    for i in range(1,n): place(mix,whoosh(.6),bnd[i]-.3,.25)
    for si,off,kind in sfx: place(mix,ding() if kind=='ding' else pop(),bnd[si]+off,.3)
    mix=mix/max(1,np.abs(mix).max()); sf.write(name+'.mix.wav',mix,SR)
    bgs=[cv2.resize(cv2.imread(os.path.join(kit.D,f)),(W,H),interpolation=cv2.INTER_CUBIC) for f in bgfiles]
    rr=random.Random(4); puffs=[[(rr.uniform(-110,110),rr.uniform(-25,25),rr.uniform(45,85)) for _ in range(7)] for _ in range(4)]
    def softcloud(x,y,s,pf,a=.9):
        for dx,dy,r in pf:
            g=cairo.RadialGradient(x+dx*s,y+dy*s,0,x+dx*s,y+dy*s,r*s); g.add_color_stop_rgba(0,1,1,1,a); g.add_color_stop_rgba(.65,1,1,1,a*.8); g.add_color_stop_rgba(1,1,1,1,0)
            c.set_source(g); c.new_path(); c.arc(x+dx*s,y+dy*s,r*s,0,7); c.fill()
    def layer(i,p,t):
        z0,z1,pan=cam[i]; q=ease(p); z=z0+(z1-z0)*q
        tx=-(z-1)*W*(q*pan if pan>=0 else 1-q*(-pan))
        img=cv2.warpAffine(bgs[i],np.float32([[z,0,tx],[0,z,H*(1-z)*.55]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.restore()
        if i in sky_scenes:
            for k,(y,s,sp) in enumerate(((560,1.1,28),(900,.8,18),(1250,.9,38),(420,.7,12))): softcloud(((k*340+t*sp)%1500)-200,y,s,puffs[k],.75)
        if i==1:
            for k in range(60):
                r=random.Random(k); a=.5+.5*math.sin(t*3+k); c.set_source_rgba(1,1,1,a); c.new_path(); c.arc(r.uniform(0,W),r.uniform(0,1500),2+2*a,0,7); c.fill()
        scene(i,p,t)
        if i==n-1 and p>.45:
            for k in range(9):
                a=ease((p-.45-k*.02)/.12); cx=140+k*100; cy=560+80*math.sin(k*1.7)+14*math.sin(t*4+k); sz=26*a*(.7+.3*math.sin(t*6+k))
                c.save(); c.translate(cx,cy); c.rotate(t*2+k); c.move_to(0,-sz)
                for m in range(1,10): rad=sz if m%2==0 else sz*.4; c.line_to(rad*math.sin(m*math.pi/5),-rad*math.cos(m*math.pi/5))
                c.close_path(); c.set_source_rgba(1,.86,.2,1); c.fill_preserve(); c.set_source_rgba(.05,.05,.07,1); c.set_line_width(4); c.stroke(); c.restore()
        surf.flush(); b=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)
        return cv2.add(cv2.multiply(img,cv2.merge([255-b[...,3]]*3),scale=1/255),cv2.cvtColor(b,cv2.COLOR_BGRA2BGR))
    def frame(t):
        i=max(k for k in range(n) if t>=bnd[k]-1e-9); p=(t-bnd[i])/(bnd[i+1]-bnd[i])
        img=layer(i,p,t); XF=.5
        if i<n-1 and t>bnd[i+1]-XF:
            a=ease((t-(bnd[i+1]-XF))/XF); img=cv2.addWeighted(img,1-a,layer(i+1,0,t),a,0)
        draw(img,t); return img
    if '--still' in sys.argv:
        ts=[(bnd[i]+bnd[i+1])/2 for i in range(n)]+[bnd[1]-.25]
        cv2.imwrite('sheet3.png',np.hstack([cv2.resize(frame(t),(300,533)) for t in ts])); print('bnd',[round(x,2) for x in bnd]); return
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',name+'.mix.wav','-af','loudnorm=I=-15:TP=-2,aresample=48000,apad','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t','30','-movflags','+faststart',name+'.tmp.mp4'],stdin=subprocess.PIPE)
    for f in range(int(TOTAL*FPS)): ff.stdin.write(frame(f/FPS).tobytes())
    ff.stdin.close()
    if ff.wait()==0: os.replace(name+'.tmp.mp4',name+'.mp4'); print('ok',name)
