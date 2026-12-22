"""Helpers for vertical shorts (1080x1920). Import first."""
import os; os.environ['CCK_V']='1'
import ep; from ep import *; import props; from props import *; import day_night as D
from drippy import drip,droplet,buddy,sunny,waves,rain,day,cloudhome,CW,CGR,HB,HM,SKB,SKG,SKC,SLP,SG,ocean,flowlines,puffs
def top(c,s1,s2,y,c1,c2,t,t0,z1=92,z2=128):
    """two-line headline, shrunk to fit"""
    for s_,yy,z,col,dt in((s1,y,z1,c1,0),(s2,y+z1*.62+z2*.62,z2,c2,.12)):
        if s_: c.select_font_face('Nunito Black'); c.set_font_size(z); z=min(z,z*960/c.text_extents(s_)[4]); text(c,s_,540,yy,z,col,1,.18,scale=pop(t,t0+dt) if t0>0 else .94+.06*back(cl((t+.2)/.4)))
WH=(1,1,1); GOLD=(1,.86,.22)
def screen(f,fn,**k): c=LA.clear(); fn(c); return over(f,LA.arr(),**k)
def ball(c,x,y,r,col,a=1): disc(c,x,y,r*2.1,col+(.25*a,)); disc(c,x,y,r,mix(col,(1,1,1),.2)+(a,),4,mix(col,(0,0,.1),.5)); disc(c,x-r*.3,y-r*.3,r*.28,(1,1,1,.8*a))
