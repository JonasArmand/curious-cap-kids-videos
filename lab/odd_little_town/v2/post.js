// ---------- finish: contact shadows in creases, soft background, glow, rim light, light grade ----------
// Ideas from the skills threejs-skills (post-processing, fresnel, rim) and blocky-3d-story-video (AO + bloom + grade); own shaders, made cheap for a CPU renderer.
// In story.js: fx({dof:1,ao:1,glow:1}) instead of R.render(sc,cam). look() remembers the focus distance (FOC); pass {focus:n} to override it.
THREE.ShaderLib.lambert.fragmentShader='#ifdef USE_NORMALMAP\n#define SHN .1\n#else\n#define SHN .34\n#endif\n'+THREE.ShaderLib.lambert.fragmentShader.replace('#include <opaque_fragment>',`{vec3 V=normalize(vViewPosition),U=mat3(viewMatrix)*vec3(0.,1.,0.);float nv=max(dot(normal,V),0.),fd=1.-smoothstep(16.,38.,vViewPosition.z),side=1.-smoothstep(.55,.95,dot(normal,U));
 outgoingLight+=smoothstep(.55,1.,1.-nv)*side*fd*(diffuseColor.rgb*.75+.2)*vec3(.72,.88,1.)*.36;
 #if NUM_DIR_LIGHTS > 0
 outgoingLight+=pow(max(dot(normal,normalize(directionalLights[0].direction+V)),0.),46.)*side*fd*(diffuseColor.rgb*.75+.22)*SHN;
 #endif
 }
 #include <opaque_fragment>`);
const GRD={real:{value:0}};
const fx=(()=>{const HF=THREE.HalfFloatType,A=new THREE.WebGLRenderTarget(PW,PH,{type:HF,samples:4});A.depthTexture=new THREE.DepthTexture(PW,PH,THREE.UnsignedIntType);
 const rt=(w,h,type=THREE.UnsignedByteType)=>new THREE.WebGLRenderTarget(w,h,{type,depthBuffer:false}),O1=rt(PW/2,PH/2),O2=rt(PW/2,PH/2),Q=[0,1,2].map(()=>rt(PW/4,PH/4,HF)),G=[0,1].map(()=>rt(PW/4,PH/4,HF));
 const qs=new THREE.Scene(),qc=new THREE.OrthographicCamera(-1,1,1,-1,0,1),qm=new THREE.Mesh(new THREE.PlaneGeometry(2,2));qm.frustumCulled=false;qs.add(qm);
 const C=`varying vec2 u;uniform sampler2D tC,tD,tA,tB,tG;uniform vec4 P;uniform vec2 px;uniform float foc,dof,ao,glow,real;
 float Z(vec2 p){float d=texture2D(tD,p).r;return P.x*P.y/(P.y-d*(P.y-P.x));}
 vec3 pos(vec2 p){float z=Z(p);return vec3((p*2.-1.)*P.zw*z,-z);}
 float coc(float z){return smoothstep(0.,1.,(z-foc)/(foc*1.6+4.))*dof;}`;
 const U={tC:{value:A.texture},tD:{value:A.depthTexture},tA:{value:null},tB:{value:null},tG:{value:null},P:{value:new THREE.Vector4()},px:{value:new THREE.Vector2()},foc:{value:10},dof:{value:1},ao:{value:1},glow:{value:1},real:GRD.real};
 const mk=f=>new THREE.ShaderMaterial({uniforms:U,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:C+f,depthTest:false,depthWrite:false,toneMapped:false});
 const mAO=mk(`void main(){vec3 p=pos(u);if(-p.z>90.){gl_FragColor=vec4(1.);return;}vec2 e=vec2(1./${PW}.,1./${PH}.)*3.;vec3 a1=pos(u+vec2(e.x,0.))-p,a2=p-pos(u-vec2(e.x,0.)),b1=pos(u+vec2(0.,e.y))-p,b2=p-pos(u-vec2(0.,e.y));vec3 n=normalize(cross(abs(a1.z)<abs(a2.z)?a1:a2,abs(b1.z)<abs(b2.z)?b1:b2));vec2 g=mod(floor(gl_FragCoord.xy),4.);float a=mod((g.x*4.+g.y)*7.,16.)/16.*6.2832,s=0.,R=.95;
  for(int i=0;i<11;i++){float k=(float(i)+.5)/11.,an=a+float(i)*2.39996;vec2 o=vec2(cos(an),sin(an))*sqrt(k)*R/(-p.z)/P.zw*.5;vec3 v=pos(u+o)-p;float d=dot(v,v);s+=max(0.,dot(v,n)-.012*-p.z*.12-.02)/(d+.06)*smoothstep(R*R*2.2,0.,d);}
  gl_FragColor=vec4(vec3(clamp(1.-s*.17,0.,1.)),1.);}`);
 const mBl=mk(`void main(){float z=Z(u),s=0.,w=0.;for(int x=-2;x<2;x++)for(int y=-2;y<2;y++){vec2 q=u+vec2(float(x),float(y))*px;float k=exp(-abs(Z(q)-z)*3.)+1e-4;s+=texture2D(tA,q).r*k;w+=k;}gl_FragColor=vec4(vec3(s/w),1.);}`);
 const mQ=mk(`void main(){vec4 s=vec4(0.);for(int x=0;x<2;x++)for(int y=0;y<2;y++){vec2 q=u+(vec2(float(x),float(y))-.5)*px*.5;float c=coc(Z(q));s+=vec4(min(texture2D(tC,q).rgb,1.6),1.)*max(c,.0005);}gl_FragColor=s*.25;}`);
 const mG=mk(`void main(){vec3 s=vec3(0.);for(int x=0;x<2;x++)for(int y=0;y<2;y++){vec3 c=texture2D(tC,u+(vec2(float(x),float(y))-.5)*px*.5).rgb;s+=min(c,4.)*smoothstep(.95,1.5,max(c.r,max(c.g,c.b)));}gl_FragColor=vec4(s*.25,1.);}`);
 const disc=(r,k=0)=>mk(`void main(){float m=${k?'mix(.12,1.,coc(Z(u)))':'1.'};vec4 s=texture2D(tB,u);for(int i=1;i<16;i++){float a=float(i)*2.39996;s+=texture2D(tB,u+vec2(cos(a),sin(a))*sqrt(float(i)/15.)*${r}*m*px);}gl_FragColor=s/16.;}`),mD=disc('4.6',1),mD2=disc('1.7',1),mGb=disc('16.'),mGb2=disc('6.');
 const mF=mk(`void main(){vec3 c=texture2D(tC,u).rgb;float a=mix(1.,texture2D(tA,u).r,ao);c*=mix(vec3(.30,.26,.42),vec3(1.),a);vec4 b=texture2D(tB,u);float k=coc(Z(u));c=mix(c,b.rgb/max(b.a,1e-5),smoothstep(.015,.12,k));c+=texture2D(tG,u).rgb*.5*glow;
  if(real>.5){vec3 h=.62+.38*(1.-exp(-(c-.62)/.38));c=mix(c,h,step(.62,c));}
  c=linearToOutputTexel(vec4(c,1.)).rgb;c=clamp(c,0.,1.);c=pow(c,vec3(.95));c=mix(c,c*c*(3.-2.*c),.16);float y=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(y),c,1.07);vec2 d=u-.5;c*=1.-.13*smoothstep(.12,.55,dot(d,d));gl_FragColor=vec4(c,1.);}`);
 const go=(m,to,w,h,a,b,g)=>{U.tA.value=a||null;U.tB.value=b||null;U.tG.value=g||null;U.px.value.set(1/w,1/h);qm.material=m;R.setRenderTarget(to);R.render(qs,qc)};
 return(o={})=>{const f=o.focus??FOC;U.foc.value=Math.max(f*1.12,f+2.2);U.dof.value=(o.dof??1)*.8;U.ao.value=o.ao??1;U.glow.value=o.glow??1;const t=Math.tan(cam.fov*Math.PI/360);U.P.value.set(cam.near,cam.far,t*PW/PH,t);
  R.setRenderTarget(A);R.render(sc,cam);const q=PW/4,k=PH/4;const as=R.shadowMap.autoUpdate;R.shadowMap.autoUpdate=false;
  go(mAO,O1,PW/2,PH/2);go(mBl,O2,PW/2,PH/2,O1.texture);go(mQ,Q[0],q,k);go(mD,Q[1],q,k,0,Q[0].texture);go(mD2,Q[2],q,k,0,Q[1].texture);go(mG,G[0],q,k);go(mGb,G[1],q,k,0,G[0].texture);go(mGb2,G[0],q,k,0,G[1].texture);
  go(mF,null,PW,PH,O2.texture,Q[2].texture,G[0].texture);R.shadowMap.autoUpdate=as}})();
