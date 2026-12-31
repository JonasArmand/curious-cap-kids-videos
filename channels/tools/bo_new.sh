#!/bin/bash
# bo_new.sh <story> [--date YYYY-MM-DD | --preview]
# Scheduled production MUST supply --date; manual previews never reserve slots.
set -euo pipefail
. ~/cck_env.sh
S=${1:-}; [[ "$S" =~ ^[a-z0-9][a-z0-9_-]{0,80}$ ]] || { echo "Invalid story slug" >&2; exit 2; }
if [ "${2:-}" = "--date" ] && [ "$#" -eq 3 ]; then
  python3 "$CCK_REPO/channels/tools/bo_slot.py" claim "$3" --story "$S" --repo "$CCK_REPO"
elif [ "${2:-}" = "--preview" ] && [ "$#" -eq 2 ]; then
  echo "PREVIEW ONLY: no paid voice, uploads or publication" >&2
elif [ "$#" -eq 1 ]; then
  echo "Manual compatibility mode. Scheduled runs must set --date; no paid voice or upload in this mode." >&2
else
  echo "Usage: bo_new.sh <story> --date YYYY-MM-DD | --preview" >&2; exit 2
fi
W=~/bo/$S; mkdir -p "$W"
cp -rn "$CCK_REPO"/lab/odd_little_town/v2/. "$W"/; cd "$W"; [ -d node_modules/three ] || npm i --silent --no-audit --no-fund
echo "$W"
