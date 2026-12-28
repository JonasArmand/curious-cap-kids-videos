"""Shared engine for v5 episodes: voice + word timing, captions, camera, title card, render, audio mix.
Episode file: import ep; ep.load(name, LINES); define scenes f(t,i); ep.main(CUTS, sfx, dark=set())."""
import sys,os,json,random,subprocess,math; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,os.path.dirname(HERE)]
from toon import *
import soundfile as sf
G=sys.modules[__name__]; WK=os.path.join(HERE,'work'); os.makedirs(WK,exist_ok=True); LA,LB=Layer(),Layer()
VOICES={'cap':('am_michael',1.0,(1,.84,.1)),'pip':('af_heart',1.05,(1,.45,.7))}
def load(name,lines,lead=3.4,gap=.6,tail=3.0,extra=None):
    j,w=f'{WK}/{name}.json',f'{WK}/{name}.wav'; key=json.dumps([lines,lead,gap,tail,VOICES]+([sorted(extra.items())] if extra else []))
    if not (os.path.exists(j) and json.load(open(j))['key']==key):
        import build4; v,st,en,cp,tot=build4.speak4(lines,VOICES,w,lead=lead,gap=gap,tail=tail,extra=extra or {}); json.dump(dict(key=key,starts=st,ends=en,cp=[(a,b,q,h) for a,b,q,h,_ in cp],total=tot),open(j,'w'))
    T=json.load(open(j)); G.NAME=name; G.LINES=lines; G.S,G.E,G.CP,G.TOTAL=T['starts'],T['ends'],T['cp'],T['total']; v,sr=sf.read(w); e=np.sqrt(np.convolve(v*v,np.ones(1400)/1400,'same')[::sr//FPS]); G.ENV=np.clip(e/np.percentile(e[e>.005],85),0,1.15); G.WORDS=[]
    for li in range(len(G.S)):
        ws=[(a,b,q[h]) for a,b,q,h in G.CP if G.S[li]-.01<=a<G.E[li]]; raw=lines[li][1].split(); assert len(raw)==len(ws); sent=[]
        for k,(a,b,_) in enumerate(ws):
            sent.append((a,b,raw[k].upper().rstrip('.:').rstrip(',' if k==len(ws)-1 or raw[k][-1]=='.' else '')))
            if raw[k][-1] in '.!?:' or (raw[k][-1]==',' and len(sent)>2) or k==len(ws)-1:
                n=math.ceil(len(sent)/(4 if V else 5)); m=len(sent)/n
                for q in range(n): g=sent[round(q*m):round((q+1)*m)]; G.WORDS.append((g[0][0],g[-1][1],g,li))
                sent=[]
def W_(li,word,n=0): return [a for a,b,w,h in G.CP if G.S[li]-.01<=a<G.E[li] and w[h].strip('.,:!?')==word][n]
def cut(li): return G.S[li]-.3
def who(t):
    for k,(a,b) in enumerate(zip(G.S,G.E)):
        if a-.05<=t<=b+.05: return G.LINES[k][0]
    return ''
def moth(i,t,w): e=float(G.ENV[min(max(i,0),len(G.ENV)-1)]); return (e,min(1,e*1.3)) if who(t)==w else (0.,0.)
def caption(c,t):
    for k,(a,b,ws,li) in enumerate(G.WORDS):
        nx=G.WORDS[k+1][0] if k+1<len(G.WORDS) else 1e9
        if a-.04<=t<min(nx-.04,b+.45):
            col=(1,.84,.12) if G.LINES[li][0]=='cap' else (1,.56,.78); c.select_font_face('Nunito Black'); z=78; c.set_font_size(z); sp=26; wd=[c.text_extents(w)[4] for _,_,w in ws]; tot=sum(wd)+sp*(len(ws)-1); q=min(1,(960 if V else 1640)/tot); x=W/2-tot*q/2; pp=.9+.1*back((t-a+.04)/.16)
            for (wa,wb,w),ww in zip(ws,wd): on=wa<=t<wb; text(c,w,x+ww*q/2,1000-(4 if on else 0)+(400 if V else 0),z*q,col if on else (1,1,1),1,.2,scale=pp*(1.07 if on else 1)); x+=(ww+sp)*q
            return
def cam(t,a,b,p0,p1,settle=.05):
    k=cl((t-a)/(b-a)); k=k*k*(3-2*k)*.6+k*.4; z=lerp(p0[2],p1[2],k)*(1+settle*math.exp(-5*(t-a))); return Cam(lerp(p0[0],p1[0],k)+7*math.sin(t*.9)+3*math.sin(t*2.1),lerp(p0[1],p1[1],k)+5*math.sin(t*1.1+1),z)
def label(c,s,x,y,z,col,t,t0,t1=1e9): text(c,s,x,y,z,col,1,.2,scale=pop(t,t0)*(1 if t<t1 else 0))
def panel(c,x,y,w,h,fill,k=1,edge=INK,ew=10):
    k=max(.001,k); c.save(); c.translate(x,y); c.scale(k,k); rrect(c,-w/2+6,-h/2+18,w,h,44); c.set_source_rgba(.05,.1,.3,.28); c.fill(); rrect(c,-w/2,-h/2,w,h,44); c.set_source(fill); c.fill_preserve(); c.set_source_rgb(*edge[:3]); c.set_line_width(ew); c.stroke(); c.restore()
def title(c,t,lab,a_,b_,y=440,z=130):
    k=lambda a,b:sm(a,a+b,t); c.select_font_face('DejaVu Sans',0,1); c.set_font_size(34); w=c.text_extents(lab)[4]+10*len(lab); c.move_to(960-w/2,y-190); c.set_source_rgba(.55,.8,1,k(.1,.5))
    for ch in lab: c.show_text(ch); c.rel_move_to(10,0)
    c.set_font_size(z); c.select_font_face('DejaVu Serif',0,0); w1=c.text_extents(a_+' ')[4]; c.select_font_face('DejaVu Serif',1,0); w2=c.text_extents(b_)[4]; x=960-(w1+w2)/2
    for f,s,xx,t0,col in((0,a_,x,.3,(1,1,1)),(1,b_,x+w1,.9,(1,.66,.25))): c.select_font_face('DejaVu Serif',f,0); c.move_to(xx,y+(1-k(t0,.6))*40); c.set_source_rgba(0,0,0,.35*k(t0,.6)); c.rel_move_to(4,6); c.show_text(s); c.move_to(xx,y+(1-k(t0,.6))*40); c.set_source_rgba(*col,k(t0,.6)); c.show_text(s)
def walk_arms(wk): sw=26*math.sin(wk); return [[22+sw*.6,10+sw],[22-sw*.6,10-sw]]
def vocab(c,t,a,cards,draw):
    """cards=[(word,meaning,hex,time)], draw(c,j,p,t) paints the picture in a 440x390 box centred on 0,0"""
    label(c,'3 words to learn',960,105,100,(1,1,1),t,a+.3)
    for j,(w,d,col,tw) in enumerate(cards):
        x=390+j*570; y=525+(1-back(cl((t-a-.35-j*.12)/.45)))*760; end=cards[j+1][3]-.1 if j<2 else 99; act=tw-.1<t<end; k=1+.07*pop(t,tw-.1,.35)*(1 if act else max(0,1-(t-end)/.25)); panel(c,x,y,520,660,lin(0,-330,0,330,(0,(1,1,1)),(1,hx('eaf2ff'))),k)
        c.save(); c.translate(x,y); c.scale(k,k); c.save(); c.translate(0,-95); rrect(c,-220,-195,440,390,30); c.clip(); draw(c,j,sm(tw-.1,tw+1.2,t),t); c.restore(); rrect(c,-220,-290,440,390,30); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke(); c.select_font_face('Nunito Black'); c.set_font_size(96); z=min(96,96*450/c.text_extents(w)[4]); text(c,w,0,175,z,hx(col)[:3],1,.13); c.select_font_face('Nunito ExtraBold'); c.set_font_size(44); text(c,d,0,268,44*min(1,460/c.text_extents(d)[4]),(.22,.27,.4),1,0,font='Nunito ExtraBold'); c.restore()
def confetti(c,q,x,y,n=70,seed=9,sx=1.):
    r=random.Random(seed)
    for _ in range(n):
        u=r.uniform(0,6.28); s=r.uniform(300,1050); X=x+math.cos(u)*s*(1-math.exp(-2.2*q))*.8*sx; Y=y+math.sin(u)*s*(1-math.exp(-2.2*q))*.6+260*q*q; c.save(); c.translate(X,Y); c.rotate(q*r.uniform(-8,8)+u); c.set_source_rgba(*hx(r.choice(['ff5d7a','ffd23f','4ad0c0','6aa5ff','ff9a3d']))[:3],1-sm(1.4,2.2,q)); h=12*math.cos(q*9+u); c.rectangle(-11,-h/2,22,h); c.fill(); c.restore()
def main(CUTS,sfx,bright=(),out=None):
    out=out or f'{HERE}/../videos/{G.NAME}.mp4'; NF=int(G.TOTAL*FPS)
    def frame(i):
        t=i/FPS; fn=[q for a,q in CUTS if a<=t+1e-6][-1]; f=grade(np.ascontiguousarray(fn(t,i)),i,.12 if fn in bright else .26); c=LA.clear(); caption(c,t); f=over(f,LA.arr()); return cv2.multiply(f,(max(0,(G.TOTAL-t)/.7),)*3+(0,)) if t>G.TOTAL-.7 and not V else f
    a=sys.argv[1:]
    if a and a[0]=='thumb':   # thumb out.jpg seconds : one full-size frame without captions
        G.caption=lambda c,t:None; f=cv2.convertScaleAbs(frame(int(float(a[2])*FPS)),alpha=1.05,beta=2); return cv2.imwrite(a[1],f,[1,93])
    if a and a[0]=='sheet':
        th=[cv2.resize(frame(int(float(x)*FPS)),(W//2,H//2),interpolation=cv2.INTER_AREA) for x in a[2:]]
        if V: return cv2.imwrite(a[1],np.hstack(th))
        if len(th)%2: th.append(th[0]*0)
        return cv2.imwrite(a[1],np.vstack([np.hstack(th[j:j+2]) for j in range(0,len(th),2)]))
    if a and a[0]=='seg':
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p',a[3]],stdin=subprocess.PIPE)
        for i in range(int(a[1]),min(NF,int(a[2]))): p.stdin.write(frame(i).tobytes())
        p.stdin.close(); sys.exit(p.wait())
    from build4 import music,ding,place,SR; from build4 import pop as popS
    v,_=sf.read(f'{WK}/{G.NAME}.wav'); v=v.astype(np.float64); N=v.size; mix=np.zeros(N); tt=np.arange(N)/SR; mu=music(int(G.TOTAL)+1); m=np.zeros(N); k=min(N,mu.size); m[:k]=mu[:k]; m*=np.clip((G.TOTAL-tt)/(.5 if V else 2.5),0,1)   # voice, music and effects (mix) meet in finish_mix.finish
    def shim():
        o=np.zeros(int(1.6*SR))
        for j,q in enumerate((1047,1319,1568,2093,2637)): n=np.arange(o.size-int(j*.08*SR))/SR; o[int(j*.08*SR):]+=np.sin(2*np.pi*q*n)*np.exp(-n*4)*.4
        return o
    rg=np.random.default_rng(1)
    def splash():
        n=int(.8*SR); x=rg.normal(0,1,n); u=np.arange(n)/SR; k=np.exp(-np.arange(60)/9); x=np.convolve(x,k/k.sum(),'same')*2.2; o=x*np.minimum(1,u/.012)*np.exp(-u*6.5)
        for j in range(5): q=int((.16+.09*j)*SR); m_=int(.07*SR); w=np.arange(m_)/SR; o[q:q+m_]+=.35*np.sin(2*np.pi*(420+90*j+2600*w)*w)*np.exp(-w*45)
        return o
    def drip():
        w=np.arange(int(.12*SR))/SR; return np.sin(2*np.pi*(700+4200*w)*w)*np.exp(-w*32)
    def purr():
        n=int(1.5*SR); u=np.arange(n)/SR; x=np.convolve(rg.normal(0,1,n),np.ones(26)/26,'same')*3; o=(x*.55+.6*np.sin(2*np.pi*75*u)+.4*np.sin(2*np.pi*150*u))*np.clip(np.sin(2*np.pi*25*u)+.25,0,1.2)*(.75+.25*np.sin(2*np.pi*1.3*u)); return o*np.minimum(1,u/.15)*np.minimum(1,(1.5-u)/.3)*.35
    def click():
        w=np.arange(int(.05*SR))/SR; return rg.normal(0,1,w.size)*np.exp(-w*220)+.6*np.sin(2*np.pi*1900*w)*np.exp(-w*160)
    def crickets():
        w=np.arange(int((G.TOTAL-dict((q[0],q[1]) for q in sfx)['crickets'])*SR))/SR; return np.sin(2*np.pi*4300*w)*(np.sin(2*np.pi*27*w)>0)*np.clip(np.sin(2*np.pi*1.1*w)-.2,0,1)*np.clip(w/.8,0,1)*np.clip(w[-1]-w,0,1)
    def boing():
        w=np.arange(int(.6*SR))/SR; return np.sin(2*np.pi*(190*w+26*np.sin(2*np.pi*9*w)/9*np.exp(-w*3)+60*w*w))*np.exp(-w*6)*np.minimum(1,w/.01)
    def slide(a_,b_):
        w=np.arange(int(.7*SR))/SR; q=np.cumsum(a_*(b_/a_)**(w/.7))/SR; return np.sin(2*np.pi*q)*np.minimum(1,w/.02)*np.minimum(1,(.7-w)/.12)*.6
    def note():
        w=np.arange(int(.35*SR))/SR; return (np.sin(2*np.pi*784*w)+.4*np.sin(2*np.pi*1568*w))*np.exp(-w*8)*np.minimum(1,w/.01)*.5
    def lowp(x,k): return np.convolve(x,np.ones(k)/k,'same')
    def gulp():
        w=np.arange(int(.32*SR))/SR; q=np.cumsum(170+190*np.sin(np.pi*w/.32)**2)/SR; return np.sin(2*np.pi*q)*np.sin(np.pi*w/.32)**1.5
    def rumble():
        n=int(1.5*SR); w=np.arange(n)/SR; x=lowp(np.random.default_rng(3).normal(size=n),190); x/=np.abs(x).max(); return (x*.7+.5*np.sin(2*np.pi*(74*w+3*np.sin(2*np.pi*5*w))))*(.55+.45*np.sin(2*np.pi*7*w))*np.minimum(1,w/.15)*np.minimum(1,(1.5-w)/.4)
    def flush():
        n=int(1.7*SR); w=np.arange(n)/SR; x=np.random.default_rng(4).normal(size=n); y=lowp(x,14)*(1-w/1.7)+lowp(x,50)*(w/1.7)*1.6; return y/np.abs(y).max()*np.minimum(1,w/.12)*np.minimum(1,(1.7-w)/.8)
    for s,t,g in sfx: place(mix,{'gulp':gulp,'rumble':rumble,'flush':flush,'boing':boing,'down':lambda:slide(900,220),'up':lambda:slide(220,900),'note':note,'click':click,'crickets':crickets,'purr':purr,'pop':popS,'ding':ding,'shim':shim,'splash':splash,'drip':drip}[s](),t,g)
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'channels','tools')); from finish_mix import finish; finish(v,m,mix,SR,f'{WK}/{G.NAME}_mix.wav',ceil=-3.4); K=int(os.environ.get('CCK_SEGS','2')); B=[NF*q//K for q in range(K+1)]; ps=[subprocess.Popen([sys.executable,sys.argv[0],'seg',str(x),str(y),f'{WK}/{G.NAME}_{q}.mp4']) for q,(x,y) in enumerate(zip(B,B[1:]))]
    assert not any([p.wait() for p in ps]); open(f'{WK}/{G.NAME}_l.txt','w').write(''.join(f"file '{WK}/{G.NAME}_{q}.mp4'\n" for q in range(K)))
    subprocess.check_call(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{WK}/{G.NAME}_l.txt','-i',f'{WK}/{G.NAME}_mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','aresample=48000','-c:a','aac','-b:a','192k','-movflags','+faststart',out]); print('done',out)
