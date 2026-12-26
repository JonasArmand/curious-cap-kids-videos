import sys,os,json; R=os.environ["CCK_REPO"]; sys.path[:0]=[R+"/toon",R]; os.environ["CCK_LAND"]="1"
import build4
L=["Today, everybody in my town has a screen over their head.",
"It shows your whole year. Mine is empty.",
"Leo's year was amazing. Obviously.",
"Mia built nine robots. Max won eleven races.",
"Even the dog had a highlight reel.",
"And everybody looked at mine. It just said, no signal.",
"So I went home. The long way.",
"I tried hitting it. I tried turning it off and on.",
"Then I saw Max. Watching his own year. All alone.",
"And I saw his big race. And somebody holding his water.",
"That was me.",
"So I looked at Mia's screen. Somebody was holding the ladder.",
"Me.",
"Zoe's worst day. Somebody was sitting next to her.",
"Also me.",
"I was in everybody's year. Just, in the back.",
"My screen wasn't empty. It was busy. In other places.",
"And then it went, pling.",
"It said one thing. Thank you. From everybody.",
"So if your year looks empty, check your friends' screens.",
"I'm still going to hit mine, though."]
X={0:.25,1:.35,2:.2,3:.2,4:.3,5:.6,6:.3,7:.4,8:.3,9:.3,10:.6,11:.3,12:.5,13:.4,14:.6,15:.5,16:.6,17:.4,18:.9,19:.4}
v,st,en,cp,tot=build4.speak4([("n",x) for x in L],{"n":("am_puck",1.14,(1,1,1))},"v.wav",lead=.1,gap=.18,tail=1.6,extra=X)
json.dump(dict(S=st,E=en,W=[(a,b,g[h]) for a,b,g,h,_ in cp],T=tot),open("t.json","w")); print([round(x,2) for x in st],round(tot,2))
