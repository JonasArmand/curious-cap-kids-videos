import sys,os,json; R=os.environ['CCK_REPO']; sys.path[:0]=[R+'/toon',R]; os.environ['CCK_LAND']='1'
import build4
L=["Today my whole town has to copy me.",
"And I have no idea why.",
"The sign just said, copy Bo. I didn't write that.",
"I scratched my nose. Everybody scratched their nose.",
"I tripped. Everybody tripped.",
"Even the bus.",
"So I danced. Best five minutes of my life.",
"But then I said, stop. And they all said, stop.",
"I ran. They ran. I hid. They hid.",
"But one person wasn't copying me.",
"Leo. The coolest kid in town.",
"He was behind the school. Dancing. Really, really badly.",
"And he had blue paint on his hands.",
"I said, you wrote the sign?",
"He said, everybody copies me. Every day. My shades. My walk.",
"I just wanted one day where nobody was looking.",
"I said, but why me?",
"Because you're the only one who never copied me.",
"So I danced. Even worse than him.",
"And because of the sign, so did everybody else.",
"For one whole day, nobody in my town was cool.",
"Not even Leo. He loved it.",
"I still do the dance.",
"Please don't copy me."]
v,st,en,cp,tot=build4.speak4([('n',x) for x in L],{'n':('am_puck',1.14,(1,1,1))},'v.wav',lead=.1,gap=.18,tail=1.6,extra={2:.1,3:.2,4:.15,5:.3,6:.5,7:.35,8:.25,9:.35,10:.15,11:.5,12:.3,13:.4,14:.4,15:.8,16:.3,17:.9,18:.5,19:.7,20:.3,21:.8,22:.2})
json.dump(dict(S=st,E=en,W=[(a,b,g[h]) for a,b,g,h,_ in cp],T=tot),open('t.json','w')); print([round(x,2) for x in st],round(tot,2))
