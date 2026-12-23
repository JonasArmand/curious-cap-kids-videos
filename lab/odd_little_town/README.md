# Bo Bolt (TikTok; still named curious.cap.kids until about 30 Dec 2026, then @itsbobolt) - formerly "Odd Little Town"
**How the channel is run (week, daily steps, publishing, limits): `channels/bo-bolt/PLAYBOOK.md`. Ideas and log are there too. This file is the craft: engine, sets, look, cast.**
3D toy-town stories, told by Bo himself. NOT Curious Cap Kids. One new story every weekday (own scheduled task).

## IT IS BO'S OWN ACCOUNT (Jonas, 23 Dec 2026)
- Bo is the main character and the narrator of EVERY story, in first person: "In MY town, ...", "I", "me". Voice am_puck. Never "In this town" or "Bo did".
- Bo speaks to the camera in 2-4 shots per story (mouth moves on his words), like a real creator.
- Bo's character: deadpan, unimpressed, brave when it counts, kind in the end. Mia has bad ideas, Max is too fast, Zoe is dramatic, Leo is cool about everything.
- Captions on TikTok are written as Bo. The AI label is always on and he is clearly a cartoon; never pretend that he is a real person.
- Series to rotate (no two of the same in a row): "My town's weird rules", "Things that fell from the sky", "Mia's bad ideas", "New kid in town", "Do not press that".
- Length 30-50 s on weekdays. 2-3 new places, creatures or big props per story; reuse the old sets for the rest.
- Every new set or creature goes into its own v2/sets_<story>.js as a reusable part, so the town grows. The first line of story.js says which ones it needs: `// sets: button snow`. `v2/build.sh` joins them.


## USE ENGINE v2 (folder `v2/`, 23 Dec 2026). The old engine (scene.js, egg_story/) is only for reference.
- `engine.js`: rendering, canvas textures (tiles, stripes, wood, facades, towers), sky, people (`guy()`), faces (`g.set(eyes, mouth, brows)`; eyes open/shut/half/wide/blink/up/down/left/right, mouth smile/grin/laugh/talk/o/flat/sad), poses, walk, floaty, captions.
- `sets.js`: CITY street with shops and towers, KIT kitchen, BTH bathroom, CLS classroom, cars, fire truck, rope, dog, the furry monster (`MO.mood('grump'|'calm'|'happy'|'laugh')`), dust, floating words. Add new places with `room()`, `win()`, `chair()`, `plant()`.
- `sets_button.js`: PLZ town square with the red button (`BTN`, `stomp()` in story.js), sign, tiny DOOR, COWS with parachutes, HOUSE with legs, CHK chicken teacher, MOLE + `mol()`, UND workshop under the button, DECK beach chair, LET letter. 
- v2/ holds the newest story as template: its start hides EVERY object. Add your new objects to that hide list.
- `story.js`: shot list CT tied to spoken words + one block per shot. A new story = new story.js (and new sets), not a copy of this one with new words.
- MAIN CAST, fixed looks Jonas asked for ("mega cool, cool hair"): Bo (navy spikes, teal tips, headphones, varsity jacket with bolt), Mia (spiky puffs with pink tips, gold star shades), Max (yellow-orange flame hair, red headband), Zoe (tall pink-purple ponytail), Leo (blue-tipped high top, cyan shades, gold chain). Keep them in every story. New side characters may be new.
- Run: `channels/tools/bo_new.sh <story>`, then in ~/bo/<story>: `python3 voice.py`, `bo_stills.sh` (LOOK, fix, repeat), `bo_render.sh` in the background (0.5-0.8 s per frame, a 40 s video = about 10 min).
- Only public domain sounds in v2/sfx (see credits.json) and our own synth sounds.
- The blocky-3d-story-video skill (JonasArmand/claude-skills) is good reading for scripts and shot rhythm. Do not use its avatar: it has Roblox' exact proportions. Its renderer takes about 6 s per frame here, too slow.

## Rules
- Own characters and world. No Roblox (or other game) names, avatars, logos, assets or tags.
- 1080x1920, 30 fps. Open/close loops (LOOPS.md), kind twist at the end, never scary or bloody. Every word on screen matches what is said.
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
Made stories, status and numbers: `channels/bo-bolt/LOG.md`. New ideas: `channels/bo-bolt/IDEAS.md`. Source of each story: its own folder here (egg_story/ and scene.js = old engine, reference only).
