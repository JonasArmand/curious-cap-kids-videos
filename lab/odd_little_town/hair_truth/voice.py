import sys,os,json; R=os.environ['CCK_REPO']; sys.path[:0]=[R+'/toon',R]; os.environ['CCK_LAND']='1'
import build4
L=["Today, everybody's hair in my town shows how they feel. And mine isn't moving.",
"It started at seven. The sign said, your hair tells the truth.",
"At first, it was great.",
"Leo said, I'm not scared of dogs. His hair was.",
"Our teacher said, what a beautiful drawing. Her hair said, no.",
"Zoe saw the last donut. And her hair made a heart.",
"Everybody laughed. Until somebody said, wait. Why is Bo's hair not doing anything?",
"They all looked at me. Nothing. Not one spike.",
"And that was bad. Because that morning, my best friend told me something.",
"Max said, I'm moving away.",
"His hair was hanging down like wet spaghetti.",
"And mine did nothing.",
"He looked at it for a long time. Then he said, okay. And he left.",
"So now everybody knew. I don't feel anything.",
"I went up on the roof. It got dark.",
"The thing is, I know why it doesn't move.",
"It's the headphones. I never take them off.",
"Because when I do, it's not nothing. It's everything. All at once.",
"So I took them off.",
"And I walked through my whole town like that.",
"Happy. Sad. Angry. Scared. Everybody could see it.",
"I knocked on Max's door. And I said, I don't want you to move.",
"He looked at my hair. And he started to cry. And then he started to laugh.",
"He said, Bo. I'm moving two streets away.",
"So yeah. That's why I wear headphones."]
v,st,en,cp,tot=build4.speak4([('n',x) for x in L],{'n':('am_puck',1.06,(1,1,1))},'v.wav',lead=.25,gap=.22,tail=1.7,extra={0:.3,3:.35,4:.45,5:.4,7:.5,9:.6,11:.7,12:.7,13:.3,14:.6,17:.4,18:2.1,19:.4,20:.4,21:.6,22:.3,23:.9})
json.dump(dict(S=st,E=en,W=[(a,b,g[h]) for a,b,g,h,_ in cp],T=tot),open('t.json','w')); print([round(x,2) for x in st],round(tot,2))
