// ---------- stage: runs a story made of short shot functions. Everything is put back to its start before every frame, so nothing leaks between shots. ----------
// story.js: line 1 "// sets: name name", line 2 "// stage", then const CT=[0,...,1e9] (shot starts tied to words) and const SHOT=[()=>{...}, ...] (one per shot).
// Inside a shot: t time, q seconds into the shot, u 0-1 through it, ez eased u. Set zn (zone), sh (camera shake), fxo ({dof,ao,glow,focus}), wide=1 for a big place.
const w=word,ACT=[...Object.values(K),...X],SNAP=[];PROPS.forEach(o=>o.visible=false);Object.values(ZONE).forEach(z=>z.visible=false);sc.traverse(o=>{if(o!==cam&&!o.isLight)SNAP.push([o,o.position.clone(),o.quaternion.clone(),o.scale.clone(),o.visible])});
let t=0,q=0,u=0,ez=0,n=0,zn='city',sh=0,fxo={},wide=0;
const saying=x=>W.some(v=>x>=v[0]&&x<=v[1]),P=i=>X[i%22];
const at=(g,x,z,r=0,y=0)=>{g.visible=true;g.position.set(x,y,z);g.rotation.y=r;g.gy=y;return g};                       // put somebody or something in the shot
const talk=(g,rest='flat')=>{g.m=saying(t)&&Math.sin(t*24)>.05?'talk':rest;g.H.rotation.x+=.03*Math.sin(t*9);return g};   // mouth moves on the spoken words
const bo=(x,z,r=0,e='half',rest='flat',br='flat')=>{const g=at(K.bo,x,z,r);g.set(e,'flat',br);return talk(g,rest)};          // Bo telling the story
const crowd=(k=10,r=11,sp=.12)=>{for(let i=0;i<k;i++){const v=-1.35+i*(2.7/(k-1))+sp*Math.sin(t*.7+i*2),g=at(P(i),r*Math.sin(v)*(1+.12*(i%2)),-r*Math.cos(v)*(1+.12*(i%2)),v>0?-1.1:1.1);walk(g,t+i,6,.4);g.H.rotation.y=.25*Math.sin(t+i)}};
const shot=(a,b,c,d,f=46)=>look(L3(a,b,ez),d?L3(c,d,ez):c,f);                                                              // camera from a to b, looking at c (to d)
const zoomin=(p,c,f=46,k=.1)=>look(L3(p,p.map((v,i)=>lp(v,c[i],k)),ez),c,f);                                             // slow push towards c
window.render=x=>{t=x;n=0;while(t>=CT[n+1])n++;const a=CT[n],b=Math.min(CT[n+1],T.T);q=t-a;u=cl(q/(b-a));ez=u*u*(3-2*u)*.45+u*.55;zn='city';sh=0;fxo={};wide=0;
 for(const[o,p,r,s,v]of SNAP){o.position.copy(p);o.quaternion.copy(r);o.scale.copy(s);o.visible=v}ACT.forEach(g=>{g.visible=g.blob.visible=false;g.gy=null;pose(g,[.08],[.08]);g.set('open','smile')});
 SHOT[n]();ZONE[zn].visible=true;const Z=ZLIT[zn]||{},inn=Z.inn??!['city','plz'].includes(zn);
 ACT.forEach((g,i)=>{if(!g.visible)return;const bl=t>.2&&(t+i*.71)%2.9<.1;g.fp.material=face(bl&&['open','wide','half','left','right'].includes(g.e)?'blink':g.e,g.m,g.b,undefined,g.ir);if(g.gy!=null){g.blob.visible=true;g.blob.position.set(g.position.x,g.gy+.04,g.position.z);g.blob.scale.setScalar(g.scale.x)}});
 hemi.intensity=Z.hemi??(inn?2.45:2.05);sun.intensity=Z.sun??(inn?1.35:2.1);hemi.color.set(Z.col??0xf2f8ff);sun.color.set(Z.sunc??0xfff0d6);sc.fog.near=70;sc.fog.far=260;hemi.groundColor.set(0xb9b2a4);if(typeof realDraw!=='undefined'){sky.material.map=skyT;SUND=null;realDraw()}
 if(sh){cam.position.x+=sh*Math.sin(t*61);cam.position.y+=sh*Math.sin(t*73)}cam.position.x+=.05*Math.sin(t*1.6);cam.position.y+=.03*Math.sin(t*2.1);cam.updateMatrixWorld();if(typeof knockDraw!=='undefined')knockDraw();
 const g=new THREE.Vector3(0,0,inn?-9:-13).applyQuaternion(cam.quaternion).add(cam.position);g.y=cl(g.y,0,8);sun.target.position.copy(g);sun.position.copy(g).add(inn?new THREE.Vector3(5,20,14):typeof SUND!=='undefined'&&SUND?new THREE.Vector3(...SUND).multiplyScalar(1.25):new THREE.Vector3(16,34,24));const d=inn?13:wide?26:16;Object.assign(sun.shadow.camera,{left:-d,right:d,top:d,bottom:-d,near:1,far:110});sun.shadow.camera.updateProjectionMatrix();sky.position.copy(cam.position);fx(fxo);overlay(t)};
