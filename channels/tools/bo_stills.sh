#!/bin/bash
# In the working folder. One picture per shot + contact sheet /tmp/h.jpg. Optional: moment inside the shot (0-1, default .7)
set -e; . ~/cck_env.sh; sh build.sh; rm -f st_*.jpg; node shoot.mjs still st $(node mids.mjs $1); python3 sheet.py; echo /tmp/h.jpg
