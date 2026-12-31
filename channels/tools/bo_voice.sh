#!/bin/bash
# In the working folder. The lines are the list L in voice.py, for both voices.
#   bo_voice.sh draft   our own free voice on this machine (Kokoro am_puck): for drafts and timing
#   bo_voice.sh cost    what Anatoly would cost, about. Nothing is sent. One take a video (Jonas' standing yes, 31 Dec 2026), never a second
#   bo_voice.sh final   raw.mp3 from ElevenLabs (Anatoly) is here -> v.wav and t.json. Shots follow the words, so story.js stays as it is
set -euo pipefail; . ~/cck_env.sh; V="$CCK_REPO/lab/odd_little_town/v2"
case "${1:-}" in
draft) if grep -q build4.speak4 voice.py; then python3 voice.py; else python3 "$V/voice_draft.py"; fi;;
cost) python3 "$V/lines.py" cost;;
final) [ -s raw.mp3 ] || { echo "raw.mp3 is missing: ElevenLabs makes it, one take (PLAYBOOK, the voice)"; exit 1; }
  python3 -c "import faster_whisper" 2>/dev/null || pip install -q --break-system-packages faster-whisper
  python3 "$V/lines.py" save; ffmpeg -y -v error -i raw.mp3 -ac 1 -ar 48000 raw.wav; ffmpeg -y -v error -i raw.mp3 -ac 1 -ar 16000 r16.wav
  python3 "$V/align.py" script.txt; python3 "$V/voice_final.py";;
*) sed -n 2,5p "$0"; exit 1;; esac
