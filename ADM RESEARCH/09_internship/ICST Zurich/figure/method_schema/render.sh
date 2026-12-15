#!/bin/sh
# Renders method_schema.html to method_schema.png at 3x (Chrome headless).
cd "$(dirname "$0")"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars \
  --force-device-scale-factor=3 --window-size=652,684 --screenshot="$PWD/method_schema.png" "file://$PWD/method_schema.html" 2>/dev/null
