#!/bin/bash
# In the working folder: full render + sound -> <story>.mp4. one part per core (max 4): run it in the background and poll.
set -e; . ~/cck_env.sh; O=$(basename "$PWD").mp4; sh build.sh; python3 audio.py
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('t.json'))['T']*30))"); K=$(nproc); K=$((K>4?4:K<2?2:K)); rm -f l.txt; P=()
for ((i=0;i<K;i++)); do node shoot.mjs seg $((N*i/K)) $((N*(i+1)/K)) p$i.mp4 & P+=($!); echo "file 'p$i.mp4'" >> l.txt; done
for p in "${P[@]}"; do wait $p; done
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -ar 48000 -c:a aac -b:a 192k -movflags +faststart "tmp_$O" && mv "tmp_$O" "$O"
# Buffer takes at most 100 MB: a bigger file is squeezed to about 88 MB
if [ $(stat -c %s "$O") -gt 95000000 ]; then B=$(python3 -c "import json;print(int(88e6*8/json.load(open('t.json'))['T']/1000)-200)")
  ffmpeg -y -v error -i "$O" -c:v libx264 -preset medium -b:v ${B}k -maxrate 8000k -bufsize 10000k -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -af volume=-0.7dB -ar 48000 -c:a aac -b:a 192k -movflags +faststart "tmp_$O" && mv "tmp_$O" "$O"; fi
python3 "$CCK_REPO"/channels/tools/check_video.py "$O" bo
