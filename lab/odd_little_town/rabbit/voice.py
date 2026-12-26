import sys,os,json; R=os.environ["CCK_REPO"]; sys.path[:0]=[R+"/toon",R]; os.environ["CCK_LAND"]="1"
import build4
L=["There's a giant rabbit in my town. And he won't listen.",
"He sat down on the main road. On Monday.",
"We said, please move. Nothing.",
"Max used a megaphone. Nothing.",
"The fire truck did the siren. He closed his eyes.",
"Zoe screamed. That broke two windows.",
"So everybody decided. He's just rude.",
"And every day, we got louder. And he got smaller.",
"Not really smaller. Just, flatter.",
"That night I couldn't sleep. So I went out there.",
"It was so quiet. And his ears went up.",
"His ears are longer than my house.",
"Then I understood.",
"He could hear everything. He could hear snow.",
"And we had been shouting at him. For a week.",
"So I whispered. Hi.",
"And he turned around.",
"I whispered, are you okay? And he put one ear around me.",
"Now my whole town whispers. Even the fire truck.",
"He moved off the road, by the way.",
"All we had to say was please. Really, really quietly."]
X={0:.25,2:.2,3:.25,4:.25,5:.25,6:.35,8:.5,9:.3,10:.4,11:.4,12:.5,13:.4,14:.8,15:.8,16:.8,17:.9,18:.3,19:.3}
v,st,en,cp,tot=build4.speak4([("n",x) for x in L],{"n":("am_puck",1.14,(1,1,1))},"v.wav",lead=.1,gap=.18,tail=1.6,extra=X)
json.dump(dict(S=st,E=en,W=[(a,b,g[h]) for a,b,g,h,_ in cp],T=tot),open("t.json","w")); print([round(x,2) for x in st],round(tot,2))
