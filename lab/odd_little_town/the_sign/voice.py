import sys,os,json; R=os.environ['CCK_REPO']; sys.path[:0]=[R+'/toon',R]; os.environ['CCK_LAND']='1'
import build4
L=["Everyone in my town is hopping. If you stop, you freeze.",
"Relax. It's only for today.",
"Every morning at seven, the big sign changes. And whatever it says, that's the rule.",
"Monday. Hide. It didn't say from what.",
"So everybody hid. Even the monster.",
"Tuesday. Shh. The street is asleep.",
"And then, Zoe sneezed.",
"Wednesday. Up is down.",
"Thursday. Swap. This is me, by the way.",
"But nobody knows who writes the sign.",
"So one night, I waited. One minute to seven. Still empty.",
"And then, somebody very tired gave me the brush.",
"So I wrote the nicest thing I could think of. Be kind.",
"It was a disaster. Nobody would go through a door first.",
"So today, I just wrote, hop.",
"The freezing was not my idea."]
v,st,en,cp,tot=build4.speak4([('n',x) for x in L],{'n':('am_puck',1.08,(1,1,1))},'v.wav',lead=.25,gap=.2,tail=1.8,extra={4:.25,6:.85,8:.45,14:.25})
json.dump(dict(S=st,E=en,W=[(a,b,g[h]) for a,b,g,h,_ in cp],T=tot),open('t.json','w')); print([round(x,2) for x in st],round(tot,2))
