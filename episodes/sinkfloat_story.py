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
TX,TY,TW,TH=1000,560,640,360   # tank centre x, water surface y, width, height
def table():
    c.set_source_rgb(.62,.42,.25); c.rectangle(TX-420,TY+TH+10,840,34); c.fill()
    c.set_source_rgb(.45,.3,.17)
    for x in (TX-380,TX+350): c.rectangle(x,TY+TH+44,36,130); c.fill()
def obj(kind,x,y,s=1,rot=0):
    if s<.02: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if kind=='stone':
        c.move_to(-60,25); c.curve_to(-70,-20,-30,-50,15,-45); c.curve_to(60,-40,75,0,55,28); c.curve_to(30,42,-30,42,-60,25); c.close_path(); col=(.5,.5,.55)
    elif kind=='apple':
        c.arc(0,0,50,0,7); col=(.85,.15,.15)
    elif kind=='coin':
        c.arc(0,0,42,0,7); col=(.95,.75,.15)
    elif kind=='cork':
        c.rectangle(-30,-48,60,96); col=(.8,.6,.35)
    elif kind=='clay':
        c.arc(0,0,52,0,7); col=(.85,.4,.25)
    elif kind=='boat':
        c.move_to(-95,-25); c.line_to(95,-25); c.curve_to(85,40,40,52,0,52); c.curve_to(-40,52,-85,40,-95,-25); c.close_path(); col=(.85,.4,.25)
    c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
    if kind=='apple':
        c.move_to(0,-48); c.line_to(6,-78); c.set_line_width(8); c.stroke(); c.save(); c.translate(26,-70); c.rotate(-.5); c.scale(1,.5); c.arc(0,0,24,0,7); c.restore(); c.set_source_rgb(.3,.7,.25); c.fill()
    if kind=='coin':
        c.arc(0,0,26,0,7); c.set_source_rgba(.6,.4,.05,.7); c.set_line_width(5); c.stroke()
    if kind=='boat':
        c.arc(0,-25,95,0,0); 
    c.restore()
def tank(drop=None,p=0,t=0,sink=True,speak_label=None):
    """draw table + tank + falling object + water. drop=kind or None"""
    table()
    c.set_source_rgba(.75,.88,.95,.35); c.rectangle(TX-TW/2,TY-80,TW,TH+80); c.fill()
    if drop:
        f=ease(clamp((p-.2)/.3)); y=TY-340+(340)*f if p<.5 else None
        sc_=1.0
        if p<.5:
            y=TY-340+340*f
            yy=y-10
        else:
            m=ease(clamp((p-.5)/.35))
            if sink: yy=TY-10+ (TH-90)*m
            else: yy=TY-30+5*math.sin(t*3)
        xx=TX+(8*math.sin(t*2) if (not sink and p>.5) else 0)
        obj(drop,xx,yy,1.0,(.2*math.sin(t*2) if not sink and p>.5 else .6*f))
        if .45<p<.75:
            for k in range(10):
                a=(p-.45)/.3; px=TX+(k-4.5)*34*(1+a); py=TY-120*math.sin(a*math.pi)*(1+(k%3)*.3)
                disc(px,py,7*(1-a)+2,(.85,.95,1,1),0)
    # water
    c.set_source_rgba(.2,.55,.9,.55); c.move_to(TX-TW/2,TY)
    for xx in range(0,TW+1,20): c.line_to(TX-TW/2+xx,TY+6*math.sin(t*3+xx*.04))
    c.line_to(TX+TW/2,TY+TH); c.line_to(TX-TW/2,TY+TH); c.close_path(); c.fill()
    c.set_source_rgb(.85,.93,1); c.set_line_width(10); c.rectangle(TX-TW/2,TY-80,TW,TH+80); c.stroke()
def verdict(txt,col,a):
    if a>0: label(TX,TY-150,txt,col,a,70)
def guess(txt,a):
    if a>0: label(1470,730,txt,(1,.6,.9),a,38)
G=1000
STONE,APPLE,COIN,CORK,CLAY=0,0,0,0,0
def sc(i,p,t,sp):
    c.new_path(); cs=(sp=='cap'); ps=(sp=='pip')
    def chars(pose='point',cp=None,k=.62):
        cap(330,G,t,pose,cs if cp is None else cp,k); pip(1650,560,t,ps,1.2,-1)
    if i==0:
        x=-200+(560+200)*ease(p/.35); cap(x,G,t,'wave' if p>.35 else 'open',cs); pip(2200-(2200-1650)*ease(p/.4),560-40*math.sin(p*3),t,ps,1.2,-1)
    elif i==1:
        chars(); tank(None,p,t); qmark(1760,430,1+.1*math.sin(t*5),ease(p*4))
    elif i==2:
        chars(); tank('stone',p*.15,t)
    elif i==3:
        chars('open'); tank('stone',p*.15,t); guess('PIP SAYS: SINK',ease(p*4))
    elif i==4:
        chars('cheer'); tank('stone',p,t,True); verdict('SINK!',(.9,.5,.4),ease(p*4-1.6))
    elif i==5:
        chars(); tank('apple',p*.15,t,False); guess('PIP SAYS: FLOAT',ease(p*4))
    elif i==6:
        chars('cheer'); tank('apple',.1+p*.9,t,False); verdict('FLOAT!',(.5,.85,.5),ease(p*4-1.4))
    elif i==7:
        chars(); tank('coin',p*.15,t,True); guess('PIP SAYS: FLOAT',ease(p*4))
    elif i==8:
        chars('open'); tank('coin',.05+p*.95,t,True); verdict('SINK!',(.9,.5,.4),ease(p*4-1.2)); guess('SMALL DOES NOT MEAN LIGHT',ease(p*3-1.5))
    elif i==9:
        chars(); tank('cork',.05+p*.95,t,False); guess('PIP SAYS: FLOAT',ease(p*5)); verdict('FLOAT!',(.5,.85,.5),ease(p*4-2.3))
    elif i==10:
        for k,(kind,x) in enumerate((('stone',420),('coin',700),('apple',1220),('cork',1500))):
            a=ease(p*3-k*.35); obj(kind,x,520+14*math.sin(t*3+k),1.5*a,.15*math.sin(t*2+k))
        label(560,760,'HEAVY FOR ITS SIZE = SINK',(.9,.5,.4),ease(p*4-.6),44); label(1400,760,'LIGHT FOR ITS SIZE = FLOAT',(.5,.85,.5),ease(p*4-1.2),44)
        label(960,330,'DENSITY',(1,.85,.3),ease(p*5-2),70)
        cap(960,G,t,'point',cs,.5)
    elif i==11:
        chars('open'); table(); obj('boat',TX,TY+10,2.4,.05*math.sin(t*2)); qmark(1760,430,1,ease(p*4)); label(TX,TY+260,'A HUGE STEEL SHIP',(.7,.85,1),ease(p*4),50)
    elif i==12:
        chars('point'); disc(TX,640,230,(.97,.98,1,1),0); obj('boat',TX,660,1.7,.05*math.sin(t*2))
        for k in range(8):
            a=ease(p*3-k*.12); disc(TX-170+k*48,560-60*a,10*a,(.7,.9,1,1),3)
        label(TX,940,'AIR INSIDE = LIGHTER OVERALL',(.7,.85,1),ease(p*4),44)
    elif i==13:
        chars(); tank('clay',p*.15,t,True); guess('A BALL OF CLAY',ease(p*4))
    elif i==14:
        chars('open'); tank('clay',.05+p*.95,t,True); guess('PIP SAYS: SINK',ease(p*5)); verdict('SINK!',(.9,.5,.4),ease(p*4-2))
    elif i==15:
        chars('point'); table()
        q=ease(p*1.3); obj('clay',TX-260*q,560-90*q,1.8*(1-q*.1),0)
        if q>.15: obj('boat',TX+160,560,1.4*ease(q*1.4),0)
        label(TX,TY+250,'SAME CLAY, NEW SHAPE',(1,.85,.3),ease(p*3),50)
    elif i==16:
        chars('cheer'); tank('boat',.05+p*.95,t,False); verdict('FLOAT!',(.5,.85,.5),ease(p*4-1.2))
    elif i==17:
        chars('open'); table()
        for k,kind in enumerate(('stone','apple','coin','cork')):
            a=ease(p*3-k*.3); obj(kind,TX-330+k*220,TY+40+8*math.sin(t*3+k),1.2*a)
        label(TX,TY+200,'GUESS FIRST. THEN TEST!',(1,.85,.3),ease(p*4),50)
    elif i==18:
        cap(330,G,t,'open',False,.62); pip(1650,560,t,ps,1.2,-1); qmark(TX,500,1.5,ease(p*3)); table()
        c.save(); c.translate(TX,TY+30); c.rotate(-.5); c.set_source_rgb(.75,.78,.82); c.set_line_width(10); c.move_to(-110,0); c.line_to(80,0); c.stroke(); c.arc(110,0,34,0,7); c.fill(); c.restore()
    else:
        cap(760,G,t,'wave',cs,.62); pip(1230,620,t,ps)

lines=[('cap',"Welcome back, explorers! Today we are playing a splashing game. It is called Sink or Float!"),
('pip',"Ooh, I love games! How do we play?"),
('cap',"Easy! We drop something into the water. If it goes down, it sinks. If it stays on top, it floats. But first, we guess! Here is a stone."),
('pip',"Stones are heavy. I think it will sink!"),
('cap',"Splash! You were right. It sinks to the bottom. Now, an apple."),
('pip',"Hmm, apples are heavy too, but I think it floats."),
('cap',"It floats! An apple has little pockets of air inside. Next, a tiny coin."),
('pip',"It is so small and light. It must float!"),
('cap',"Surprise! It sinks. Small does not mean light. A coin is made of metal, and metal is very heavy for its size. And a cork?"),
('pip',"It is small like the coin, but I think it floats."),
('cap',"You are good at this! Here is the secret. It is not about big or small. It is about how heavy something is for its size. Scientists call this density."),
('pip',"So a huge ship should sink, right?"),
('cap',"Great thinking, Pip! A ship is made of heavy steel, but it is shaped like a giant bowl full of air. So overall, it is light for its size, and it floats."),
('cap',"Let us test it with clay. First, a round ball of clay."),
('pip',"A ball of clay? Sink!"),
('cap',"Yes, it sinks. Now we squeeze the very same clay into a little boat."),
('pip',"Whoa, it floats! It is the same clay!"),
('cap',"The boat shape holds air, so it is lighter for its size. Here is your challenge. Find things at home, guess first, and then test them in a bowl of water."),
('pip',"I bet the spoon will sink!"),
('cap',"Thanks for playing. See you next time!")]

bgs=['s_A.jpg','s_A.jpg|flip','s_A.jpg','s_A.jpg|flip','s_A.jpg','s_A.jpg|flip','s_A.jpg','s_A.jpg|flip','s_A.jpg','s_A.jpg|flip','s_B.jpg','s_B.jpg|flip','s_B.jpg','s_A.jpg','s_A.jpg|flip','s_A.jpg','s_A.jpg|flip','s_A.jpg','s_C.jpg','s_C.jpg|flip']
voices={'cap':('am_michael',1.0,(1,.84,.1)),'pip':('af_heart',1.05,(1,.45,.7))}
build4.build('sink_or_float',sc,lines,bgs,voices,title=('SPLASH SCIENCE','Sink or','Float?'),sfx=[(4,1.5,'pop'),(6,1.0,'pop'),(8,1.0,'pop'),(9,1.8,'pop'),(10,1.0,'ding'),(14,1.6,'pop'),(16,1.0,'ding')])
