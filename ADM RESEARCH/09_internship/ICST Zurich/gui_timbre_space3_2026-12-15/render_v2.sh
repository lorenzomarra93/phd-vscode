#!/bin/sh
# Renders the second round (A1-A3) to PNG at 2x (Chrome headless).
cd "$(dirname "$0")"
for k in A1 A2 A3; do
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=2 --window-size=1180,890 --screenshot="$PWD/proposal_$k.png" "file://$PWD/proposal_$k.html" 2>/dev/null
done
