#!/bin/bash
# In the working folder: full render + sound -> <story>.mp4. 8-15 min: run it in the background and poll.
set -e; . ~/cck_env.sh; O=$(basename "$PWD").mp4; sh build.sh; python3 audio.py
N=$(python3 -c "import json,math;print(math.ceil(json.load(open('t.json'))['T']*30))"); H=$((N/2))
node shoot.mjs seg 0 $H a.mp4 & A=$!; node shoot.mjs seg $H $N b.mp4 & B=$!; wait $A; wait $B
printf "file 'a.mp4'\nfile 'b.mp4'\n" > l.txt
ffmpeg -y -v error -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -movflags +faststart "tmp_$O" && mv "tmp_$O" "$O"
python3 "$CCK_REPO"/channels/tools/check_video.py "$O" bo
