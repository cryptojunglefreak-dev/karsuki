#!/bin/bash
# Double-click this file to rebuild the KARSUKI website after editing
# partials/*.html or the content/data in build.py.
cd "$(dirname "$0")"
echo "Rebuilding KARSUKI site..."
python3 build.py
echo ""
echo "Done. You can close this window."
read -n 1 -s -r -p "Press any key to close..."
