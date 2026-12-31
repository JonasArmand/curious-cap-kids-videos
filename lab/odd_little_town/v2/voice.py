import sys,os,json; R=os.environ['CCK_REPO']; sys.path[:0]=[R+'/toon',R]; os.environ['CCK_LAND']='1'
import build4
L=["This is my town. It is a normal town.", "Max found a pancake. But Mia found a bigger one.", "So we had to go to school. Now Leo has a monster."]
v,st,en,cp,tot=build4.speak4([('n',x) for x in L],{'n':('am_puck',1.08,(1,1,1))},'v.wav',lead=.25,gap=.2,tail=1.3)
json.dump(dict(S=st,E=en,W=[(a,b,g[h]) for a,b,g,h,_ in cp],T=tot,voice='draft'),open('t.json','w')); print([round(x,2) for x in st],round(tot,2))
