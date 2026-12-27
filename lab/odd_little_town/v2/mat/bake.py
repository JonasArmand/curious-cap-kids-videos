# photo-scanned CC0 materials from ambientCG (1K) -> small colour + normal maps for the Bo engine. Run once: python3 bake.py  (dl/<asset>/ must hold the unpacked 1K-JPG zips)
import numpy as np; from PIL import Image
D='dl/'; O='out/'; import os; os.makedirs(O,exist_ok=True)
def rd(a,k,s=None,m='RGB'):
    i=Image.open(f'{D}{a}/{a}_1K-JPG_{k}.jpg'); 
    if i.mode.startswith('I'): i=Image.fromarray((np.asarray(i)/257).astype('uint8'))
    i=i.convert(m); 
    if s: i=i.resize((s,s),Image.LANCZOS)
    return np.asarray(i).astype(float)/255
def ex(a,k): return os.path.exists(f'{D}{a}/{a}_1K-JPG_{k}.jpg')
def sv(n,x,q=88): Image.fromarray((np.clip(x,0,1)*255).astype('uint8')).save(f'{O}{n}.jpg',quality=q)
def ao(a,s): return rd(a,'AmbientOcclusion',s,'L')[...,None] if ex(a,'AmbientOcclusion') else 1.
def neutral(c,to=.86,sat=.0,gain=1.):   # keep the structure, drop the hue: the house colour comes from the vertex tint
    y=c.mean(2,keepdims=True); m=y.mean(); r=to*(1+gain*(y/m-1)); d=(c/np.maximum(y,1e-3)); return r*(1+sat*(d/d.mean((0,1))-1))
def put(n,a,s=512,f=lambda c:c,k=1.):
    c=f(rd(a,'Color',s))*ao(a,s)**k; sv(n+'_c',c); sv(n+'_n',rd(a,'NormalGL',s),90)
put('brick','Bricks097',512,lambda c:np.clip(c*1.55,0,1)**.92)
put('brickw','Bricks060',512,lambda c:neutral(c,.86,.0,1.3))
put('stone','Bricks113A',512,lambda c:neutral(c,.80,.6,1.1))
put('plaster','Plaster003',512,lambda c:neutral(c,.90,.0,1.5))
put('roof','RoofingTiles014A',512,lambda c:neutral(c,.86,.3,1.5),1.4)
put('wood','WoodFloor051',512,lambda c:neutral(c,.84,.3,1.5))
put('floor','WoodFloor051',512,lambda c:c*1.12)
put('flag','Tiles141',512,lambda c:c*np.array([.93,.90,.88]))
put('snow','Snow006',512,lambda c:neutral(c,.95,0,.7))
put('cob','PavingStones046',512,lambda c:np.clip(c*np.array([1.16,1.08,1.0])*1.0,0,1),1.2)
# snow on cobbles and slabs
rs=np.random.RandomState(7)
def noise(S,c,o=4):
    d=np.zeros((S,S)); am=1; t=0
    for k in range(o):
        n=c*2**k; g=rs.rand(n,n); x=np.arange(S)/S*n; i=x.astype(int); f=x-i; f=f*f*(3-2*f); j=(i+1)%n
        d+=am*((g[i][:,i]*(1-f)+g[i][:,j]*f)*(1-f[:,None])+(g[j][:,i]*(1-f)+g[j][:,j]*f)*f[:,None]); t+=am; am*=.5
    return d/t
sm=lambda a,b,x:(lambda k:k*k*(3-2*k))(np.clip((x-a)/(b-a),0,1))
def nrm(h,k): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; l=1/np.sqrt(dx*dx+dy*dy+1); return np.stack([-dx*l*.5+.5,dy*l*.5+.5,l*.5+.5],2)
def snowy(n,base,rep,S,track):
    s=S//rep; T=lambda x:np.tile(x,(rep,rep,1)) if x.ndim==3 else np.tile(x,(rep,rep))
    c=T(np.asarray(Image.open(O+base+'_c.jpg').resize((s,s),Image.LANCZOS)).astype(float)/255); N=T(np.asarray(Image.open(O+base+'_n.jpg').resize((s,s),Image.LANCZOS)).astype(float)/255)
    a={'cob':'PavingStones046','flag':'Tiles141'}[base]; h=T(rd(a,'Displacement',s,'L')); h=(h-h.min())/(np.ptp(h)+1e-6); g=c.mean(2); 
    n1,n2,n3=noise(S,3),noise(S,14),noise(S,70,2); u=(np.arange(S)/S-.5)*9
    tr=(np.exp(-((np.abs(u)-1.35)/.42)**2)*.55+np.exp(-((u-3.2)/.45)**2)*.28 if track else np.exp(-((u%4.5-2.25)/1.0)**2)*.30)[None,:]
    a=.52+(n1-.5)*2.4+(n2-.5)*.9-tr*1.15-(h-.5)*.35; k=sm(.18,.5,a)[...,None]
    hs=.5*n1*6+n2*1.6+n3*.35+k[...,0]*1.1; Ns=nrm(hs,2.2); m=np.clip(k*1.15,0,1)
    snow=(np.array([.93,.955,1.0])*(.90+.14*n2+.05*(n3-.5))[...,None]); wet=c*np.array([.66,.68,.76])
    sv(n+'_c',wet*(1-k)+snow*k,88); x=N*(1-m)+Ns*m; sv(n+'_n',x,88)
snowy('cobsnow','cob',2,1024,1); snowy('flagsnow','flag',2,1024,0)
# clothes (neutral, tinted by the colour of the clothes)
put('knit','Fabric019',512,lambda c:neutral(c,.90,0,1.6)); put('denim','Fabric077',512,lambda c:neutral(c,.97,0,1.3)); put('weave','Fabric066',512,lambda c:neutral(c,.985,0,.45),.35); put('puff','Fabric048',512,lambda c:neutral(c,.99,0,1.3)); put('leather','Leather026',512,lambda c:neutral(c,.92,0,.6))
