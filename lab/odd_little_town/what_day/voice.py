import sys,os,json; R=os.environ["CCK_REPO"]; sys.path[:0]=[R+"/toon",R]; os.environ["CCK_LAND"]="1"
import build4
L=["Nobody in my town knows what day it is.",
"It happens every year. Right after Christmas.",
"Max went to school. It was closed.",
"Zoe had breakfast. At midnight.",
"My teacher says happy birthday to everybody. Just in case.",
"Even the sign gave up.",
"But one person knew exactly what day it was.",
"The tiny old lady at the bus stop.",
"I said, how do you know?",
"She said, I'm counting. My sister comes on Saturday.",
"And I said, great. When is Saturday?",
"And she said, it was yesterday.",
"The bus came. And nobody got out.",
"So I ran to the sign. And I climbed up.",
"And I painted one word. Yesterday.",
"And because nobody knew what day it was, everybody believed it.",
"So we had yesterday again. The whole town came to the bus stop.",
"With soup. And seventeen chairs.",
"And then the bus came. One day late.",
"She said, sorry. I didn't know what day it was."]
X={0:.25,1:.2,2:.25,3:.25,4:.3,5:.3,6:.3,7:.3,8:.3,9:.3,10:.5,11:.9,12:.9,13:.3,14:.6,15:.4,16:.3,17:.6,18:.5}
v,st,en,cp,tot=build4.speak4([("n",x) for x in L],{"n":("am_puck",1.14,(1,1,1))},"v.wav",lead=.1,gap=.18,tail=1.6,extra=X)
json.dump(dict(S=st,E=en,W=[(a,b,g[h]) for a,b,g,h,_ in cp],T=tot),open("t.json","w")); print([round(x,2) for x in st],round(tot,2))
