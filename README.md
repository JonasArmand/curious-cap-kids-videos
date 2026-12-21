# curious-cap-kids-videos

Videos and build scripts for the YouTube channel Curious Cap Kids (@CuriousCapKids).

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
Every publish needs the owner's yes first.

## Topics already used
Sky blue (not published), sunset orange, grass green, rain, salty sea.

## Style v2 (drawn backgrounds, music, sfx, camera moves) — default from 2026-12-21
- No TikTok images needed. Backgrounds are drawn in code: `bglib.py` (sky, glow, cloud, hill, stars, grass helpers).
- Episode = `episodes/<topic>_bgs.py` (draws 5 different backgrounds into `backgrounds/`) + `episodes/<topic>.py` (foreground `sc(i,p,t)`, 5 narration lines, then `build2.build(...)` with `cam`, `sky_scenes`, `sfx`).
- Run from repo root: `KOKORO_DIR=<models dir> python3 episodes/<topic>_bgs.py && python3 episodes/<topic>.py --still` (check sheet2.png) then without `--still`.
- build2 adds quiet music (ducked under voice), whoosh on cuts, pops/dings, camera zoom/pan, drifting clouds, flash transitions.
- Reference style: flat 2D vector scenes with camera moves, sound and small animated graphics.
- Example: why_is_the_sky_blue (made, not published).
