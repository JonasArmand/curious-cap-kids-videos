import kit, random, math, numpy as np, soundfile as sf, cv2, cairocffi as cairo, subprocess, os, sys
from kit import W,H,R,surf,c,ease,speak,draw
SR=R
def music(n=30):
    t=np.arange(int(n*SR))/SR; out=np.zeros_like(t); bpm=104; beat=60/bpm
    chords=[(130.8,164.8,196.0),(98.0,123.5,146.8),(110.0,130.8,164.8),(87.3,110.0,130.8)]
    for k in range(int(n/beat)+1):
        t0=k*beat; ch=chords[(k//4)%4]; f=ch[k%3]*2
        m=(t>=t0)&(t<t0+beat*1.6); tt=t[m]-t0
        out[m]+=.5*np.sin(2*np.pi*f*tt)*np.exp(-tt*5)+.15*np.sin(4*np.pi*f*tt)*np.exp(-tt*7)
        if k%4==0:
            m=(t>=t0)&(t<t0+beat*4); tt=t[m]-t0; out[m]+=.32*np.sin(2*np.pi*ch[0]*tt)*(.6+.4*np.exp(-tt*1.5))
        if k%2==1:
            m=(t>=t0)&(t<t0+.08); tt=t[m]-t0; out[m]+=.06*np.random.default_rng(k).normal(size=m.sum())*np.exp(-tt*60)
    out*=np.minimum(1,t/1.0)*np.minimum(1,(n-t)/2.0); return out/np.abs(out).max()
def whoosh(d=.55):
    t=np.arange(int(d*SR))/SR; x=np.random.default_rng(1).normal(size=t.size)
    k=np.sin(np.pi*t/d)**2; y=np.zeros_like(x); a=.02
    for i in range(1,x.size):
        a=.02+.45*k[i]; y[i]=y[i-1]+a*(x[i]-y[i-1])
    return y/np.abs(y).max()*k
def ding(f=1318.5,d=.9):
    t=np.arange(int(d*SR))/SR; return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.01*t))*np.exp(-t*4)*.5
def pop(d=.12):
    t=np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(500+900*t/d)*t)*np.exp(-t*40)
def place(buf,x,at,g):
    i=int(at*SR); j=min(buf.size,i+x.size); buf[i:j]+=g*x[:j-i]
def build(name,scene,texts,imgs,cam,sky_scenes,sfx):
    kit.cache.clear(); kit.caps=speak(texts,name+'.wav')
    voice,_=sf.read(name+'.wav'); voice=voice if voice.ndim==1 else voice[:,0]
    mix=np.zeros(int(30*SR)); mix[:min(mix.size,voice.size)]=voice[:mix.size]
    mu=music(); mus=np.zeros_like(mix); mus[:mu.size]=mu; 
    vv=np.convolve(np.abs(mix),np.ones(int(.25*SR))/(.25*SR),'same'); duck=1-.55*np.clip(vv/.08,0,1)
    mix=mix*1.0+.16*mus*duck
    for i in range(1,5): place(mix,whoosh(),i*6-.18,.28)
    for at,kind in sfx: place(mix,ding() if kind=='ding' else pop(),at,.3)
    mix=mix/max(1,np.abs(mix).max()); sf.write(name+'.mix.wav',mix,SR)
    bgs=[cv2.resize(cv2.imread(os.path.join(kit.D,f)),(W,H),interpolation=cv2.INTER_CUBIC) for f,_ in imgs]
    rr=random.Random(4); puffs=[[(rr.uniform(-110,110),rr.uniform(-25,25),rr.uniform(45,85)) for _ in range(7)] for _ in range(4)]
    def softcloud(x,y,s,pf,a=.9):
        for dx,dy,r in pf:
            g=cairo.RadialGradient(x+dx*s,y+dy*s,0,x+dx*s,y+dy*s,r*s); g.add_color_stop_rgba(0,1,1,1,a); g.add_color_stop_rgba(.65,1,1,1,a*.8); g.add_color_stop_rgba(1,1,1,1,0)
            c.set_source(g); c.new_path(); c.arc(x+dx*s,y+dy*s,r*s,0,7); c.fill()
    def frame(i,f,t):
        p=f/143; z0,z1,pan=cam[i]; z=z0+(z1-z0)*ease(p); tx=-(z-1)*W*(pan if pan>=0 else 1+pan)*(1 if pan>=0 else 1)
        if pan<0: tx=-(z-1)*W*(1-p*(-pan)) 
        else: tx=-(z-1)*W*(p*pan)
        img=cv2.warpAffine(bgs[i],np.float32([[z,0,tx],[0,z,H*(1-z)*.55]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.restore()
        if i in sky_scenes:
            for n,(y,s,sp) in enumerate(((560,1.1,28),(900,.8,18),(1250,.9,38),(420,.7,12))):
                softcloud(((n*340+t*sp)%1500)-200,y,s,puffs[n],.75)
        if i==1:
            for n in range(60):
                r=random.Random(n); x=r.uniform(0,W); y=r.uniform(0,1500); a=.5+.5*math.sin(t*3+n); c.set_source_rgba(1,1,1,a); c.new_path(); c.arc(x,y,2+2*a,0,7); c.fill()
        scene(i,p,t)
        if i==4 and p>.35:
            for n in range(9):
                a=ease((p-.35-n*.02)/.15); cx=140+n*100; cy=560+80*math.sin(n*1.7)+14*math.sin(t*4+n); sz=26*a*(.7+.3*math.sin(t*6+n))
                c.save(); c.translate(cx,cy); c.rotate(t*2+n); c.move_to(0,-sz)
                for k in range(1,10): rad=sz if k%2==0 else sz*.4; c.line_to(rad*math.sin(k*math.pi/5),-rad*math.cos(k*math.pi/5))
                c.close_path(); c.set_source_rgba(1,.86,.2,1); c.fill_preserve(); c.set_source_rgba(.05,.05,.07,1); c.set_line_width(4); c.stroke(); c.restore()
        surf.flush(); b=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)
        img=cv2.add(cv2.multiply(img,cv2.merge([255-b[...,3]]*3),scale=1/255),cv2.cvtColor(b,cv2.COLOR_BGRA2BGR))
        draw(img,t)
        if i>0 and f<7: img=cv2.addWeighted(img,1-(1-f/7)*.85,np.full_like(img,255),(1-f/7)*.85,0)
        return img
    if '--still' in sys.argv:
        cv2.imwrite('sheet2.png',np.hstack([cv2.resize(frame(i,95,(i*144+95)/24),(360,640)) for i in range(5)])); return
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',name+'.mix.wav','-af','loudnorm=I=-15:TP=-2,aresample=48000,apad','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t','30','-movflags','+faststart',name+'.tmp.mp4'],stdin=subprocess.PIPE)
    for i in range(5):
        for f in range(144): ff.stdin.write(frame(i,f,(i*144+f)/24).tobytes())
    ff.stdin.close()
    if ff.wait()==0: os.replace(name+'.tmp.mp4',name+'.mp4'); print('ok',name)
