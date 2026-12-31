#!/bin/bash
# In the working folder: render + sound. One part per core (max 4): run it in the background and wait for it once.
# Anatoly's voice (raw.mp3) -> <story>.mp4, 30 fps, ready for upload when check_video.py says PASS.
# Our own voice -> <story>_draft.mp4, 10 fps, three times as fast: for Jonas to judge the story, never for upload.
# bo_gate.py asks first: claimed day, trends, look. BO_TEST=1 = try-out, BO_REWORK=1 = Jonas wants a finished video changed.
set -e; . ~/cck_env.sh; S=$(basename "$PWD"); T="$CCK_REPO"/channels/tools; python3 "$T"/bo_gate.py "$S" .
V=$(python3 -c "import sys;sys.path.insert(0,'$T');import bo_gate;print(bo_gate.voice('.'))"); F=30; O=$S.mp4; KIND=bo; [ "$V" = anatoly ] || { F=10; O=${S}_draft.mp4; KIND=draft; echo "own voice: this is a DRAFT ($O)"; }
sh build.sh; python3 audio.py
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('t.json'))['T']*$F))"); K=$(nproc); K=$((K>4?4:K<2?2:K)); rm -f l.txt; P=()
for ((i=0;i<K;i++)); do node shoot.mjs seg $((N*i/K)) $((N*(i+1)/K)) p$i.mp4 $F & P+=($!); echo "file 'p$i.mp4'" >> l.txt; done
for p in "${P[@]}"; do wait $p; done
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -ar 48000 -c:a aac -b:a 192k -movflags +faststart "tmp_$O" && mv "tmp_$O" "$O"
# Buffer takes at most 100 MB: a bigger file is squeezed to about 88 MB
if [ $(stat -c %s "$O") -gt 95000000 ]; then B=$(python3 -c "import json;print(int(88e6*8/json.load(open('t.json'))['T']/1000)-200)")
  ffmpeg -y -v error -i "$O" -c:v libx264 -preset medium -b:v ${B}k -maxrate 8000k -bufsize 10000k -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -af volume=-0.7dB -ar 48000 -c:a aac -b:a 192k -movflags +faststart "tmp_$O" && mv "tmp_$O" "$O"; fi
python3 "$T"/check_video.py "$O" $KIND
