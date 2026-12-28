# Cap and Pip engine in one page. READ THIS FIRST INSTEAD OF ALL THE CODE (toon/ is 150 kB)
Then read ONE example that is closest to the new video, not all: `ant.py` (best and newest: long, what-if, `@shot`), `seed.py` (journey through the body), `sinkfloat.py` (guessing game), `day_night.py` (experiment, globe), `drippy.py` (own character), `short_purr.py` or `short_sneeze.py` (short). Open engine lines only when needed (grep).

## Quickest way (28 Dec 2026)
`toon/shots.py` holds the helpers (`C P labs @shot load run cam`-ready); examples `popcorn.py`, `dancing_raisins.py`, `never_slept.py`, short `short_tail.py` (CCK_V=1 first). `python3 toon/<x>.py auto /tmp/a.jpg [times]` = the ONE contact sheet, every shot, time on each. `channels/tools/cck_package.py meta.json` writes scripts/*.md and descriptions with true chapter times.
Eyes: `eyes='tired'|'one'`, `frown=True` on boy. In shorts the caption sits at world y 815-885: keep faces and key props off it. Always look at the finished file too: the render runs in other processes than the sheet.

## A video file
`import ep` things come through the example's first lines (`from ep import *`, `import props, sets`). `L=[('cap',"..."),('pip',"...")]`; `ep.load(name,L,lead=.35,extra={line:seconds})`; `S,E,TOTAL`. `W_(line,'WORD',nth)` = time of a word, `cut(line)` = cut just before a line.
Long: copy the helpers from ant.py (`C`, `P`, `labs`, `@shot(time) def name(t,i,a,b)`), one function per shot, returns the picture. Short: `CCK_V=1` at the top, scenes `s0..sn`, `ep.main([(time,fn),...],SFX,bright=(...))`.
Canvas 1920x1080 (short 1080x1920). Ground about y 930, captions at y 1000 (short 1400): keep faces and labels away from there.

## Drawing
`cam(t,a,b,(x,y,zoom),(x,y,zoom))` moving camera; `plate(img,cm,depth)` background layer with parallax; `fdraw(f,lambda c:...,cm)` draw figures on f; `over(f,layer)`; `glow(f,x,y,r,bgr,k)`; `label(c,text,x,y,size,colour,t,t0,t1)`; `panel`, `vocab(c,t,a,cards,draw)` = 3 words to learn; `confetti`. Shapes: `disc line rrect text lin rad`, `hx('ff8800')`, ink outline `INK`. Easing `sm lerp back pop`.
`boy(c,x,y,size,t,poses(t,[(0,'rest'),(t1,'point')]),mouth,(lookx,looky),talk=,walk=,tilt=,hop=,eyes='auto|wide|shut')`; poses: rest wave point pointup open cheer shrug think hold both. `pip(c,x,y,size,t,mouth,look,talk,flap=)`. `moth(i,t,'cap')` gives mouth and talk.
Places: `sets.sky garden(night) room(kitchen) stars nebula table`, `props.wood(t,cm)` forest, `macro` soft leaves, `soil pines`, `props_ant.meadow aerial treetop`. Things: `props.bigtree leaf helper worm zzz`, `props_body.dust brain cat eye`, `props_seed` (seed, stomach), `props_ant.ant crumb drop feather car pebble bigleaf`, `globe`.
Sounds in SFX `(name,time,gain)`: pop ding shim note click boing up down splash drip purr crickets gulp rumble flush. The mix is made by finish_mix (voice on top). Do not add loudnorm.

## Order
Script and loop table -> voices (`ep.load` runs by itself) -> `python3 toon/<x>.py sheet /tmp/a.jpg <one time per scene>` in ONE sheet -> fix -> full render in the background -> `check_video.py`.
