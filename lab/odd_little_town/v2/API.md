# Bo engine in one page. READ THIS INSTEAD OF THE CODE (engine.js, sets*.js, post.js, stage.js are 80 kB)
Working folder: `bash channels/tools/bo_new.sh <story>` -> ~/bo/<story>. You write only `voice.py` (the lines), `story.js`, `audio.py`, `sets_<story>.js`. The template files show the form. Open engine code only when something here is not enough, and then only the lines you need (grep).

## Clock
`S[i]`, `E[i]` start and end of line i. `w('WORD',i,nth)` = time a word is spoken. A word that comes twice in the line needs nth (0 = first), or the cut lands on the wrong one. `const CT=[0,...,1e9]` = shot starts, on one line. In a shot: `t`, `q` seconds into it, `u` 0-1, `ez` eased.
Per shot you may set: `zn` zone (default city), `sh` camera shake, `wide=1` big place, `fxo={dof:.3}` (dof 0-1 soft background, ao, glow, focus). Everything else is put back before every frame.

## Units
A person is about 3.7 high plus hair, floor y=0, +z towards the camera, rotation 0 = facing the camera, + turns to the viewer's right. Shoulders at y 2.1, face centre 2.8. Caption covers about y 73 % of the height: keep faces above it.

## People
`K.bo K.mia K.max K.zoe K.leo` (cast, looks fixed), `K.teach`, `K.fire`, `P(0..21)` townspeople. `at(g,x,z,rot,y)` puts one in the shot and returns it. `bo(x,z,rot,eyes,mouth,brows)` = Bo telling, mouth moves by itself. `talk(g)` the same for others. `crowd(n,radius)` walkers behind.
`g.set(eyes,mouth,brows)`: eyes open half wide shut left right up down; mouth smile grin laugh talk o flat sad; brows ok up mad sad flat. Blinking is automatic.
`pose(g,[out,forward],[out,forward])` arms: out 0 down, 1.6 sideways, 2.7 up; forward -1.5 = straight ahead. `walk(g,t,speed,size)`, `floaty(g,t,i)`, legs `g.legs[0].rotation.x` (sit = -1.45), body `g.B`, head `g.H`.
Acting: `take(g,q-t0)` start of surprise (squash, stretch, settle), `hop(g,q-t0,height,time)`, `squash(g,k)`, `burst([x,y,z],q-t0,size)` impact star for 0.3 s. Set the new face at t0+.09.

## Camera
`shot(from,to,look,lookTo,fov)` moves from a to b. `zoomin(pos,look,fov,k)` slow push. `look(pos,target,fov)` direct. Close-up of a face: camera z = person z + 6.5, y 3.3, fov 42. Two people: +10, fov 46. Whole place: +16-20, fov 52. The look target is the focus: things clearly behind it go soft.

## Places (zn) and props (hidden until you place them: `at(PROP,x,z,rot,y)`)
| Zone | What | Where people stand |
|---|---|---|
| city | long street, shops, towers | x -4..4, z any |
| kit | kitchen, table at z .4 with bowls | in front of the table: z 3-4 |
| bth | bathroom, tub, sink, mirror | z -1..3 |
| cls | classroom, board, 9 seats: `SEAT.forEach((s,i)=>at(who,s.position.x,s.position.z+.05,Math.PI,.32))` | teacher -2,-6.4 |
| plz (sets: button) | round town square, `BTN` red button in the middle (radius 3), `SIGN`, `DOOR` | z 3-6 |
| und (sets: button) | brick workshop, gears, letters | z -2..3 |
| plz (sets: button sign) | the square with THE TOWN SIGN `SG` (at z -4, sign y 5-9, clock above); hide the button with `BTN.visible=SIGN.visible=false` | z 0-5, camera z 12-20 |

With sets sign: `sign('hide',time,'swap')` turns the sign (words in `ST`: hop hop0 hide shh up swap kind empty; new word = one line with signT), `clock(minutes)`, `night()` / `dawn()` / `day()` for the square (call `day()` first in every frame, see the last lines of the_sign/story.js), `ice(i,person,q-t0)`, `CBOX` cardboard box, `BUSH`, `TRE` thin tree, `LAD` ladder, `BRU` brush, `DRF` door, `CHR` chair, `SLP` sleeping street, `BOW` cow with Bo's hair, `LAMP[0-1]`. Hopping people: `hp(g,phase,height)` in the_sign/story.js.
Props: `MO` big furry monster (`MO.mood('grump|sad|calm|happy|laugh',t)`, 12 high, stand at z -14 or further), `DOG`, `CARS[0-3]`, `FT` fire truck, `rope([a],[b])`, `DUST[]`, `NOTE[]`. With sets button: `COWS[0-10]` (.P parachute), `HOUSE[0-4]` with legs, `CHK` chicken teacher, `MOLE`, `LET` letter, `DECK` chair.

**More ready-made parts (Dec 2026), each file explains itself in its first lines:**
- `sets_town.js` (needs button sign): `plz(showSign)`, `snow(fall)`, `eve(p)` evening + `lampAt(i,x,z)`, `hpp(g,phase,h)` hopping, `sit(g,x,z,rot,h)`, `BEN` bench, `PRS` giant present (`.lid`, `.pap`), `FRO` Frost the snowman (`FRO.set(eyes,mouth,brows)`, `.arms`), `TBL` long table, `STL`, `LGT` lights, `rope2`, `TAPE`, `PAPR`.
- `sets_hair.js` (needs town): `hairs(g,'limp|flat|scared|happy|gone',amount)`, `big(amount,wobble)` Bo's hair in all colours, `HPB/HPH` headphones, zones `ruf` (roof, evening) and `mdr` (Max's door), `eveSky`.
- `sets_hide.js` (needs town): `BRD` bread + `HAT`, `MBX` mailbox + `slot(e)`, `OLD` tiny old lady, `GRL` she as a child, `KD` children, `eyesHidden(g)`, `SHD` monster shadow on a wall, `old_()` old-photo light.
- `sets_hop.js` (needs town): `BUS` hopping school bus with a face (`.B`), `CUS` customer with a bad haircut + `SCI` scissors, `SOU` soup (`.l` hops), zone `wnw` (house wall with a big window, stand at z 1.3-2.6), `cap(i,person,0-1)` snow on head and shoulders, `noz(i,person)` carrot nose, signs `still`, `frz`.
- `sets_tall.js` (needs hop): `SHO` giant shoes with legs (`.legs`, 53 high), `CLH` clouds high up, `BSS` bus stop, `rainOn(x,z,amount)` + `RPUD` puddle, `LNG` ladder 70 long, `BIR` bird on a nest (`.B.wings`), zone `top` above the clouds with `tin(eyes,mouth,brows)` = Tiny (`TIN`, scale 10, shoulders y .9; face shots camera z 47, fov 48; add `ACT.push(TIN)` to the story), `TEAR[0-3]`, `HND` giant hand (stand at y 1.7), `TWN` small town at night far below, `hat(i,person)` woolly hats 0-11.
- `sets_swap.js` (needs button sign town hair hop): `COB` big cow with Bo's hair, headphones and a real face: `cb(x,z,rot,'half|open|wide|shut|left|right|up|down|sad','flat|up|sad|mad',gear 1|0)`, `moot(g)` talks, `chewc(g)` chews, `itch(g,k)` itchy ear; `MUM` Bo's mum (add `ACT.push(MUM)`), `HAY` bale, `stalk(g)` grass stalk in the mouth, `reach(g,arm 0|1,[x,y,z])` puts a hand on any point, `earOf(g,-1|1)`, `fwk(i,x,y,z,age)` fireworks (use `fxo={dof:0}`), zone `mdw` meadow (`mdDay() mdNight()`), zone `hom` garden + kitchen window (`homEve() homDay()`, stand inside at y 2.3, z -3.9).
- `sets_copy.js` (needs button sign town; with swap also `reach`): zone `crt` yard behind the school (`crtLight(evening 0|1)`), `cool(i,g)` Leo's shades on anybody (0-11), `lshDown()` Leo's own shades over his eyes, `LSH.visible`, `PNH` blue paint on his hands, `BKT` paint bucket, `BMX` radio, dances `cd_(g,phase)` cool and `bd(g,phase)` terrible, `fall(g,0-1)` flat on the face. Whole town in one pose: `town(f)` in copy_bo/story.js.
- `sets_rabbit.js` giant rabbit `rab(x,z,rot,'open|half|shut|side',earL,earR,flat)`, `MEG` megaphone, `cityNight()`/`cityDay()` (call cityDay in every frame). `sets_cool.js` whale `whl('flat|happy',x,y,z)`, star machine `MSN`, `stars(n,x,y,z,spread,k)`, `ONE` star to hold, `RIB` finish line. `sets_day.js` calendar `pages(0,x,z)`, `SIS` old sister, `BAG`, `CAK` cake, `SOP` soup 0-7, `FCH` chairs 0-9. `sets_year.js` screens over heads `scr(i,g,'none|off|leo|mia|max|dog|zoe|teach|thanks')`, `ROBO` 0-8, `TRO` trophies, `WTR` bottle.
- `sets_snowy.js` (goes AFTER `real`, needs the whole list): `trail(k 0-8,[[x,z],...],{up 0-1,drag,paw,gap,s,c,y:hy})` footprints that appear one by one, `snf()` clean flat snow on city/plz/mdr, `blow(x,y,z,k,t)` storm from the side, zone `hil` snowy hill (height `hy(x,z)`, snow house `SNH` on top), zone `igl` inside the snow house, `SLD[0-1]` sleds BO and MAX, `PHN` phone + `STND` table, `FRG` fridge (`.d` door), `SCH` school, `BAK` bakery, `TRB` big tree, `SNPL` snow pile, `BUN[0-2]`, on Bo `socks(snow)` `boots(snow)`, on Max `mxb()` red boots, `walkD(g,t,f)` drags one heel. Helpers for the hill, lamps and sled rides: snow_remembers/story.js.
- `sets_lie.js` (LAST, after `real snowy`): zone `gdn` five gardens (plots x 0,±5,±10; `SHD_` shed; obeys mood()), zone `hal` town hall (`hall(1)` stage, `hall(0)` door side; `TBM` table top y 2.7, `PEW[0-3]`, `MIC`). Flowers, call `flw0()` first in the render wrapper: `flw(0 tulip|1 rose|2 daisy|3 sunflower|4 blue,x,y,z,height,size,{c,rz,rx,ry,w,hx})`, `bed(x,z,w,d,n,{h,s,ty,g,seed})`, `popf(x,y,z,q,color,n,r)`, `daisy(x,y,z,H,s,open)` with a face, `blue(x,y,z,s,open)`. `smell(0 bedtime|1 rain|2 jacket,x,y,z,s,i)` puffs. People `MAY` mayor, `GPA` grandpa (push in ACT). `HLX` town hall outside, `SCX` school in summer, `BSG` bus stop, `MOW_` mower, `AXE_`, `HTU` ugly hat, `HST` handset, `ARMC` armchair, `MGD[0-4]` tiny gardens, `PLK[0-9]` planks, `TIL[0-11]` tiles, `SUI` suitcase.
- `sets_sea.js` (goes AFTER `real snowy`): zone `sks` classroom seen from the board (kids face the camera; helpers `cr(level)`, `desks(floating)`, `onCup()`, `swimmer()` in sea_school/story.js), `wat(h)` water in the room, `SEA`/`RIV` sea and river as people `sea(x,z,rot,eyes,mouth,{s,y,bl})` + `arm_(g,i,out,fwd)`, `CUP` cupboard, `CDR` classroom door, `BTL` bottle, `NOT_` note wet -> readable, `TWL` towel, `coat(raincoat,floaties)` on Bo, `TOA` toast Bo, `PIA` piano, `SRF` surfboard, `PLG`+`HOL` plug, `FIS[0-7]`, `CRB[0-2]` crabs with scissors, `DSK[0-5]`, `FRM[0-1]` window frames, `jet(a,b,...)`, `GOG` goggles on Max.
- `sets_name.js` (LAST, after `real snowy lie`): name plates: call `nm0()` first in the render wrapper; `nmp('MAX',x,y,z,size,{rx,ry,rz})` loose, `nmw(person,'MAX',{s,x,y,z})` on the chest (after the pose), `nmhold(person,'BO',{y,s})` in both hands; names in `NMS`. `edd(x,z,rot,0,y)` Ed, the tiny new kid (stays in town, wears ED), `nmcoat(EDD,0-1,wobble)` his heap of names, `NKD[0-3]` small children (push EDD and NKD in ACT). Zone `nhl` Bo's hallway at night: `hlw(open 0-1,feet 0-1,shift)`. `NCT` cat (`.hats`), `NBK` big empty book, `NST` Leo's stall, `NFR` card FREE, `NSG` blank bus stop, `NPN` pen, `NQM` question mark, `NBL` blanket for somebody lying in `bdr`. With `sea` loaded: `WAT.visible=false` in `sks` when the room is dry. `hide` cannot be loaded together with `snowy` (BAK). A plate on the chest is hidden by the caption unless the look target is about y 2.3 in a close-up.
- `syn.py`: `cp syn.py audio.py` and add the cues: thud boing tok beat musicbox are ready.
- Names taken besides the ones above: R HM heart CH_. An "already been declared" error = rename yours.
- Portrait is narrow: at fov 46 the picture is .48 x distance wide. Two people side by side need camera distance 13-14, three need 16. In `cls` leave out the children on the right or they hide the teacher.
Do not call your own function `win`, `mk` or `room`: the engine has them.

## The look since 27 Dec 2026 (Jonas asked for it: use it in EVERY new video)
Line 1 of story.js: `// sets: button sign town hair hop swap copy day shade real` (more sets go before `real`; `real` is always LAST and needs all of these). It gives:
- A real old town in zones city, plz, mdr, stp, hom: cobbles, brick, stone, timber, tiled roofs, lanterns, shops, light strings, church. Photo-scanned CC0 materials in `mat/`. Winter when `snow()` is on or `window.WINTER=1`, otherwise summer (before 31 Dec 2026 `WINTER=0` still showed snow: fixed).
- `mood('day'|'dusk'|'night'|'dark', strength, {lit:0,glow:0,pool:0,hall:.1})` in the shot, AFTER night()/eve()/cityN(). Reset it first in render: see the end of shadow_home/story.js. day -> dusk -> night follows the story. The braces = power cut.
- `door3(color,open 0-1,boxes)` instead of `door()`: a real doorway. Somebody INSIDE the house stands at z -2.75 (y .3); in front of it z > 1. Never between z -2 and 1 next to the open door. Eyes behind the glass of a shut door: y 1.05.
- Shadow people (SHADES) are flat 2D silhouettes that turn to the camera; everything else is 3D. Set rotation as usual.
- Everybody wears real 3D clothes with cloth (wear()), blockier bodies, coloured eyes. No Roblox names, logos or avatars.
- Captions are white, one word, small letters. Render: 143 s of video took 53 min. The file gets over 95 MB: join with `-b:v 4800k -maxrate 9000k -bufsize 12000k` and `volume=-1.0dB`.
- `house(W,S,F,{w,n,wall:'brick|brickw|stone|plaster|timber',roof:'eave|gable|step',shop:0-7|null})`, `tree fir bench bike crate barrel streetLamp`: W all year, S winter, F summer; see the square in sets_real.js.

## New parts, in sets_<story>.js
`const SNOW=zone(); ... ZONE.snow=SNOW; WD=sc;` a place. `room(w,d,h,wallMat,floorMat)`, `win(x,y,z,w,h)`, `chair(x,z,color)`, `plant(x,z,s)`. Light of a place: `ZLIT.snow={inn:0,hemi:2,sun:1.6,col:0xdfeaff}` (inn 1 = room).
A prop: `const THING=new THREE.Group();sc.add(THING); mesh(geometry,color or material,x,y,z,THING); PROPS.push(THING);` For something that acts, give it `.B` (body) and `.H` (head) so take and hop work.
Geometry: `rb(w,h,d,r)` rounded box, `sph(r)`, `cyl(top,bottom,h)`, `box`, `ico(r)`. Material: `M(0xcolor,{emissive,emissiveIntensity})`, `TX(texture)`. Cloth and hair: `cloth(0xcolor,'knit'|'denim'|'hair')`, `HR(0xcolor)`. Textures: `tiles(a,line,n,rx,ry,b)`, `stripes(a,b,n,rx,ry)`, `wood(a,b)`, `facade(wall,trim,cols,rows)`, `text('SIGN',color,background)`, `tex(w,h,(g,w,h)=>{canvas drawing})`. Emissive intensity over 1 glows.
Names already taken: one or two capital letters (S E W T M K X P R), t q u n w. Use words.

## Sound (audio.py)
`P(sound(),time,gain)`: pop ding click whoosh zap boom rumble(T) slide(T,from,to) moo(p) cluck(n) alarm(T) `steps(t0,t1,gap,gain)` `lau(voice,text,pitch)` `load('crowd_cheer|crowd_panic|splash|drip|rain_light|thunder|pop|hiss|fire',sec)`. `hush(a,b,k)` music down. End with `done()`.

## Order of work
voice.py -> `python3 voice.py` -> story.js, sets -> `bash $CCK_REPO/channels/tools/bo_stills.sh` -> one look at /tmp/h.jpg, at full size only what looks wrong -> fix -> `bo_render.sh` in the background.
