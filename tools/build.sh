#!/bin/sh
# A jegyzet PDF-jének elkészítése. Használat: sh tools/build.sh   → web-basics.pdf
set -e
cd "$(dirname "$0")/.."
python3 tools/build_notes.py web-basics.md
sh tools/pdf/build_collection.sh web-basics.md "Weboldalak készítése kezdőknek" "HTML, CSS, Bootstrap" "Weboldalak készítése kezdőknek" "https://github.com/JuhaszZoltan/WebBasics2027/blob/main/"
rm -f web-basics.md
echo "kész: web-basics.pdf"
