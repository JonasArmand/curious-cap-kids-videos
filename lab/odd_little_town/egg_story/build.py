s=open('../scene.js').read(); core=s[:s.index('// ---------- timeline ----------')]; tail=s[s.index("const o2=document"):]
core=core.replace("p=sc)=>{const o=new THREE.Mesh","p=WD)=>{const o=new THREE.Mesh").replace("sc.add(g);","WD.add(g);")
core=core.replace("const M=(c,o={})","let WD=sc;const TOWN=new THREE.Group();sc.add(TOWN);\nconst M=(c,o={})",1)
core=core.replace("const road=mesh","WD=TOWN;\nconst road=mesh",1).replace("for(let i=0;i<9;i++){const h=rnd(20,36)","WD=sc;for(let i=0;i<9;i++){const h=rnd(20,36)",1).replace("const fl=[]","WD=TOWN;const fl=[]",1).replace("// ---------- kids","WD=sc;\n// ---------- kids",1)
open('scene.js','w').write(core+open('eggs_tl.js').read()+tail)
