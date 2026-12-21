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
