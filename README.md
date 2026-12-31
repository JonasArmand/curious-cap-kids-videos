# curious-cap-kids-videos

Videos and build scripts for Bo Bolt (formerly Curious Cap Kids). Old videos and their history remain archived in place. Start with `channels/bo-bolt/PRODUCTION_GATE.md`; old setup and publication notes below are historical, not permission to produce or publish for Curious Cap Kids.

**Two channels, run separately: start in `channels/README.md`.** Curious Cap Kids (YouTube) and Bo Bolt (TikTok) each have a manual, ideas, learnings and a log. Where this file and a manual disagree, the manual in `channels/` wins.

## Build
    pip install --break-system-packages kokoro-onnx soundfile cairocffi opencv-python-headless numpy
    mkdir -p models && cd models
    curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
    curl -LO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
    cd ..
    BG_DIR=/path/to/backgrounds PYTHONPATH=. python3 episodes/why_is_grass_green.py --still

Drop `--still` for the full render. New episode: copy the example, write 5 narration
lines and 5 scenes, one clearly different background per scene. Voice: am_michael.

## Publishing
Videos go in `videos/`. Metricool fetches them from the raw.githubusercontent.com URL.
The owner has approved automatic publishing within the limits in `channels/*/PLAYBOOK.md`.

## Topics already used
Sky blue (not published), sunset orange, grass green, rain, salty sea.

## Style v2 (drawn backgrounds, music, sfx, camera moves) — default from 2026-12-21
- No TikTok images needed. Backgrounds are drawn in code: `bglib.py` (sky, glow, cloud, hill, stars, grass helpers).
- Episode = `episodes/<topic>_bgs.py` (draws 5 different backgrounds into `backgrounds/`) + `episodes/<topic>.py` (foreground `sc(i,p,t)`, 5 narration lines, then `build2.build(...)` with `cam`, `sky_scenes`, `sfx`).
- Run from repo root: `KOKORO_DIR=<models dir> python3 episodes/<topic>_bgs.py && python3 episodes/<topic>.py --still` (check sheet2.png) then without `--still`.
- build2 adds quiet music (ducked under voice), whoosh on cuts, pops/dings, camera zoom/pan, drifting clouds, flash transitions.
- Reference style: flat 2D vector scenes with camera moves, sound and small animated graphics.
- Example: why_is_the_sky_blue (made, not published).

## Style v4 — long landscape episodes with a story (pilot 2026-12-21)
- Series idea: Cap (hat boy) + Pip (little blue bird). Nature and science, told as small stories/discoveries; vary format per episode (story, experiment, quiz, song) to avoid the "template/mass-produced" monetization problem.
- Code: `build4.py` (any length, 2 voices, landscape via env `CCK_LAND=1`), `episodes/leaves_bgs.py` (backgrounds) + `episodes/leaves_story.py` (scenes + script). Run `CCK_LAND=1 PYTHONPATH=. python3 episodes/leaves_bgs.py`, then `PYTHONPATH=. python3 episodes/leaves_story.py --still` (check sheet4.png), then without `--still`.
- Pilot `why_leaves_change_colour` (1:40) made, not published.

## Learnings
See IDEAS.md for research findings, strategy and the idea bank. Prefer long landscape videos (watch hours); vary the format each episode; add a '3 words to learn' end card.

## Style v5 (toon/) — DEFAULT from 2026-12-22, owner-approved
All new videos use this. Older kit/build2/build4 visuals and the HyperFrames test are retired (build4 is still used for voice, music and sfx).
- `toon/toon.py` figures (`boy`, `pip`: jointed arms, one-piece shirt), 3D `globe`, camera, light, grade. `toon/sets.py` painted sets. `toon/ep.py` engine: `load(name, LINES)`, `W_(line,'WORD')` = time a word is spoken, `cut(line)`, `moth`, `vocab`, `main(CUTS,SFX)`.
- **NO TITLE CARD (2026-12-22):** a long video starts at once with Cap or Pip and the main question (`ep.load(..., lead=.35)`, first cut is `s0`). Loop table at the top of the episode file.
- Examples: `toon/day_night.py` (experiment), `toon/leaves.py` (story, pigment characters), `toon/short_sunset.py` (vertical short, CCK_V=1).
- More examples: `toon/sinkfloat.py` (guess game), `toon/drippy.py` (story with its own character), `toon/short_grass.py`, `short_rain.py`, `short_salt.py` (shorts, share `short_common.py`). Reusable props in `toon/props.py`.
- Topic, title and length choices: `reports/2026-12-22_what-works.md`.
- Fonts: copy toon/assets/*.ttf to ~/.fonts and run fc-cache -f. Run: `KOKORO_DIR=<models> CCK_LAND=1 python3 toon/<ep>.py sheet /tmp/a.jpg 3 8 12` (look at it!), then without args for the full render.
- **SCRIPT RULE from the owner (2026-12-22): open and close loops.** Mandatory for every new video and short; full method in `LOOPS.md`. Fill in the loop table before rendering.
- **THUMBNAIL for every long video (owner-approved 2026-12-22):** draw one per video in `toon/thumbs.py` (1280x720 jpg in `thumbs/`): one big face, one object, a question of at most 4 words, nothing in the lower right corner, no caption text. It must match what the video shows. Look at it small (320 px) before use. Push it, then pass its raw.githubusercontent.com URL as `videoThumbnailUrl` in the Metricool post (long videos only; works when the YouTube channel is phone-verified).
- **WHERE TO PUBLISH (owner, 2026-12-22):** YouTube = Metricool (free plan: 20 published posts a month, counted per network). TikTok @curious.cap.kids = Buffer (free plan: 10 scheduled at a time, no monthly cap): `upload_asset` with the raw GitHub URL, then `create_post` (automatic, customScheduled, tiktok.isAiGenerated true). Vertical shorts only; captions are written for parents and teachers (TikTok is 13+). Check both queues before scheduling so nothing goes out twice. TikTok 22-26 Dec is in Metricool, 27-29 Dec in Buffer. From 28 Dec the weekly task adds 3 shorts (Wed, Sat, Sun 17:00) to TikTok and YouTube, both via Buffer; long videos stay in Metricool.
- **THUMBNAIL for shorts:** `python3 toon/short_<x>.py thumb thumbs/short_<x>.jpg <seconds>` saves one full-size frame without captions; pick a moment with open eyes and a clear question. Metricool: pass it as `videoThumbnailUrl`. Buffer cannot set a custom image for YouTube; for TikTok use `video.metadata.thumbnailOffset` (ms) to pick the cover frame.
- **Standing permission (owner, 2026-12-22):** choose, draw and set the thumbnails yourself on every new video, without asking. Does not cover spending credits (vidIQ thumbnail change costs 5 each: ask first).
- Rules from the owner: same Cap and Pip, shadows and light, clothes follow the arms, hard cuts (no transition effects or sounds), lively camera, no light stripes. Every action lands on the spoken word. Check for cropped labels and overlaps on every shot.
