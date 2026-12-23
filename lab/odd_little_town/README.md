# Bo Bolt (TikTok; still named curious.cap.kids until about 30 Dec 2026, then @itsbobolt) - formerly "Odd Little Town"
3D toy-town stories, told by Bo himself. NOT Curious Cap Kids. One new story every weekday (own scheduled task).

## IT IS BO'S OWN ACCOUNT (Jonas, 23 Dec 2026)
- Bo is the main character and the narrator of EVERY story, in first person: "In MY town, ...", "I", "me". Voice am_puck. Never "In this town" or "Bo did".
- Bo speaks to the camera in 2-4 shots per story (mouth moves on his words), like a real creator.
- Bo's character: deadpan, unimpressed, brave when it counts, kind in the end. Mia has bad ideas, Max is too fast, Zoe is dramatic, Leo is cool about everything.
- Captions on TikTok are written as Bo. The AI label is always on and he is clearly a cartoon; never pretend that he is a real person.
- Series to rotate (no two of the same in a row): "My town's weird rules", "Things that fell from the sky", "Mia's bad ideas", "New kid in town", "Do not press that".
- Length 30-50 s on weekdays. 2-3 new places, creatures or big props per story; reuse the old sets for the rest.
- Every new set or creature goes into v2/sets.js as a reusable part, so the town grows.


## USE ENGINE v2 (folder `v2/`, 23 Dec 2026). The old engine (scene.js, egg_story/) is only for reference.
- `engine.js`: rendering, canvas textures (tiles, stripes, wood, facades, towers), sky, people (`guy()`), faces (`g.set(eyes, mouth, brows)`; eyes open/shut/half/wide/blink/up/down/left/right, mouth smile/grin/laugh/talk/o/flat/sad), poses, walk, floaty, captions.
- `sets.js`: CITY street with shops and towers, KIT kitchen, BTH bathroom, CLS classroom, cars, fire truck, rope, dog, the furry monster (`MO.mood('grump'|'calm'|'happy'|'laugh')`), dust, floating words. Add new places with `room()`, `win()`, `chair()`, `plant()`.
- `sets_button.js`: PLZ town square with the red button (`BTN`, `stomp()` in story.js), sign, tiny DOOR, COWS with parachutes, HOUSE with legs, CHK chicken teacher, MOLE + `mol()`, UND workshop under the button, DECK beach chair, LET letter. New parts go in a new sets_<story>.js that build.sh joins in.
- v2/ holds the newest story as template: its start hides EVERY object. Add your new objects to that hide list.
- `story.js`: shot list CT tied to spoken words + one block per shot. A new story = new story.js (and new sets), not a copy of this one with new words.
- MAIN CAST, fixed looks Jonas asked for ("mega cool, cool hair"): Bo (navy spikes, teal tips, headphones, varsity jacket with bolt), Mia (spiky puffs with pink tips, gold star shades), Max (yellow-orange flame hair, red headband), Zoe (tall pink-purple ponytail), Leo (blue-tipped high top, cyan shades, gold chain). Keep them in every story. New side characters may be new.
- Run: copy v2/ to a working folder, `npm i`, set CCK_REPO, KOKORO_DIR and CHROME, `python3 voice.py`, `sh build.sh`, `node shoot.mjs still st $(node mids.mjs)` + `python3 sheet.py` (LOOK, fix, repeat), `python3 audio.py`, two halves with `node shoot.mjs seg`. About 0.8 s per frame: run the halves in the background (50 s video = 10-12 min).
- Only public domain sounds in v2/sfx (see credits.json) and our own synth sounds.
- The blocky-3d-story-video skill (JonasArmand/claude-skills) is good reading for scripts and shot rhythm. Do not use its avatar: it has Roblox' exact proportions. Its renderer takes about 6 s per frame here, too slow.

## Files
- `scene.js`: engine + pilot 1 (hats). `egg_story/`: pilot 2 (eggs); `eggs_tl.js` = its story, `build.py` = engine part of scene.js + story. Best template for a new story: more sets (swamp, ice, volcano), creatures, hatch(), chase(), moods.
- `voice.py` (narrator am_puck, writes v.wav + t.json with word times), `audio.py` (music + effects), `shoot.mjs` (headless Chrome frames), `mids.mjs` (one time per shot, for stills).

## Run (new story = new folder here with own voice.py, audio.py, <story>_tl.js, build.py)
1. Copy page.html, shoot.mjs, package.json and the story files to a working folder; put `scene.js` of this folder where build.py reads it. `npm i`.
2. `export CCK_REPO=<repo root> KOKORO_DIR=<models> CHROME=<path to chrome-headless-shell>`
3. `python3 voice.py`, `python3 build.py`, `node shoot.mjs still st $(node mids.mjs)`: LOOK at every shot, fix, repeat. About 0.4 s per frame.
4. `python3 audio.py`, then two halves in parallel: `node shoot.mjs seg 0 N/2 a.mp4 & node shoot.mjs seg N/2 N b.mp4 & wait` (N = seconds x 30). Join with concat, add mix.wav with loudnorm I=-15:TP=-1.5.

## Rules
- Own characters and world. No Roblox (or other game) names, avatars, logos, assets or tags.
- 45-120 s, 1080x1920, 30 fps. Open/close loops (LOOPS.md), kind twist at the end, never scary or bloody. Every word on screen matches what is said.
- Framing: heads, eggs and props fully in frame, never hidden by a held object, big text or the caption.
- Cast: see MAIN CAST above.

## Look to aim for (Jonas, 22 Dec 2026: "more like" the big "In this town" channels; seen in a 1:48 video with 9.7M views)
- Places: a NEW, fully furnished place every 2-4 s (kitchen, bathroom, classroom, main street with shops and towers, town square with fountain), not the same road again. Rooms have floor, walls, ceiling, window and 6+ props.
- Surfaces: tiles, stripes, wood, brick, asphalt, glass windows, soft fabric (canvas textures), not only flat colours. Bright, slightly overexposed daylight, soft contact shadows, blue sky with thin clouds. One or two shots with a strong other mood (neon, night).
- People: chunkier, blockier toy people of our OWN design (own proportions, rounded edges, own faces), many extras in the background doing things. Everyday actions: eating, brushing teeth, sitting at a desk.
- One huge, funny creature or object towering over the street as the big picture of the video.
- Camera: wide shot down a street, then close at table height; always drifting.
- Captions: one lower-case word, rounded bold, yellow-green with thick black outline, about 3/4 down.
- The strange rule shown in 4-5 everyday situations first, then the problem, then the twist.
- Take the craft, never his stories, characters, sets or any game's avatars.

## Stories
| Story | File | Status |
|---|---|---|
| Hats grow out of your head (33 s) | scene.js | ready, not posted |
| Everybody steals eggs from monsters (57 s) | egg_story/ | posted by Jonas 22 Dec 2026 |
| Every time you laugh, you float (49 s, told by Bo) | laugh/ | posted by Jonas 23 Dec 2026 (series: weird rules) |
| The red button: cows, walking houses, chicken teacher, tired mole (34 s) | red_button/ (= v2/) | scheduled 23 Dec 2026 17:00 (series: do not press that) |
