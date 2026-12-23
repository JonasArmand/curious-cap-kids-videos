import sys,os,json; R=os.environ['CCK_REPO']; sys.path[:0]=[R+'/toon',R]; os.environ['CCK_LAND']='1'
import build4
L=["My whole town is hiding today. And nobody will tell me from what.",
"The sign said, hide. So they did. In three seconds.",
"I found the baker first. He was inside a bread.",
"I said, what are we hiding from? He said, it has very big feet.",
"Leo was in the mailbox. He said, it has teeth.",
"Mia was behind a tree. She said, it has two heads.",
"The monster was behind the same tree. He just shook.",
"But here's the thing. Not one of them had ever seen it.",
"And then it got dark. And I was still outside. Alone.",
"Step. Step. Step.",
"Something was coming. Very, very slowly.",
"I ran. There was no room left anywhere.",
"So I stood behind a lamp post. And I held my breath.",
"It stopped. Right in the middle of the square.",
"And then I heard it. It was counting.",
"Nine hundred ninety-nine thousand, nine hundred ninety-eight.",
"I looked. It was a tiny old lady. In very big slippers. With her hands over her eyes.",
"She started this game when she was six. Hide and seek.",
"And one by one, all the others went home for dinner.",
"Nobody told her.",
"So she just kept counting. For eighty years.",
"One million. Ready or not. Here I come.",
"It was so quiet. Everybody heard it. Nobody knew what to say.",
"So I sneezed. On purpose.",
"She turned around. Found you!",
"And she laughed like she was six.",
"Then Leo coughed. Mia waved. The monster stepped out from behind his tree.",
"She found all of us. It took four minutes.",
"And tomorrow, it's my turn to count."]
SP={9:.8,15:.95,21:.92,19:.95}
v,st,en,cp,tot=build4.speak4([('s%d'%i,x) for i,x in enumerate(L)],{'s%d'%i:('am_puck',1.06*SP.get(i,1),(1,1,1)) for i in range(len(L))},'v.wav',lead=.25,gap=.22,tail=1.8,extra={0:.3,1:.5,3:.3,4:.2,5:.2,6:.5,7:.4,8:.6,9:.5,10:.3,12:.9,13:.9,14:.4,15:.5,16:.6,18:.6,19:1.1,20:.7,21:.8,22:.7,23:.8,24:.5,25:.6,26:.4,27:.4})
json.dump(dict(S=st,E=en,W=[(a,b,g[h]) for a,b,g,h,_ in cp],T=tot),open('t.json','w')); print([round(x,2) for x in st],round(tot,2))
