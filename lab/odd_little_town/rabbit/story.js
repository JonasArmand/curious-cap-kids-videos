// sets: button sign town hair hop swap copy rabbit
// stage
const CT=[0,w('AND',0)-.1,S[1]-.1,w('ON',1,1)-.1,S[2]-.1,w('NOTHING',2)-.1,S[3]-.1,w('NOTHING',3)-.1,S[4]-.1,w('HE',4)-.1,S[5]-.1,w('THAT',5)-.1,S[6]-.1,w("HE'S",6)-.1,S[7]-.1,w('AND',7,1)-.1,S[8]-.1,S[9]-.1,w('SO',9)-.1,S[10]-.1,w('AND',10)-.1,S[11]-.1,S[12]-.1,S[13]-.1,w('HE',13,1)-.1,S[14]-.1,S[15]-.1,S[16]-.1,S[17]-.1,w('AND',17)-.1,S[18]-.1,w('EVEN',18)-.1,S[19]-.1,S[20]-.1,w('REALLY',20)-.1,1e9];
const PI=Math.PI,Z=()=>CT[n+1]>1e8?99:CT[n+1]-CT[n];
const shout=(g,i=0)=>{g.set(Math.sin(t*3+i)>0?'shut':'open',Math.sin(t*19+i)>-.4?'laugh':'o','mad');pose(g,[2.2+.3*Math.sin(t*12+i),-.4],[2.2+.3*Math.cos(t*11+i),-.4]);g.B.rotation.x=-.08+.06*Math.sin(t*15+i);return g};
const upp=(g,k=.4)=>{g.H.rotation.x=-k;return g};
const mega=(g,r)=>{MEG.visible=true;g.updateMatrixWorld(true);const v=g.H.localToWorld(new THREE.Vector3(0,.45,.95));MEG.position.copy(v);MEG.rotation.set(-.2,r,0);g.arms[1].rotation.set(-1.9,0,-.35);return g};
const jam=()=>{BUS.visible=true;BUS.position.set(-1.9,0,-2.5);BUS.rotation.y=PI;CARS.slice(0,2).forEach((c,i)=>{c.visible=true;c.position.set(2.2,0,1.5+i*6);c.rotation.y=PI})};
const nite=(s=1)=>{cityNight();if(s){snow(1);SNG.visible=false}};
const tip=(g,i)=>{g.updateMatrixWorld(true);const v=g.H.localToWorld(new THREE.Vector3(.06,.3,.95));reach(g,1,[v.x,v.y,v.z]);g.legs.forEach((l,j)=>l.rotation.x=.5*Math.max(0,Math.sin(t*4+j*PI+i)));g.B.position.y=.08*Math.abs(Math.sin(t*4+i));return g};
const SHOT=[
()=>{wide=1;rab(0,-9,0,q<.9?'half':'side',.12,.0).H.rotation.y=.12*Math.sin(t);const g=bo(-.9,8,.12,'half');shot([.6,3.2,24],[.4,3.8,27],[0,7.2,-6],[0,8.2,-6],62)},
()=>{wide=1;const k=sm(.1,.75,u);rab(0,-9,PI*k,'shut',.5*k,.5*k).B.position.y=.5*Math.abs(Math.sin(k*PI*3));const g=bo(-.9,8,.12,'half',u>.7?'flat':'flat');if(u>.7)g.set('up','flat','flat');shot([.4,3.8,27],[.3,4.2,29],[0,8.0,-6],0,62)},
()=>{wide=1;const e=Math.min(1,q/.34);const g=rab(0,-9,PI,'shut',.1+.5*(1-e),.1+.5*(1-e),e>=1?.35*Math.exp(-(q-.34)*7):0);g.B.position.y=17*(1-e*e);if(e>=1)sh=.4*Math.exp(-(q-.34)*5);for(let i=0;i<DUST.length&&i<8;i++){const o=DUST[i],p=cl((q-.34)/.9);if(p>0&&p<1){o.visible=true;o.position.set((i-3.5)*2.6*(1+p*.5),.8+p*2,-2+p*4);o.scale.setScalar(.8+p*1.4);o.material.opacity=.9*(1-p)}}[[P(4),-3.6,4.5,.4],[P(9),3.6,4.8,-.4]].forEach(c=>{const o=at(c[0],c[1],c[2],PI-c[3]);take(o,q-.36);upp(o,.4)});shot([.4,4.4,28],[.3,4.8,27],[0,7.0,-6],0,60)},
()=>{wide=1;rab(0,-13,PI,'shut',.2,.2);jam();const g=at(P(5),4.6,9,-2.6);g.set('open','flat','mad');shot([5.6,11,24],[4.2,12,25],[0,5.0,-7],0,56)},
()=>{wide=1;rab(0,-9,PI,'shut',.15,.15);[[K.teach,-2.2,5.0,PI-.25],[K.bo,.6,6,PI+.1],[K.mia,3.0,5.0,PI+.3]].forEach((c,i)=>{const g=at(c[0],c[1],c[2],c[3]);upp(g,.35);pose(g,[.1],[2.6+.35*Math.sin(t*10+i),0])});shot([.6,4.0,25],[.4,4.2,23.6],[0,6.2,-5],0,56)},
()=>{wide=1;const g=rab(0,-9,PI,'shut',.15,.15);g.tail.scale.setScalar(1+.25*Math.exp(-Math.max(0,q-.15)*7)*(q>.15));shot([.8,4.4,9.5],[.6,4.4,8.6],[0,4.0,-5],0,56)},
()=>{wide=1;rab(1.2,-10,PI,'shut',.45*sm(.2,.5,u)+.15,.15+.45*sm(.2,.5,u));const g=at(K.max,-2.1,4.2,PI-.75);g.set('shut','laugh','mad');mega(g,PI-.75);g.B.rotation.x=-.1*Math.abs(Math.sin(t*14));shot([-5.6,4.2,15.5],[-5.0,4.2,14.6],[-.4,4.4,-1],0,54)},
()=>{rab(0,-12,PI,'shut',.3,.3);const g=at(K.max,0,4.4,0);g.set('half','flat','sad');MEG.visible=true;MEG.position.set(1.12,1.15,4.2);MEG.rotation.set(1.35,0,.1);pose(g,[.1],[.12]);zoomin([.3,4.0,13.6],[0,3.3,4],46,.14)},
()=>{wide=1;rab(0,-6,0,'open',.3+.4*sm(.2,.7,u),.3+.4*sm(.2,.7,u));FT.visible=true;FT.position.set(-6.8,0,6);FT.rotation.y=.7+.02*Math.sin(t*40);const f=at(K.fire,3.8,7.5,-.5);shout(f,1);sh=.05;shot([1.2,5.0,30],[1.0,5.2,28.6],[-.6,6.2,-3],0,58)},
()=>{wide=1;const k=q>.35;const g=rab(0,-6,0,k?'shut':'open',.95,.95);g.H.rotation.x=.1*k;shot([.6,9.6,16],[.4,9.4,14.6],[0,8.9,-3],0,52)},
()=>{rab(0,-13,PI,'shut',.8,.8);const g=at(K.zoe,0,4.0,0);shout(g);take(g,q-.05);g.H.rotation.x=-.15;zoomin([.4,3.8,13],[0,3.5,4],48,.2);sh=.07},
()=>{crowd(0);const g=at(K.zoe,-1.2,4.4,.2);g.set(q>.7?'left':'wide','o','up');const l=at(K.leo,1.6,3.8,-.2);l.set('up','flat','up');upp(l,.3);burst([-5.6,8.2,0],q-.12,1.5);burst([5.4,9.4,0],q-.5,1.5);if(q>.12)sh=.12*Math.exp(-(q-.12)*4);shot([.4,4.6,18],[.3,4.8,17],[0,4.4,2],0,52)},
()=>{rab(0,-14,PI,'shut',.6,.6);[[K.max,-2.7,3.2,.4],[K.mia,2.7,3.2,-.4],[K.teach,-1.0,1.4,.15],[K.fire,1.4,1.4,-.15]].forEach((c,i)=>{const g=at(c[0],c[1],c[2],c[3]);g.set(i%2?'left':'right',Math.sin(t*20+i*2)>.1?'talk':'flat','mad');pose(g,[.3],[.6+.3*Math.sin(t*9+i),-1])});shot([.3,4.6,18],[.2,4.5,17],[0,3.6,1],0,50)},
()=>{rab(0,-14,PI,'shut',.6,.6);const g=bo(0,4.4,-.1,q<.5?'half':'left','flat','flat');g.H.rotation.z=.07;zoomin([.3,4.1,13.6],[0,3.4,4],46,.14)},
()=>{wide=1;rab(0,-11,0,'half',.85,.85,.3*u);[[K.max,-3,5,.2],[K.zoe,3,5,-.2],[K.mia,-4.8,2.6,.3],[K.fire,4.8,2.6,-.3],[K.teach,0,3.4,0],[P(9),-1.9,1,0],[P(4),1.9,1,0]].forEach((c,i)=>{shout(at(c[0],c[1],c[2],PI+c[3]),i)});mega(K.max,PI+.2);sh=.06;shot([.4,6.0,28],[.3,6.4,27],[0,5.8,-5],0,58)},
()=>{wide=1;rab(0,-8,0,'shut',.98,.98,lp(.35,.8,sm(.1,.8,u)));sh=.04;shot([.4,6.0,20],[.3,5.4,18.4],[0,5.4,-3],0,56)},
()=>{wide=1;rab(0,-8,0,q%1.9<1.1?'half':'shut',1,1,.95);const g=bo(-2.4,5.4,PI-.6,'open','flat','sad');shot([.6,4.6,23],[.4,4.4,21.6],[0,4.4,-4],0,54)},
()=>{zn='mdr';eveSky();MDR.d.rotation.y=-1.25*sm(0,.35,u);const g=bo(.1,lp(-.6,2.2,sm(.25,.8,u)),0,'half','flat','sad');walk(g,t,6,.35*(u<.8));zoomin([.6,4.2,15],[.1,3.5,1],48,.12)},
()=>{wide=1;nite();rab(0,-10,PI,'shut',1,1,.8);const g=at(K.bo,-.6,lp(11,8,u),PI-.05);walk(g,t,5,.35);shot([1.4,9.5,33],[1.0,8.5,30],[0,5.0,-4],0,56)},
()=>{wide=1;nite();rab(0,-10,PI,'shut',.95,.95,.75);const g=at(K.bo,-.4,6,PI-.4);upp(g,.25);g.set('open','flat','sad');shot([.6,4.4,22],[.5,4.4,21],[0,5.0,-4],0,54)},
()=>{wide=1;nite();const k=sm(.05,.75,u);rab(0,-10,PI,'shut',.95*(1-k),.95*(1-sm(.2,.9,u)),.75*(1-k));const g=at(K.bo,-.4,6,PI-.1);upp(g,.2+.35*k);shot([.6,4.4,24],[.5,4.0,30],[0,6.0,-4],[0,9.6,-6],58)},
()=>{wide=1;nite();rab(0,-10,PI,'shut',0,0,0);const g=at(K.bo,-.4,6,PI-.1);upp(g,.6);shot([2.6,3,16],[2.0,3.4,17],[0,9,-7],[0,17.5,-9],62)},
()=>{nite();rab(0,-13,PI,'shut',0,0);const g=bo(0,4.4,.1,q<.8?'up':'wide','flat','up');take(g,q-.2);zoomin([.3,4.0,12.8],[0,3.3,4],44,.16)},
()=>{wide=1;nite();const g=rab(0,-8,PI,'shut',.1*Math.sin(t*5),.05);g.ears[1].rotation.y=.9*sm(.2,.6,u);shot([5.5,16,14],[4.6,17,13],[.4,17.2,-9],0,50)},
()=>{wide=1;nite();const g=rab(0,-8,PI,'shut',0,.22*Math.exp(-Math.max(0,q-.35)*5)*(q>.35));shot([-1.6,20,7],[-1.2,20.4,6],[-.8,19.5,-9],0,48)},
()=>{wide=1;rab(0,-8,0,q%1.6<1?'half':'shut',1,1,.8);[[K.max,-3.2,4,.2],[K.zoe,3.2,4,-.2],[K.fire,-5.0,1.6,.3],[K.teach,5.0,1.6,-.3]].forEach((c,i)=>{const g=shout(at(c[0],c[1],c[2],PI+c[3]),i)});ZLIT.city={inn:0,hemi:1.5,sun:1.6,col:0xffe0d0,sunc:0xffc090};sky.material.color.set(0xffc9b0);shot([.4,6.4,24],[.2,5.6,19],[0,5.0,-4],0,54)},
()=>{wide=1;nite();rab(0,-10,PI,'shut',0,0);const g=at(K.bo,-.4,5.4,1.75);const v=q>.6;g.set('half',saying(t)&&Math.sin(t*20)>0?'talk':'flat','ok');if(v){g.arms[0].rotation.set(-2.3,0,.5);g.arms[1].rotation.set(-2.3,0,-.5)}zoomin([3.4,4.4,14.6],[-.2,3.6,4],50,.16)},
()=>{wide=1;nite();const k=sm(.05,.8,u);rab(0,-10,PI*(1-k),k>.5?'open':'shut',-.12*k,.1*k).B.position.y=.7*Math.abs(Math.sin(k*PI*2));const g=at(K.bo,-.8,6,PI-.1);upp(g,.45);if(k>=.4)take(g,q-1);shot([.8,4.2,27],[.6,4.2,25],[0,7.4,-6],0,60)},
()=>{wide=1;nite();const g=rab(0,-7,0,'open',0,.1);g.H.rotation.x=.42;g.H.position.z=2.6;const b=at(K.bo,-1.2,4.6,PI-1.1);upp(b,.35);b.set('half',saying(t)&&Math.sin(t*20)>0?'talk':'smile','sad');shot([-.6,4.8,20],[-.5,4.8,18.6],[0,6.4,-1],0,56)},
()=>{wide=1;nite();const k=sm(.1,.75,u);const g=rab(0,-7,0,k>.9?'shut':'half',-.0,.1);g.H.rotation.x=.42;g.H.position.z=2.6;g.H.rotation.z=.2*k;g.ears[0].rotation.set(2.42*k,0,.12*k);LAMP.forEach(o=>o.l.intensity=22);const b=at(K.bo,.1,2.0,-.05);b.set(k>.7?'shut':'up',k>.7?'smile':'o','up');take(b,q-.9);shot([1.4,4.6,18.5],[1.0,4.4,16.5],[-.1,4.8,-1],0,54)},
()=>{rab(0,-15,0,'half',0,.1);[[K.max,-2.6,4,.1],[K.zoe,0,3.2,0],[K.mia,2.6,4,-.1],[K.teach,-4.6,1,.2],[P(9),4.6,1,-.2]].forEach((c,i)=>{const g=at(c[0],c[1],c[2],c[3]);tip(g,i);g.set(i%2?'left':'right','o','up')});shot([.4,4.8,20],[.2,4.7,19],[0,4.6,0],0,52)},
()=>{wide=1;rab(5.5,-14,-.4,'shut',0,.2);FT.visible=true;FT.position.set(-2.2,.18*Math.abs(Math.sin(t*5)),lp(-5,1,u));FT.rotation.set(0,.15,.03*Math.sin(t*5));const f=at(K.fire,2.9,5.2,-.3);tip(f,0);f.set('left','o','up');shot([.6,4.8,22],[.4,4.8,21],[0,4.4,0],0,54)},
()=>{wide=1;plz();day();rab(-1.6,-7,.25,'half',0,.15);DOG.visible=true;DOG.position.set(-4.6,0,4);DOG.rotation.y=.4;const s=sit(K.leo,-1.6,3.2,.2,.02);s.set('half','smile','ok');BUS.visible=true;BUS.position.set(lp(13,5.2,u),0,-7);BUS.rotation.y=-1.2;const m=at(K.mia,2.0,3.6,-.2);m.set('up','grin','up');upp(m,.35);shot([.6,5.4,28],[.4,5.8,27],[0,7.2,-4],0,58)},
()=>{rab(0,-13,0,'half',0,.1);const g=bo(0,4.6,.05,'half','flat','flat');g.H.rotation.x+=.06;zoomin([.3,3.8,13],[0,3.5,4],48,.16)},
()=>{wide=1;const k=sm(.3,1.5,q);const g=rab(0,-9.5,0,k<1?'open':(q%2.2<1.4?'half':'shut'),-.1*k,.1);g.H.rotation.x=.5*k;g.H.position.z=1.2+2.2*k;g.H.position.y=8-.8*k;const b=at(K.bo,0,5.0,0);tip(b,0);b.legs.forEach(l=>l.rotation.x=0);b.set(k>.8?'up':'half','flat','flat');shot([.3,4.2,20],[.2,4.4,21.4],[0,6.0,-1],0,58)}
];
const _r=window.render;window.render=x=>{day();cityDay();_r(x)};
window.CT=CT;window.ready=true;
