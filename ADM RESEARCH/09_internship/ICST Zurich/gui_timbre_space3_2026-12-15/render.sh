#!/bin/sh
# Renders the three proposals to PNG at 2x (Chrome headless).
cd "$(dirname "$0")"
for k in A B C; do
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=2 --window-size=1180,890 --screenshot="$PWD/proposal_$k.png" "file://$PWD/proposal_$k.html" 2>/dev/null
done
