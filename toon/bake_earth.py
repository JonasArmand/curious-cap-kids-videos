# Cartoon Earth texture (equirectangular) from Natural Earth land (public domain, npm world-atlas)
import json,sys,numpy as np,cv2
d=json.load(open(sys.argv[1])); TW,TH=4096,2048
sx,sy=d['transform']['scale']; tx,ty=d['transform']['translate']; arcs=[]
for a in d['arcs']:
    x=y=0; o=[]
    for p in a: x+=p[0]; y+=p[1]; o.append((x*sx+tx,y*sy+ty))
    arcs.append(o)
def ring(r):
    o=[]
    for i in r:
        a=arcs[i] if i>=0 else arcs[~i][::-1]; o+=a if not o else a[1:]
    return np.array([[(x+180)/360*TW,(90-y)/180*TH] for x,y in o])
land=np.zeros((TH,TW),np.uint8); g=d['objects']['land']
for geo in g.get('geometries',[g]):
    polys=geo['arcs'] if geo['type']=='MultiPolygon' else [geo['arcs']]
    for p in polys: cv2.fillPoly(land,[np.round(ring(r)*8).astype(np.int32) for r in p],255,cv2.LINE_AA,3)
land=cv2.GaussianBlur(land,(0,0),5); land=cv2.threshold(land,120,255,cv2.THRESH_BINARY)[1]; land=cv2.GaussianBlur(land,(0,0),1.6)
lat=np.linspace(90,-90,TH)[:,None]; rng=np.random.default_rng(4)
def noise(s): 
    n=cv2.GaussianBlur(rng.normal(0,1,(TH//4,TW//4)).astype(np.float32),(0,0),s); return cv2.resize(n/n.std(),(TW,TH))
n=noise(9)
oc=np.zeros((TH,TW,3),np.float32); oc[:]=(222,140,48); oc+=n[...,None]*5
coast=cv2.GaussianBlur(land,(0,0),16).astype(np.float32)[...,None]/255; oc=oc*(1-coast*.8)+np.array([235,190,95],np.float32)*coast*.8
G=np.array([88,186,86],np.float32); DG=np.array([62,150,58],np.float32); S=np.array([120,208,236],np.float32); W=np.array([250,246,240],np.float32)
def sm(a,b,x): k=np.clip((x-a)/(b-a),0,1); return k*k*(3-2*k)
al=np.abs(lat+n*3*np.clip((66-np.abs(lat))/25,0.12,1))
ld=np.repeat((G[None,None]),TH,0)*np.ones((1,TW,1),np.float32)
k=sm(12,0,al)[...,None]; ld=ld*(1-k)+DG*k
k=(sm(14,20,al)*sm(35,28,al))[...,None]*.85; ld=ld*(1-k)+S*k
k=sm(62,72,al)[...,None]; ld=ld*(1-k)+W*k
ld+=n[...,None]*5
m=land.astype(np.float32)[...,None]/255; img=oc*(1-m)+ld*m
edge=cv2.morphologyEx(land,cv2.MORPH_GRADIENT,np.ones((5,5),np.uint8)); e=cv2.GaussianBlur(edge,(0,0),1.2).astype(np.float32)[...,None]/255*.55; img=img*(1-e)+np.array([60,95,30],np.float32)*e
ice=sm(66,70.5,np.abs(lat))*np.ones((1,TW),np.float32); img=img*(1-ice[...,None])+W*ice[...,None]
cv2.imwrite('toon/assets/earth.jpg',np.clip(img,0,255).astype(np.uint8),[1,93])
# city lights
c=np.zeros((TH,TW),np.float32); ys,xs=np.where(land[int(TH*.13):int(TH*.72)]>200); ys+=int(TH*.13)
i=rng.choice(len(ys),1300); q=n[ys[i],xs[i]]>-.2
for x,y in zip(xs[i][q],ys[i][q]): cv2.circle(c,(int(x),int(y)),int(rng.integers(2,5)),1.0,-1)
c[:int(TH*.17)]=0; c=cv2.GaussianBlur(c,(0,0),2)+.8*cv2.GaussianBlur(c,(0,0),9); cv2.imwrite('toon/assets/city.png',np.clip(c*255,0,255).astype(np.uint8))
