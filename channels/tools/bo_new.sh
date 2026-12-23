#!/bin/bash
# bo_new.sh <story>: working folder ~/bo/<story> with the newest story as template
set -e; . ~/cck_env.sh; W=~/bo/$1; mkdir -p "$W"
cp -rn "$CCK_REPO"/lab/odd_little_town/v2/. "$W"/; cd "$W"; [ -d node_modules/three ] || npm i --silent --no-audit --no-fund
echo "$W"
