// sets: button sign town hair hop swap copy day shade real snowy sea
// stage
const CT=[0,10,20,30,1e9];
const V=(x,y,z)=>new THREE.Vector3(x,y,z);
const BGP=zone();ZONE.bgp=BGP;ZLIT.bgp={inn:1,hemi:2.35,sun:1.7};const bgT=(a,b)=>tex(1024,1024,(g,w,h)=>{const q=g.createRadialGradient(w/2,h*.46,40,w/2,h*.46,h*.62);q.addColorStop(0,a);q.addColorStop(1,b);g.fillStyle=q;g.fillRect(0,0,w,h);g.save();g.translate(w/2,h*.46);g.fillStyle='rgba(255,255,255,.13)';for(let i=0;i<12;i++){g.rotate(Math.PI/6);g.beginPath();g.moveTo(0,0);g.lineTo(-90,900);g.lineTo(90,900);g.fill()}g.restore()});
const BG1=mesh(new THREE.PlaneGeometry(26,26),new THREE.MeshBasicMaterial({map:bgT('#ffe98a','#ff9d2e')}),0,3,-5,BGP),BG2=mesh(new THREE.PlaneGeometry(26,26),new THREE.MeshBasicMaterial({map:bgT('#ffb3dc','#8a4dff')}),0,3,-5,BGP);BG1.receiveShadow=BG2.receiveShadow=false;
const me=(e,m,b)=>{const g=at(K.bo,0,0,.16);g.set(e,m,b);g.H.rotation.z=.07;g.H.rotation.y=-.08;pose(g,[.25,-.1],[.25,-.1]);return g};
const cm=()=>look(V(.15,3.75,9.6),V(0,3.55,0),36);
const SHOT=[
()=>{zn='bgp';mood(null);BG2.visible=false;me('half','grin','flat');cm()},
()=>{zn='bgp';mood(null);BG1.visible=false;me('half','grin','flat');cm()},
()=>{plz();mood('day');SNG.visible=false;const g=me('half','grin','flat');cm();fxo={dof:1}},
()=>{zn='bgp';mood(null);BG2.visible=false;const g=me('half','smile','up');pose(g,[.25,-.1],[2.35,-.35]);cm()}];
const _r=window.render;window.render=x=>{day();mood(null);LMPq.l.intensity=0;_r(x)};
window.CT=CT;window.ready=true;
