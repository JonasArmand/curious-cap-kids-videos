// sets: button sign town hair hop hide tall swap copy rabbit cool year
// stage
const CT=[0,S[1]-.1,w('MINE',1)-.1,S[2]-.1,S[3]-.1,w('MAX',3)-.1,S[4]-.1,S[5]-.1,w('IT',5)-.1,S[6]-.1,S[7]-.1,w('I',7,1)-.1,S[8]-.1,S[9]-.1,w('AND',9,1)-.1,S[10]-.1,S[11]-.1,w('SOMEBODY',11)-.1,S[12]-.1,S[13]-.1,w('SOMEBODY',13)-.1,S[14]-.1,S[15]-.1,w('JUST',15)-.1,S[16]-.1,w('IT',16)-.1,S[17]-.1,S[18]-.1,w('THANK',18)-.1,w('FROM',18)-.1,S[19]-.1,w('CHECK',19)-.1,S[20]-.1,1e9];
const PI=Math.PI,D=(s=0)=>{plz(s);lampAt(0,-12.5,-9);lampAt(1,12.5,-9)};
const eveC=(k=30)=>{cityNight();LAMP.forEach(o=>o.l.intensity=k)};
const HM_q=[[K.leo,-2.9,1.4,'leo'],[K.mia,2.9,1.4,'mia'],[K.max,-5.2,-1.4,'max'],[K.zoe,5.2,-1.6,'zoe'],[K.teach,-1.6,-2.8,'teach'],[P(9),1.7,-2.9,'teach']];
const bs=(k='none',s=1)=>{const o=scr(0,K.bo,k,s);if(k==='none')o.p.position.x=.02*Math.sin(t*50)*(Math.sin(t*5)>.6);return o};
const SHOT=[
()=>{D();HM_q.forEach((c,i)=>{const g=at(c[0],c[1],c[2],-c[1]*.04);g.set(i%2?'up':'open','grin','up');scr(i+1,g,c[3])});const g=bo(0,4.0,0,'half','flat','flat');bs();shot([.6,5.6,20],[.3,5.4,17.6],[0,4.9,1.5],0,56)},
()=>{D();[[K.leo,-1.9,2.2,'leo'],[K.mia,1.9,2.2,'mia']].forEach((c,i)=>{const g=at(c[0],c[1],c[2],0);g.set('up','grin','up');g.H.rotation.x=-.3;scr(i+1,g,c[3],.95)});shot([-1.0,5.6,17],[1.0,5.8,16.4],[0,5.2,2],0,50)},
()=>{D();const g=bo(0,3.6,0,q<.4?'half':'up','flat','flat');if(q>.4)g.H.rotation.x=-.2;bs();zoomin([.3,5.4,16.4],[0,5.0,3.4],46,.14)},
()=>{const g=at(K.leo,0,2.6,.1);g.set('half','smile','flat');pose(g,[.15],[.9,-.5]);g.B.rotation.z=.07;scr(1,g,'leo',1.15);[[P(4),-3.6,.4],[P(9),3.6,.4]].forEach((c,i)=>{const o=at(c[0],c[1],c[2],c[1]*-.15);o.set('wide','o','up');pose(o,[.5,-1.6],[.5,-1.6])});burst([1.2,5.0,3.6],q-.4,.8);shot([.6,4.4,17],[.3,4.6,16],[0,4.9,2],0,50)},
()=>{D();const g=at(K.mia,0,2.0,0);g.set('open','grin','up');pose(g,[1.4,-.2],[1.4,-.2]);scr(2,g,'mia',1.05);ROBO.forEach((r,i)=>{r.visible=true;const x=[-3.5,-2.2,-.85,.55,2.0,3.4,-2.9,2.8,-4.2][i];r.position.set(x,.35*Math.abs(Math.sin(t*7+i)),[3.6,4.6,5.2,5.2,4.6,3.6,1.6,1.6,1.4][i]);r.rotation.y=.3*Math.sin(t*3+i);r.scale.setScalar(.95)});shot([.4,5.0,18.4],[.2,5.0,17.4],[0,4.6,2],0,50)},
()=>{zn='crt';crtLight(0);const g=at(K.max,0,1.8,0);g.set('shut','laugh','up');pose(g,[2.4,0],[2.4,0]);scr(3,g,'max',1.05,.5);TRO.forEach((o,i)=>{const p=sm(i*.05,i*.05+.18,q);o.visible=p>0;o.position.set((i-5)*.86,0,3.6+(i%2)*.8);o.scale.setScalar(.95*p+.001)});shot([.4,5.0,18.4],[.2,5.0,17.4],[0,4.6,2],0,50)},
()=>{D();DOG.visible=true;DOG.scale.setScalar(1.35);DOG.position.set(0,0,2.4);DOG.rotation.y=.25;DOG.tl.rotation.z=.7*Math.sin(t*16);DOG.H.rotation.z=.14*Math.sin(t*4);scr(4,DOG,'dog',1.1,.7);zoomin([.4,4.8,16],[0,4.2,2.4],48,.14)},
()=>{D();HM_q.forEach((c,i)=>{const x=c[1]>0?c[1]+.3:c[1]-.3,g=at(c[0],x,c[2],0);g.rotation.y=-Math.atan2(x,3.2)*.9;g.set(c[1]>0?'left':'right','flat',i%2?'up':'sad');scr(i+1,g,c[3],.9)});const g=at(K.bo,0,4.0,0);g.set('left','flat','sad');bs();zoomin([.3,5.4,18.6],[0,4.8,2.4],52,.1)},
()=>{D();const g=at(K.bo,0,2.6,0);g.set('up','flat','sad');const o=bs('none',1.25);o.position.y=5.6;o.position.z=3.4;zoomin([.2,5.8,17.4],[0,5.3,3],40,.12)},
()=>{wide=1;eveC(34);const g=at(K.bo,.4*Math.sin(t*.8),lp(2,-3.5,u),PI);walk(g,t,4.5,.4);g.H.rotation.x=.2;const o=bs();o.rotation.y=0;shot([.8,5.2,20],[.6,5.8,21],[0,4.6,-2],0,54)},
()=>{eveC(30);const g=at(K.bo,0,3.2,.15);const p=(t*2.1)%1,j=Math.sin(Math.min(1,p*1.6)*PI);g.B.position.y=1.0*j;g.arms[1].rotation.set(0,0,2.9);g.set('up','flat','mad');const o=bs();o.position.y=6.7;o.position.x=.4;o.rotation.z=.25*Math.exp(-((p-.35)**2)*60);if(p>.3&&p<.36)burst([.5,5.7,3.6],.05,.7);shot([.4,4.8,16.6],[.3,4.8,15.6],[.2,4.6,3],0,50)},
()=>{eveC(30);const g=bo(0,3.2,0,'up','flat','flat');const k=q%1.0;const o=bs(k<.4?'off':'none');if(q>1.6)g.set('half','flat','sad');zoomin([.3,5.0,15.6],[0,4.8,3],48,.14)},
()=>{crtLight(1);BEN.visible=true;BEN.position.set(.8,0,-.6);const g=at(K.max,.8,-.1,-.05);g.gy=null;g.position.y=.28;g.legs.forEach(l=>l.rotation.x=-1.4);g.set('up','smile','sad');g.H.rotation.x=-.3;scr(3,g,'max',1.05);const b=at(K.bo,-2.6,5.4,PI-.55);bs('none',.8);shot([-.6,5.2,20],[-.2,5.0,17.6],[0,4.4,0],0,50)},
()=>{race_();const g=at(K.max,0,lp(-7,3.0,cl(u*1.2)),0);walk(g,t,20,1);g.set('wide','laugh','up');pose(g,[2.6,0],[2.6,0]);shot([.4,4.4,20],[.2,4.4,18.6],[0,4.0,0],0,52)},
()=>{race_();const g=at(K.max,-1.6,2.6,0);g.set('shut','laugh','up');pose(g,[2.6,0],[2.5+.2*Math.sin(t*10),0]);const b=at(K.bo,3.4,1.2,-.35);b.set('half','flat','flat');wat(b);shot([-.6,4.4,19],[2.2,3.8,14.4],[-.6,3.8,1],[2.0,3.3,1.2],48)},
()=>{crtLight(1);const g=bo(0,3.6,0,'wide','flat','up');take(g,q-.1);fxo={dof:.5};zoomin([.3,4.0,13],[0,3.5,3.6],42,.2)},
()=>{lad_();shot([.8,9.0,17],[.6,8.6,16],[0,8.0,0],[0,7.8,0],48)},
()=>{lad_();shot([.6,8.4,16],[.2,4.2,13.4],[0,7.4,0],[0,3.2,1.4],48)},
()=>{crtLight(1);const g=bo(0,3.6,.1,'wide','flat','up');take(g,q-.05,.7);fxo={dof:.5};zoomin([.1,3.8,11],[0,3.4,3.6],42,.2)},
()=>{rain_();const g=zoeS();K.bo.visible=false;shot([.4,4.4,17],[.2,4.2,15],[0,3.3,0],0,48)},
()=>{rain_();zoeS();shot([-1.0,4.0,15],[.6,4.0,14.6],[.5,3.1,0],[.9,3.1,0],48)},
()=>{crtLight(1);const g=bo(0,3.6,0,q<.9?'half':'down','flat','sad');fxo={dof:.5};zoomin([.2,3.9,11.6],[0,3.4,3.6],42,.18)},
()=>{D();eve(.35);HM_q.forEach((c,i)=>{const g=at(c[0],c[1]*.95,c[2],0);g.set('up','smile','ok');g.H.rotation.x=-.25;scr(i+1,g,c[3])});shot([-3.2,6.2,18],[3.2,6.0,18],[-1.0,5.3,0],[1.0,5.3,0],50)},
()=>{D();eve(.35);const o=SCN[1];const g=at(K.leo,-.6,1.4,0);const s=scr(1,g,q<.55?'leo':'max',1.9);s.position.set(0,5.0,4);s.rotation.set(0,0,0);shot([.2,5.2,11.6],[1.5,4.7,9.8],[.2,5.0,4],[1.7,4.7,4],40)},
()=>{D();eve(.35);const g=bo(0,3.6,0,'half','flat','sad');g.H.rotation.z=.05;bs();zoomin([.3,5.0,16],[0,4.7,3.4],48,.12)},
()=>{D();eve(.35);const g=bo(0,3.6,0,q<.5?'left':q<1?'right':'half','smile','ok');bs();HM_q.slice(0,4).forEach((c,i)=>{const o=at(c[0],c[1]*1.0,c[2]-3,0);scr(i+1,o,c[3],.9)});zoomin([.3,5.2,17.6],[0,4.7,3],50,.12)},
()=>{D();eve(.35);const f=w('PLING',17)-CT[n],k=q>f;const g=bo(0,3.6,0,k?'wide':'half','flat',k?'up':'flat');if(k)take(g,q-f);const o=bs(k?'off':'none',k?1+.25*Math.exp(-(q-f)*6):1);burst([1.6,7.6,3.8],q-f,.9);zoomin([.3,5.2,16],[0,5.0,3.4],48,.14)},
()=>{D();eve(.35);const g=at(K.bo,0,3.2,0);g.set('up','flat','up');g.H.rotation.x=-.3;bs(q<.5?'off':'thanks',1.1);zoomin([.3,5.4,16],[0,5.2,3],48,.12)},
()=>{D();eve(.35);const g=at(K.bo,0,2.6,0);g.set('up','smile','sad');const o=bs('thanks',1.35*(1+.12*Math.exp(-q*6)));o.position.y=5.8;o.position.z=3.4;zoomin([.2,5.9,17.6],[0,5.3,3],40,.12)},
()=>{D();eve(.35);HM_q.forEach((c,i)=>{const g=at(c[0],c[1]*1.02,c[2],0);g.set(i%2?'shut':'open','grin','up');pose(g,[.15],[2.5+.35*Math.sin(t*10+i),0]);scr(i+1,g,c[3],.9)});const g=at(K.bo,0,4.0,0);g.set(q%2<1.3?'open':'down','smile','sad');bs('thanks');stars(14,0,9.5,-3,7,1);shot([.4,5.4,20],[.2,5.4,18.4],[0,4.9,1.5],0,54)},
()=>{D();const g=bo(0,3.8,0,'half','smile','flat');bs('thanks');zoomin([.3,5.0,16],[0,4.7,3.4],48,.12)},
()=>{D();const g=bo(-1.5,3.6,.2,'half','smile','flat');bs('thanks',.9);const m=at(K.max,1.9,2.8,-.3);m.set('left','grin','up');scr(3,m,'max',.95);pose(g,[.1],[1.5,-.2]);shot([.4,5.2,17],[.2,5.0,16],[0,4.8,2.6],0,50)},
()=>{D();const g=bo(0,3.4,.1,'half','flat','flat');const f=w('HIT',20)-CT[n]-.05;const o=bs('thanks');if(q>f-.15&&q<f+.35){g.arms[1].rotation.set(0,0,3.0);g.B.position.y=.9*Math.sin(cl((q-f+.15)/.5)*PI);g.set('up','flat','mad')}if(q>f+.05){const d=q-f-.05;o.rotation.z=-.32*(1-Math.exp(-d*9)*Math.cos(d*22));burst([.9,6.4,3.8],d,.9);if(d<.35&&d>.1)o.p.material=SCM.off}if(q>f+1.3)g.set(q%2.4<1.4?'up':'half','flat','flat');zoomin([.3,5.0,16],[0,4.8,3.2],48,.14)}
];
function race_(){RIB.visible=true;RIB.position.set(0,0,-1.5);[[P(4),-3.9,.6],[P(12),4.2,-3.4],[P(2),-4.2,-3]].forEach((c,i)=>{const g=at(c[0],c[1],c[2],c[1]>0?-1:1);g.set('shut','laugh','up');pose(g,[2.4+.3*Math.sin(t*12+i),0],[2.4+.3*Math.cos(t*12+i),0])})}
function wat(b){WTR.visible=true;reach(b,0,[b.position.x-1.15,2.0,b.position.z+.9]);WTR.position.set(b.position.x-1.2,1.75,b.position.z+1.1);WTR.scale.setScalar(1.5)}
function lad_(){D();LAD.visible=true;LAD.position.set(0,0,.2);LAD.scale.set(1.1,1.0,1);const m=at(K.mia,0,1.0,PI);m.gy=null;m.position.y=4.2;pose(m,[2.6,-.3],[2.5+.2*Math.sin(t*12),-.3]);BIGR.visible=true;BIGR.position.set(0,0,-3.2);BIGR.scale.setScalar(4.6);const b=at(K.bo,0,2.2,PI);b.rotation.y=PI-.9;b.set('half','flat','flat');reach(b,1,[-.5,2.6,.5]);reach(b,0,[.5,2.2,.6]);b.rotation.y=PI-.0;b.position.x=-1.75;b.rotation.y=.75;reach(b,1,[-.55,2.5,.5])}
const BIGR=ROBO[5];
function rain_(){D();sky.material.color.set(0x9fb0d8);sc.fog.color.set(0xa8b6d8);ZLIT.plz={inn:0,hemi:1.5,sun:.9,col:0xc4d2ff,sunc:0xdfe6ff};BEN.visible=true;BEN.position.set(.4,0,-.7);rainOn(0,0,.9)}
function zoeS(){const z=at(K.zoe,-.7,-.2,.1);z.gy=null;z.position.y=.28;z.legs.forEach(l=>l.rotation.x=-1.4);z.set(q%2.2<1.4?'down':'shut','flat','sad');z.H.rotation.x=.2;const b=at(K.bo,1.75,-.1,-.12);b.gy=null;b.position.y=.28;b.legs.forEach(l=>l.rotation.x=-1.4);b.set('half','flat','flat');b.H.rotation.z=.06;return z}
const _r=window.render;window.render=x=>{day();cityDay();_r(x)};
window.CT=CT;window.ready=true;
