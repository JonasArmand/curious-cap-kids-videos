#!/bin/bash
# In the working folder: full render + sound -> <story>.mp4. one part per core (max 4): run it in the background and poll.
set -e; . ~/cck_env.sh; O=$(basename "$PWD").mp4; sh build.sh; python3 audio.py
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('t.json'))['T']*30))"); K=$(nproc); K=$((K>4?4:K<2?2:K)); rm -f l.txt; P=()
for ((i=0;i<K;i++)); do node shoot.mjs seg $((N*i/K)) $((N*(i+1)/K)) p$i.mp4 & P+=($!); echo "file 'p$i.mp4'" >> l.txt; done
for p in "${P[@]}"; do wait $p; done
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -ar 48000 -c:a aac -b:a 192k -movflags +faststart "tmp_$O" && mv "tmp_$O" "$O"
python3 "$CCK_REPO"/channels/tools/check_video.py "$O" bo
