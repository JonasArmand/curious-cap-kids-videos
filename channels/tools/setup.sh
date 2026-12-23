#!/bin/bash
# Prepares a fresh cloud machine for both channels. Safe to run twice.
set -e
R=$(cd "$(dirname "$0")/../.." && pwd)
python3 -c "import kokoro_onnx,soundfile,cv2,cairocffi,scipy,numpy" 2>/dev/null || pip install -q --break-system-packages kokoro-onnx soundfile opencv-python-headless cairocffi scipy numpy
M=${KOKORO_DIR:-$HOME/cck_models}; mkdir -p "$M"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$M/$f" ] || { curl -fsSL -o "$M/$f.part" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f" && mv "$M/$f.part" "$M/$f"; }
done
mkdir -p ~/.fonts && cp "$R"/toon/assets/*.ttf ~/.fonts/ && fc-cache -f
C=${CHROME:-$(find /opt/pw-browsers "$HOME/.cache" -type f -name chrome-headless-shell 2>/dev/null | head -1)}
cat > ~/cck_env.sh <<X
export CCK_REPO="$R" KOKORO_DIR="$M" CHROME="$C" CCK_LAND=1
X
echo "repo $R"; echo "voices $M"; echo "browser ${C:-MISSING (needed for Bo)}"; for p in ffmpeg node npm; do command -v $p >/dev/null || echo "MISSING $p"; done
