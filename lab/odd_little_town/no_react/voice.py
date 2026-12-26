import sys,os,json; R=os.environ["CCK_REPO"]; sys.path[:0]=[R+"/toon",R]; os.environ["CCK_LAND"]="1"
import build4
L=["Today, nobody in my town is allowed to react.",
"A whale fell on the square. Everybody said, nice.",
"The sign said, stay cool. All day.",
"So Max won the big race. Nobody clapped.",
"Leo walked into a lamp post. Nobody laughed.",
"My teacher turned into a chicken. Okay.",
"And honestly? I was great at it. This is my normal face.",
"But then Mia came. She had built something. For a whole year.",
"It was a machine that makes stars.",
"Real ones. Tiny. Warm.",
"And everybody looked at it. And everybody said, nice.",
"She said, oh. And she turned it off.",
"I know Mia. She never says, oh.",
"And I touched my face. Still nothing.",
"So I did something I never do.",
"I screamed. That is the best thing I have ever seen!",
"Then Max clapped. Then Zoe cried. Then everybody went crazy.",
"Even the whale.",
"It turns out, nobody was cool. We were all just waiting for someone to go first.",
"Mia gave me one of the stars.",
"I said, nice. But I said it with my whole face."]
X={0:.25,1:.3,2:.1,3:.3,4:.25,5:.35,6:.4,7:.3,8:.25,9:.6,10:.5,11:.8,12:.5,13:.6,14:.6,15:.4,16:.3,17:.5,18:.5,19:.3}
v,st,en,cp,tot=build4.speak4([("n",x) for x in L],{"n":("am_puck",1.14,(1,1,1))},"v.wav",lead=.1,gap=.18,tail=1.6,extra=X)
json.dump(dict(S=st,E=en,W=[(a,b,g[h]) for a,b,g,h,_ in cp],T=tot),open("t.json","w")); print([round(x,2) for x in st],round(tot,2))
