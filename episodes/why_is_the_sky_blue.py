import random
from kit import *
RB=[(1,.2,.2),(1,.55,.1),(1,.88,.1),(.2,.85,.3),(.25,.55,1),(.6,.3,.9)]
def sc(i,p,t):
    g=1680
    if i==0: figure(-200+(W*.36+200)*ease(p/.35),g,t,'wave' if p>.3 else 'open',1)
    elif i==1:
        for n,col in enumerate(RB): wave((540,640),(180+n*140,1560),16,110,col,t*9,ease((p-.07*n)/.45))
        figure(200,g,t,'point',1)
    elif i==2:
        r=random.Random(5)
        for n in range(70):
            x=r.uniform(40,1040)+18*math.sin(t*1.6+n); y=r.uniform(700,1500)+18*math.cos(t*1.9+n*2); a=ease((p-n*.004)/.2)
            if a>0: disc(x,y,9*a,(1,1,1,.95),3)
        figure(200,g,t,'open',1)
    elif i==3:
        r=random.Random(9)
        wave((900,640),(160,1500),8,160,(1,.3,.2),t*8,ease(p/.4))
        for n in range(26):
            bx=900-n*30; by=640+n*33
            x=r.uniform(80,1000)+60*math.sin(t*3+n); y=r.uniform(720,1500)+60*math.cos(t*2.6+n); a=ease((p-.1-n*.01)/.2)
            if a>0: disc(x,y,16*a,(.2,.5,1,1),4)
        figure(200,g,t,'point',1)
    else:
        figure(300,g,t,'cheer',0)
        for n in range(8): disc(120+n*120+30*math.sin(t*3+n),700+80*math.sin(t*2+n*2),14,(.25,.55,1,.9),3)
T=["Have you ever wondered why the sky is blue? Let's find out!",
"Sunlight looks white, but it is really made of every colour of the rainbow.",
"On its way down, it travels through the air, which is full of tiny, tiny specks.",
"Red light zooms straight through, but blue light bounces off the specks and scatters all across the sky.",
"So when you look up, blue light is coming from everywhere, and that is why the sky looks blue!"]
import build3
build3.build('why_is_the_sky_blue',sc,T,[f'{k}.jpg' for k in (1,2,3,4,5)],
 cam=[(1.12,1.2,.3),(1.1,1.22,.8),(1.12,1.2,-1),(1.25,1.12,.6),(1.2,1.12,.2)],sky_scenes={0,2,3,4},
 sfx=[(1,1.0,'ding'),(3,1.6,'pop'),(3,2.0,'pop'),(3,2.4,'pop'),(4,3.4,'ding'),(4,4.0,'ding')])
