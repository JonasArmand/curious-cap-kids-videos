import sys,os,json; R='/home/claude/curious-cap-kids-videos'; sys.path[:0]=[R+'/toon',R]; os.environ['CCK_LAND']='1'
import build4
L=["In this town, hats grow out of your head!","Water them every day, and they grow bigger and bigger.","Mia grew a party hat. And Max grew a top hat, taller than his house!","But Bo? Bo only had one tiny leaf. And everybody laughed.","So every single night, Bo watered it anyway. Day ten. Day fifty. Day one hundred.","Nothing happened. Until one night, the ground began to shake.","In the morning, Bo had a giant tree on his head!","Then came the big storm. And every hat flew away. Except one.","The whole town hid under Bo's tree. And the next day, guess who came to water it?","Everybody!"]
v,st,en,cp,tot=build4.speak4([('n',x) for x in L],{'n':('am_puck',1.08,(1,1,1))},'v.wav',lead=.25,gap=.28,tail=1.5)
json.dump(dict(S=st,E=en,W=[(a,b,g[h]) for a,b,g,h,_ in cp],T=tot),open('t.json','w')); print([round(x,2) for x in st],round(tot,2))
