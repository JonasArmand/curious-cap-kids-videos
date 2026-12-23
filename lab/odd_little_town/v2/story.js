// sets:
// stage
// TEMPLATE, 5 shots that show how it is written. Replace all of it. Every shot 0.8-3 s, cut on the word.
const CT=[0,S[1]-.1,w('BUT',1)-.08,S[2]-.1,w('NOW',2)-.08,1e9];
const SHOT=[
()=>{crowd(8,12);const g=bo(1.4,4.6,-.1);if(q>.5)pose(g,[.2],[1.5]);shot([1,3.6,13.4],[1,3.5,12.2],[.75,3.1,3])},
()=>{zn='kit';const g=at(K.max,0,3.3,0);g.set('wide','grin','up');take(g,q-.3);pose(g,[1.2],[1.2+.2*Math.sin(t*9)]);zoomin([.9,4.2,13],[0,3.1,3],44)},
()=>{zn='kit';const m=at(K.mia,-1.5,3.2,.2);m.set('shut','laugh','up');hop(m,q-.15);const g=bo(1.5,3.6,-.3,'left');zoomin([.2,3.9,14],[0,3,3],46)},
()=>{zn='cls';SEAT.forEach((s,i)=>{const g=at([K.mia,P(3),K.max,P(8),P(12),K.zoe,P(15),P(9),K.leo][i],s.position.x,s.position.z+.05,Math.PI,.32);g.legs.forEach(l=>l.rotation.x=-1.45)});at(K.teach,-2,-6.4,0).set('open','talk','mad');shot([-1,6,10.5],[-1.5,5.5,8.6],[-1.8,3.2,-6])},
()=>{at(MO,0,-16);MO.mood('happy',t);const l=at(K.leo,-2.2,3,.25);l.set('open','grin','up');take(l,q-.2);burst([-2.2,4.2,3.6],q-.28,.8);sh=.12*Math.exp(-Math.max(0,q-.28)*8)*(q>.28);bo(1.7,3.6,-.2,'half','smile','flat');zoomin([0,3.2,15],[0,4.6,-4],52)}];
window.CT=CT;window.ready=true;
