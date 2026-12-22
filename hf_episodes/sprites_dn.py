# Render the real Cap and Pip (kit.py, shaded) as transparent PNG sprites for HyperFrames
import os; os.environ['CCK_LAND']='1'; os.environ['CCK_SHADE']='1'
import math, cairocffi as cairo, numpy as np, cv2
import kit, inspect
src_f=inspect.getsource(kit.figure)
src_f=src_f.replace("[(-55,8),(55,8),(108,68),(72,100),(60,82),(72,205),(-72,205),(-60,82),(-72,100),(-108,68)]","[(-55,8),(55,8),(70,34),(76,205),(-76,205),(-70,34)]")
mark="c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()\n    hx,hy"
assert mark in src_f
sl='''c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(11); c.stroke()
    for a in arms:
        sg=1 if a[0][0]>0 else -1; ss=(sh[0]+sg*52,sh[1]-8); e=(sh[0]+a[0][0],sh[1]+a[0][1]); p1=(ss[0]+(e[0]-ss[0])*.8,ss[1]+(e[1]-ss[1])*.8)
        line([ss,p1],46,INK+(1,)); line([ss,p1],27,(.1,.7,.74,1))
    hx,hy'''
src_f=src_f.replace(mark,sl)
ns2=dict(vars(kit)); exec(src_f,ns2); figure=ns2['figure']
from kit import c, surf, disc, INK, W, H
src=open('episodes/raindrop_story.py').read().split('\n')
ns={'c':c,'disc':disc,'INK':INK,'math':math,'cairo':cairo}
exec('\n'.join(src[18:29]),ns); pip=ns['pip']
OUT='hf_episodes/day_and_night/assets/'
def clear():
    c.save(); c.set_operator(cairo.OPERATOR_CLEAR); c.paint(); c.restore()
def grab(name,x0,y0,x1,y1):
    surf.flush(); a=np.frombuffer(surf.get_data(),np.uint8).reshape(H,W,4)[y0:y1,x0:x1].copy()
    # premultiplied BGRA -> straight BGRA
    al=a[...,3:4].astype(np.float32); rgb=np.where(al>0,a[...,:3].astype(np.float32)*255/np.maximum(al,1),0)
    cv2.imwrite(OUT+name,np.dstack([np.clip(rgb,0,255),al]).astype(np.uint8))
for pose,t in (('open',.5),('point',.5),('cheer',.5),('wave',.2),('wave',.62)):
    for wow in (0,1):
        clear(); figure(500,900,t,pose,0,wow=bool(wow))
        grab(f'cap_{pose}{"_b" if t>.6 else ""}_{wow}.png',200,100,860,1000)
for sp in (0,1):
    clear(); pip(250,230,.5,bool(sp),1.0,1,False); grab(f'pip_{sp}.png',0,0,500,460)
print(os.listdir(OUT))
