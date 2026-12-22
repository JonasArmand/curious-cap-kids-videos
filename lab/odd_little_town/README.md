# Odd Little Town (separate TikTok channel, NOT Curious Cap Kids)
3D toy-town stories that start "In this town, ...". One new story a week (own scheduled task). The weekly Curious Cap Kids task must not use this folder.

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
- Cast: Bo (green shirt, the underdog), Mia, Max, Zoe, Leo.

## Stories
| Story | File | Status |
|---|---|---|
| Hats grow out of your head (33 s) | scene.js | ready, not posted |
| Everybody steals eggs from monsters (57 s) | egg_story/ | posted by Jonas 22 Dec 2026 |
