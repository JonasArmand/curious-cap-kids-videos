from kit import *
def grass(i,p,t):
    g=1680
    if i==0: figure(-200+(W*.36+200)*ease(p/.35),g,t,'wave' if p>.3 else 'open',1)
    elif i==1:
        for n,col in enumerate([(1,.2,.2),(1,.55,.1),(1,.88,.1),(.2,.85,.3),(.25,.55,1),(.6,.3,.9)]):
            wave((1010,680),(330+n*110,1620),18,100,col,t*9,ease((p-.08*n)/.45))
        figure(190,g,t,'point',1)
    elif i==2:
        for n in range(9):
            x=420+(n%3)*230+30*math.sin(t*2+n); y=780+(n//3)*250+22*math.cos(t*2.4+n)
            a=ease((p-.05*n)/.25)
            if a>0:
                disc(x,y,78*a,(.3,.85,.25,1),11)
                for s in(-1,1): disc(x+s*26*a,y-10*a,9*a,(.05,.05,.07,1),0)
                c.new_path(); c.arc(x,y+8*a,30*a,.2*math.pi,.8*math.pi); c.set_source_rgb(.05,.05,.07); c.set_line_width(8); c.stroke()
        figure(190,g,t,'point',1)
    elif i==3:
        leaf=(720,1180)
        wave((260,680),leaf,28,150,(1,.3,.2),t*8,ease(p/.4)); wave((1040,680),leaf,28,62,(.25,.6,1),t*13,ease((p-.15)/.4))
        disc(leaf[0],leaf[1],150+8*math.sin(t*6),(.3,.85,.25,1),14)
        for s in(-1,1): disc(leaf[0]+s*50,leaf[1]-20,17,(.05,.05,.07,1),0)
        disc(leaf[0],leaf[1]+55,34,(.25,.04,.05,1),8)
        figure(200,g,t,'open',1)
    else:
        figure(300,g,t,'cheer',0)
        wave((950,1650),(360,1240),24,100,(.2,.95,.3),t*9,ease(p/.45))
P='Image generation_12_21_'
V={'why_is_grass_green':(grass,
 ["Why is grass green? Let's find out!","Sunlight is made of many colours.","Grass has tiny helpers called chlorophyll.","They soak up red and blue light to make food.","Green bounces back to your eyes. So grass looks green!"],
 [('1'+P+'1627_01',1),('5'+P+'1630_01',1),(P+'1630_01',1),(P+'1630_01',1.5),('1'+P+'1627_01',1.35)])}
for name,(scene,texts,imgs) in V.items():
    build(name,scene,texts,[(f+'.jpg',z) for f,z in imgs])
