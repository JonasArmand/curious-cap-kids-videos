import os; os.environ['CCK_LAND']='1'; os.environ['CCK_SHADE']='1'
import math,random,cairocffi as cairo
import kit, build4
from kit import W,H,c,ease,disc,line,figure,INK
BLK=INK+(1,)
def lerp(a,b,t): return tuple(a[k]+(b[k]-a[k])*t for k in range(3))
GREEN=(.25,.62,.22); ORANGE=(.95,.55,.13); YEL=(.98,.8,.2); RED=(.78,.2,.15)
def leaf(x,y,s,rot,col,alpha=1):
    if s<.02: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.move_to(0,60); c.curve_to(125,-5,75,-135,0,-175); c.curve_to(-75,-135,-125,-5,0,60); c.close_path()
    c.set_source_rgba(*col,alpha); c.fill_preserve(); c.set_source_rgba(.05,.05,.07,alpha); c.set_line_width(9/s if s>.3 else 5/s); c.stroke()
    c.set_source_rgba(1,1,1,.35*alpha); c.set_line_width(6/s if s>.3 else 3/s); c.move_to(0,60); c.line_to(0,-150); c.stroke()
    for k in (-1,1):
        for yy in (-20,-70,-110): c.move_to(0,yy); c.line_to(k*55*(1-abs(yy)/220),yy-35); c.stroke()
    c.restore()
def cap(x,y,t,pose,speak,k=.62,look=0):
    c.save(); c.translate(x,y); c.scale(k,k); figure(0,0,t,pose,look,wow=bool(speak and int(t*8)%2==0)); c.restore()
def pip(x,y,t,speak,k=1.0,look=1,fly=True):
    y+=(14*math.sin(t*3.2) if fly else 0); c.save(); c.translate(x,y); c.scale(k,k)
    # wings
    for s in(-1,1):
        c.save(); c.translate(s*62,0); c.rotate(s*(.5+.5*math.sin(t*14))*(1 if fly else .3)); c.scale(1,.45); c.arc(0,0,48,0,7); c.restore()
        c.set_source_rgb(.2,.45,.9); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    disc(0,0,72,(.35,.62,1,1),9); disc(0,22,48,(.75,.88,1,1),0)
    for s in(-1,1): disc(s*26+look*6,-14,14,(1,1,1,1),6); disc(s*26+look*10,-13,6,(.05,.05,.07,1),0)
    c.move_to(-16+look*6,12); c.line_to(look*6+16,12); c.line_to(look*6,(34 if speak and int(t*8)%2==0 else 26)); c.close_path(); c.set_source_rgb(1,.62,.1); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.set_source_rgb(*INK); c.set_line_width(7); c.move_to(0,-70); c.line_to(0,-98); c.stroke(); disc(0,-102,9,(1,.4,.5,1),5)
    c.restore()
def qmark(x,y,s,a=1):
    c.save(); c.select_font_face('DejaVu Sans',0,cairo.FONT_WEIGHT_BOLD); c.set_font_size(130*s); c.move_to(x,y); c.text_path('?'); c.set_source_rgba(.05,.05,.07,a); c.set_line_width(16*s); c.stroke_preserve(); c.set_source_rgba(1,.9,.2,a); c.fill(); c.restore()
def label(x,y,txt,col,a=1,sz=54):
    if a<=0: return
    c.save(); c.select_font_face('DejaVu Serif',1,0); c.set_font_size(sz*.9); w=c.text_extents(txt)[4]; h=sz*1.5
    for d,al in ((10,.10),(6,.12),(3,.14)):
        c.new_path(); c.rectangle(x-w/2-30-d,y-sz-10-d+10,w+60+2*d,h+2*d); c.set_source_rgba(0,0,0,al*a); c.fill()
    c.new_path(); c.rectangle(x-w/2-30,y-sz-10,w+60,h); c.set_source_rgba(.97,.97,1,.96*a); c.fill()
    c.new_path(); c.rectangle(x-w/2-30,y-sz-10,10,h); c.set_source_rgba(*col,a); c.fill()
    c.move_to(x-w/2,y-4); c.set_source_rgba(.1,.12,.2,a); c.show_text(txt); c.restore()
def falling(t,n=14,seed=1,cols=(ORANGE,YEL,RED),s=.2):
    r=random.Random(seed)
    for k in range(n):
        sp=r.uniform(60,110); x0=r.uniform(0,W); ph=r.uniform(0,6); y=((t*sp+r.uniform(0,H+200))%(H+200))-100
        leaf(x0+60*math.sin(t*1.3+ph),y,s*r.uniform(.8,1.3),t*1.2+ph,r.choice(cols))
def sun_beams(t,p,tx,ty):
    for k in range(7):
        a=ease((p*1.4-k*.05)); x0=120+k*60; c.set_source_rgba(1,.92,.35,.55*a); c.set_line_width(14); c.set_line_cap(1); c.move_to(x0,40); c.line_to(x0+(tx-x0)*a*.9,40+(ty-40)*a*.9); c.stroke()
    c.new_path(); disc(110,70,70,(1,.9,.3,1),8)
G=1000
def sc(i,p,t,sp):
    c.new_path(); cs=(sp=='cap'); ps=(sp=='pip')
    if i==0:
        x=-200+(560+200)*ease(p/.35); cap(x,G,t,'wave' if p>.35 else 'open',cs)
        pip(2200-(2200-1180)*ease(p/.4),620-60*math.sin(p*3),t,ps); falling(t)
    elif i==1:
        leaf(960,640+10*math.sin(t*2),1.9,.25*math.sin(t),ORANGE); pip(1500,480,t,ps,1.4,-1); qmark(1620,380,1+.1*math.sin(t*5),ease(p*4)); cap(420,G,t,'point',False)
    elif i==2:
        cap(560,G,t,'point',cs); pip(1250,700,t,ps); leaf(1580,520,.9,.4*math.sin(t*1.5),ORANGE); falling(t,8,2)
    elif i==3:
        sun_beams(t,p,980,620)
        for k in range(16):
            a=ease(p*3-k*.12); x=380+(k%8)*180+14*math.sin(t*2+k); y=380+(k//8)*300+14*math.cos(t*2.3+k)
            if a>0: disc(x,y,22*a*(1+.2*math.sin(t*5+k)),(.2,.62,.25,1),5)
        label(960,900,'CHLOROPHYLL',(.7,1,.5),ease(p*5)); cap(1560,G,t,'point',cs,.5); 
    elif i==4:
        for k in range(16):
            x=380+(k%8)*180+14*math.sin(t*2+k); y=380+(k//8)*300+14*math.cos(t*2.3+k); disc(x,y,22,(.2,.62,.25,1),5)
        pip(500,700,t,ps,1.3); cap(1560,G,t,'point',False,.5); leaf(1500,480,.7,.2*math.sin(t),GREEN); label(960,900,'GREEN HELPER = GREEN LEAF',(.7,1,.5))
    elif i==5:
        for k in range(18):
            a=ease(p*2.5-k*.07)
            if a>0:
                col=(ORANGE,YEL)[k%2]; x=300+(k%9)*165+20*math.sin(t*2+k); y=300+(k//9)*380+20*math.cos(t*2.2+k); disc(x,y,26*a,col,5)
        label(620,900,'ORANGE',ORANGE,ease(p*4-.5)); label(1320,900,'YELLOW',YEL,ease(p*4-1)); cap(1620,G,t,'open',cs,.5)
    elif i==6:
        # shrinking day, fading green
        sx=300+1300*ease(p); sy=300+420*math.sin(ease(p)*math.pi/2)*0+260*ease(p); disc(sx,sy,80,(1,.85,.3,1),8)
        leaf(1000,700,2.0,.1*math.sin(t),lerp(GREEN,ORANGE,ease(p)))
        label(360,980,'SHORTER, COLDER DAYS',(.9,.95,1),ease(p*5),44); cap(1640,G,t,'point',cs,.5)
        for k in range(10):
            x=(k*213+t*40)%W; y=(k*137+t*90)%H; c.set_source_rgba(1,1,1,.55*ease(p*2)); c.new_path(); c.arc(x,y,5,0,7); c.fill()
    elif i==7:
        for k,(col,x,y) in enumerate(((YEL,560,640),(ORANGE,960,560),(RED,1360,650))):
            a=ease(p*3-k*.5); leaf(x,y+14*math.sin(t*3+k),1.5*a,.3*(k-1)+.1*math.sin(t*3+k),col)
        pip(1650,330,t,ps,1.2); cap(300,G,t,'cheer',False,.55)
    elif i==8:
        falling(t,40,5,(ORANGE,YEL,RED),.3)
        cap(620,G,t,'cheer',cs,.62); pip(1300,650,t,ps)
    elif i==9:
        leaf(960,640+10*math.sin(t*2),1.9,-.2+.2*math.sin(t),RED); pip(1500,480,t,ps,1.4,-1); qmark(1620,380,1+.1*math.sin(t*5),ease(p*4)); cap(420,G,t,'point',False)
    elif i==10:
        leaf(960,680,1.9,.1*math.sin(t),lerp(YEL,RED,ease(p*1.2)))
        disc(300,300,70,(1,.85,.3,1),8); c.set_source_rgb(.9,.92,1); c.new_path(); c.arc(1620,300,62,0,7); c.fill(); disc(1645,285,56,(.55,.45,.8,1),0)
        label(300,450,'SUNNY DAYS',(1,.9,.4),ease(p*4),44); label(1620,450,'COOL NIGHTS',(.8,.85,1),ease(p*4-.6),44); cap(560,G,t,'point',cs,.5); pip(1300,820,t,ps,.9)
    elif i==11:
        cap(300,455,t,'open',False,.42); pip(700,300,t,ps,.9); y=120+(430-120)*ease(p/.8); leaf(1100+80*math.sin(t*2)*(1-ease(p/.8)),y,.7,.4*math.sin(t*2),ORANGE)
    elif i==12:
        cap(260,455,t,'point',cs,.42); pip(660,300,t,ps,.9); lf=max(.15,1-ease(p*1.3)); leaf(1100,470,.7*lf,1.3,lerp(ORANGE,(.35,.22,.1),ease(p*1.3)))
        for k in range(6):
            x=900+k*70; y=600+60*math.sin(t*3+k)+(ease(p-.1)*160); disc(x,y,14,(.85,.65,.45,1),4); disc(x-4,y-3,3,(0,0,0,1),0)
        gh=ease(p*1.1)*260; c.set_source_rgb(.2,.6,.2); c.set_line_width(16); c.set_line_cap(1); c.move_to(1550,470); c.line_to(1550,470-gh); c.stroke()
        if gh>80: leaf(1550-30,470-gh+10,.28,-.6,(.3,.75,.25)); leaf(1550+30,470-gh+30,.28,.6,(.3,.75,.25))
    elif i==13:
        cap(520,G,t,'open',False,.62); pip(1230,600,t,ps); qmark(1330,470,1,ease(p*4))
    elif i==14:
        cap(560,G,t,'point',cs,.62); pip(1250,640,t,ps)
        for k in range(5):
            a=ease(p*3-k*.2); x=1500+k*60; c.set_source_rgb(.15,.45,.25); c.set_line_width(10); c.set_line_cap(1); c.move_to(x,900); c.line_to(x+(k-2)*14,900-260*a); c.stroke()
        label(1560,990,'TOUGH, WAXY NEEDLES',(.75,1,.7),ease(p*4-.5),40)
    elif i==15:
        cap(520,G,t,'open',cs,.62); pip(1500,520,t,ps)
        for k,col in enumerate((YEL,ORANGE,RED,GREEN)):
            a=ease(p*3-k*.5); leaf(760+k*200,520+10*math.sin(t*3+k),.9*a,.2*(k-1.5),col); 
            if a>.3: label(760+k*200,780,str(k+1),(1,1,1),a,60)
    elif i==16:
        cap(520,G,t,'cheer',False,.62); pip(1230+300*math.sin(t*1.5),620+60*math.cos(t*2),t,ps)
    else:
        cap(760,G,t,'wave',cs,.62); pip(1230,620,t,ps); falling(t,10,7,(ORANGE,RED),.18)
lines=[('cap',"Good morning, explorers! Today, Pip and I are going on an autumn adventure."),
('pip',"Cap, look! This leaf was green yesterday, and now it is bright orange. Did someone paint it?"),
('cap',"Great question, Pip! Nobody painted it. The secret is hiding inside the leaf."),
('cap',"In summer, a leaf is full of a green helper called chlorophyll. It catches sunlight, and turns it into food for the tree."),
('pip',"So the leaf looks green because of the green helper?"),
('cap',"Exactly! But hidden underneath, the leaf also holds yellow and orange colours, all summer long."),
('cap',"When autumn comes, the days get shorter and colder. The tree stops making food, and the green helper slowly fades away."),
('pip',"And then the hidden colours finally show up!"),
('cap',"Yes! Yellow, orange, and sometimes even red. It is like a surprise party that was waiting all summer."),
('pip',"Why are some leaves red?"),
('cap',"Some trees make a red, sugary colour in autumn. Sunny days and cool nights make that red extra bright!"),
('pip',"What happens when the leaf falls down?"),
('cap',"It lands on the ground, and tiny helpers in the soil turn it into food, so the tree can grow again. Nothing in nature is wasted!"),
('pip',"Do all trees lose their leaves?"),
('cap',"Not all of them! Pine trees keep their needles all year, because the needles are tough and covered in a waxy coat."),
('cap',"Here is a challenge for you! Next time you go outside, count how many colours of leaves you can find."),
('pip',"I bet I can find five!"),
('cap',"Thanks for exploring with us. See you next time!")]
bgs=['l_A.jpg','l_B.jpg','l_A.jpg|flip','l_C.jpg','l_C.jpg|flip','l_C2.jpg','l_D.jpg','l_B.jpg|flip','l_E.jpg','l_B.jpg','l_E.jpg|flip','l_F.jpg','l_F.jpg|flip','l_H.jpg','l_H.jpg|flip','l_A.jpg|flip','l_G.jpg|flip','l_G.jpg']
voices={'cap':('am_michael',1.0,(1,.84,.1)),'pip':('af_heart',1.05,(1,.45,.7))}
build4.build('why_leaves_change_colour',sc,lines,bgs,voices,title=('AUTUMN ADVENTURE','Why do leaves','change colour?'),sfx=[(1,1.2,'pop'),(3,2.5,'ding'),(5,1.0,'pop'),(7,.8,'ding'),(8,.6,'ding'),(10,2.0,'ding'),(15,3.0,'pop'),(15,4.2,'pop')])
