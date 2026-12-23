#!/bin/bash
# Double-click to preview the built site locally.
# (Pages use root-absolute paths like /style.css, so a local server is required;
#  opening index.html directly via file:// will NOT load styles/images.)
cd "$(dirname "$0")/.."
echo "Serving KARSUKI at http://localhost:8000"
echo "Press Ctrl+C in this window to stop."
( sleep 1 && open "http://localhost:8000" ) &
python3 -m http.server 8000
