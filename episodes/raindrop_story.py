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

def clamp(x): return max(0,min(1,x))
def drippy(x,y,s,t,rot=0,a=1,face=True,smile=1):
    if s<.02 or a<=0: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    c.move_to(0,-120); c.curve_to(30,-70,85,-30,85,25); c.curve_to(85,80,45,110,0,110); c.curve_to(-45,110,-85,80,-85,25); c.curve_to(-85,-30,-30,-70,0,-120); c.close_path()
    g=cairo.LinearGradient(-80,-100,80,110); g.add_color_stop_rgba(0,.55,.85,1,a); g.add_color_stop_rgba(1,.15,.5,.95,a); c.set_source(g); c.fill_preserve(); c.set_source_rgba(.05,.05,.07,a); c.set_line_width(9); c.stroke()
    c.set_source_rgba(1,1,1,.55*a); c.arc(-38,10,14,0,7); c.fill()
    if face:
        for sx in (-1,1): disc(sx*28,15,15,(1,1,1,a),5); disc(sx*28+3,17,7,(.05,.05,.07,a),0)
        c.set_source_rgba(.05,.05,.07,a); c.set_line_width(7); c.arc(0,38,22,.25,math.pi-.25) if smile else c.arc(0,60,18,math.pi+.3,2*math.pi-.3); c.stroke()
    c.restore()
def drops_cloud(t,cx,cy,n=40,spread=300,a=1):
    r=random.Random(2)
    for k in range(n):
        x=cx+r.uniform(-spread,spread)+10*math.sin(t*2+k); y=cy+r.uniform(-spread*.35,spread*.35)+8*math.cos(t*2.3+k)
        disc(x,y,r.uniform(9,16)*a,(.55,.8,1,1),3)
def rain(t,n=60,seed=3,s=1):
    r=random.Random(seed); c.set_line_cap(1)
    for k in range(n):
        x0=r.uniform(0,W); sp=r.uniform(900,1300); y=((t*sp+r.uniform(0,H+200))%(H+200))-100
        c.set_source_rgba(.75,.88,1,.8); c.set_line_width(7*s); c.move_to(x0-y*.12,y); c.line_to(x0-y*.12-9,y+38); c.stroke()
def label(x,y,txt,col,a=1,sz=54):
    if a<=0: return
    c.save(); c.select_font_face('DejaVu Serif',1,0); c.set_font_size(sz*.9); w=c.text_extents(txt)[4]; h=sz*1.5
    for d,al in ((10,.10),(6,.12),(3,.14)):
        c.new_path(); c.rectangle(x-w/2-30-d,y-sz-10-d+10,w+60+2*d,h+2*d); c.set_source_rgba(0,0,0,al*a); c.fill()
    c.new_path(); c.rectangle(x-w/2-30,y-sz-10,w+60,h); c.set_source_rgba(.97,.97,1,.96*a); c.fill()
    c.new_path(); c.rectangle(x-w/2-30,y-sz-10,10,h); c.set_source_rgba(*col,a); c.fill()
    c.move_to(x-w/2,y-4); c.set_source_rgba(.1,.12,.2,a); c.show_text(txt); c.restore()
def path_pt(q): return 150+1650*q, 330+q*510+25*math.sin(q*12)
G=1000
def sc(i,p,t,sp):
    c.new_path(); cs=(sp=='cap'); ps=(sp=='pip')
    def chars(pose='point',cp=None): cap(400,G,t,pose,cs if cp is None else cp,.62); pip(1650,420,t,ps,1.2,-1)
    if i==0:
        x=-200+(560+200)*ease(p/.35); cap(x,G,t,'wave' if p>.35 else 'open',cs); pip(2200-(2200-1650)*ease(p/.4),420-30*math.sin(p*3),t,ps,1.2,-1); drippy(1000,620+20*math.sin(t*3),1.3*ease(p*2),t)
    elif i==1:
        chars('open'); drippy(1000,640+14*math.sin(t*3),1.7,t); qmark(1170,430,1+.1*math.sin(t*5),ease(p*4))
    elif i==2:
        chars(); drops_cloud(t,1050,560,50,360); drippy(1050,520+10*math.sin(t*3),1.0,t); label(1050,900,'A CLOUD IS FULL OF TINY DROPS',(.7,.85,1),ease(p*4),44)
    elif i==3:
        chars('cheer'); rain(t,70,3); drippy(1000,200+ease(p)*620,1.4,t,.15*math.sin(t*6),1,True,0)
    elif i==4:
        chars('open'); rain(t,70,5); drippy(1100,100+ease(p*1.4)*760,1.5,t,.1*math.sin(t*8)); label(1000,980,'WHEEE!',(1,.85,.3),ease(p*5),60)
    elif i==5:
        c.set_source_rgba(.4,.72,.98,.9); c.set_line_width(26); c.set_line_cap(1); c.new_path()
        for k in range(0,101,2):
            x,y=path_pt(k/100); c.line_to(x,y+60)
        c.stroke()
        q=clamp(p*1.15); x,y=path_pt(q); drippy(x,y+30,.9,t,.4); cap(400,G,t,'point',cs,.5)
    elif i==6:
        chars('point'); x=200+1500*ease(p); drippy(x,900+12*math.sin(t*3+x*.01),1.0,t,.1*math.sin(t*3)); label(1000,380,'THE RIVER',(.7,.9,1),ease(p*5),54)
    elif i==7:
        chars('open'); drippy(1000,900+10*math.sin(t*3),1.0,t); qmark(1170,640,1.1,ease(p*4))
    elif i==8:
        cap(400,G,t,'cheer',cs,.62); pip(1650,420,t,ps,1.2,-1); drippy(1000,880+12*math.sin(t*2.5),.6,t); label(1000,400,'THE BIG BLUE SEA',(.5,.8,1),ease(p*5),54)
    elif i==9:
        sun=ease(p*2); disc(300,160,90*sun,(1,.9,.3,1),8)
        for k in range(8):
            a=ease(p*2-k*.05)*(.5+.1*math.sin(t*3+k)); c.set_source_rgba(1,.92,.4,a); c.set_line_width(10); c.set_line_cap(1); c.move_to(300+120*math.cos(k*.5-.2),160+120*math.sin(k*.5-.2)+0); c.line_to(300+400*math.cos(k*.5-.2),160+400*math.sin(k*.5-.2)); c.stroke()
        al=max(.15,1-ease(p*1.2)*.85); drippy(1100,800-ease(p)*520,1.2,t,0,al,True,1)
        label(1000,980,'WATER VAPOUR = INVISIBLE WATER GAS',(1,.9,.5),ease(p*4-1),38); cap(1650,G,t,'point',cs,.5)
    elif i==10:
        chars('cheer'); 
        for k in range(14): x=700+k*60+20*math.sin(t*2+k); y=800-((t*90+k*70)%600); disc(x,y,12,(.8,.9,1,.45),0)
        drippy(1000,500,1.2,t,0,.25)
    elif i==11:
        cap(400,G,t,'point',cs,.5); pip(1650,420,t,ps,1.2,-1)
        q=ease(p*1.3)
        r=random.Random(6)
        for k in range(46):
            tx=1000+r.uniform(-330,330); ty=420+r.uniform(-110,110); sx=tx+r.uniform(-300,300); sy=900+r.uniform(-60,60)
            disc(sx+(tx-sx)*q,sy+(ty-sy)*q,12,(.7,.88,1,1),3)
        label(1000,980,'COLD SKY: VAPOUR TURNS BACK INTO DROPS',(.7,.85,1),ease(p*4),38)
    elif i==12:
        chars('cheer'); drops_cloud(t,1000,520,50,360); drippy(1000,500+8*math.sin(t*3),1.0,t)
    elif i==13:
        cx,cy,R=1000,560,260
        c.set_source_rgba(1,1,1,.9); c.set_line_width(26); c.arc(cx,cy,R,0,2*math.pi*ease(p*1.2)); c.stroke()
        for k,(txt,ang) in enumerate((('SUN: evaporate',-90),('CLOUD: condense',0),('RAIN',90),('RIVER & SEA',180))):
            a=ease(p*4-k*.6); an=math.radians(ang); label(cx+math.cos(an)*(R+10),cy+math.sin(an)*(R+10)+14,txt,(.4,.7,1),a,44)
        drippy(cx+R*math.cos(t*.8),cy+R*math.sin(t*.8),.45,t)
        cap(400,G,t,'point',cs,.5)
    elif i==14:
        for k,(w,d) in enumerate((('EVAPORATE','water turns into vapour'),('CONDENSE','vapour turns into drops'),('CYCLE','goes round and round'))):
            a=ease(p*3-k*.45); label(1000,430+k*220,w,(1,.85,.3),a,72); label(1000,490+k*220,d,(.7,.85,1),a,38)
        cap(400,G,t,'open',cs,.5); pip(1650,520,t,ps,1.0,-1)
    elif i==15:
        chars('open'); label(1000,420,'FIND A CLOUD THAT LOOKS LIKE AN ANIMAL',(1,.85,.3),ease(p*4),40); drippy(1000,700,.8,t)
    else:
        cap(760,G,t,'wave',cs,.62); pip(1230,620,t,ps); drippy(1500,800+10*math.sin(t*3),.6,t)

lines=[('cap',"Hello, explorers! Today Pip and I have a story for you. It is about a little raindrop named Drippy."),
('pip',"A raindrop? Where does Drippy live?"),
('cap',"Drippy lives high up in a fluffy white cloud, together with millions of tiny friends."),
('cap',"One day, the cloud grew heavy and grey. Drippy felt a wiggle, and then whoosh! Down they all fell, as rain."),
('pip',"Wheee! Where did Drippy land?"),
('cap',"Plop! On top of a mountain. Drippy slid down a tiny stream, past rocks and flowers."),
('cap',"The stream joined a bigger stream, and then a wide, shining river. Drippy floated along, giggling all the way."),
('pip',"Where does the river go?"),
('cap',"All the way to the big blue sea! Now Drippy was one tiny drop in a giant ocean."),
('cap',"Then the sun came out, warm and bright. The sun heated the water, and Drippy turned into an invisible gas, called water vapour."),
('pip',"Invisible? Whoa!"),
('cap',"Up, up, up Drippy floated, into the cold sky. There, the vapour cooled down and turned back into tiny drops, and made a new cloud."),
('pip',"So Drippy is back home!"),
('cap',"Yes! This journey is called the water cycle, and it never stops. The water you drink today has travelled around the world many times."),
('cap',"Here are three words to learn. Evaporate, when water turns into vapour. Condense, when vapour turns back into drops. And cycle, something that goes round and round."),
('pip',"Your challenge is to look at the sky today, and find a cloud that looks like an animal!"),
('cap',"Thanks for listening. See you next time!")]
bgs=['r_A.jpg','r_A.jpg|flip','r_A.jpg','r_S.jpg','r_S.jpg|flip','r_B.jpg','r_C.jpg','r_C.jpg|flip','r_D.jpg','r_E.jpg','r_E.jpg|flip','r_A.jpg|flip','r_A.jpg','s_B.jpg','s_B.jpg|flip','r_E.jpg|flip','r_A.jpg']
voices={'cap':('am_michael',1.0,(1,.84,.1)),'pip':('af_heart',1.05,(1,.45,.7))}
build4.build('drippy_the_raindrop',sc,lines,bgs,voices,title=('STORY TIME','Drippy the','Raindrop'),sfx=[(3,.5,'pop'),(5,.8,'pop'),(8,1.0,'ding'),(9,1.5,'ding'),(11,2.5,'pop'),(13,3.0,'ding'),(14,1.5,'ding'),(14,4.0,'ding')])
