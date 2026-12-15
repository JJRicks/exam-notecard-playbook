#!/bin/bash
# Count the places where ink of one text line touches ink of the next, on a solid-layout notecard.
# Builds a copy with alternate lines red and blue (parity_tex.py), checks that the copy has the
# same layout as the card (same_layout.py), renders it, and counts red-blue contacts (collisions.py).
# Reference counts at 1200 DPI, touching (gap 0): Unit 3 card 92, final card at 3.2 pt 118.
# Usage: solid_collisions.sh card.tex outdir [dpi]      (needs poppler, tectonic, python3 with cv2)
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
src=$1
out=$2
dpi=${3:-1200}
mkdir -p "$out"
cp "$src" "$out/card.tex"
python3 "$here/parity_tex.py" "$out/card.tex" "$out/card_par.tex"
(cd "$out" && tectonic -X compile card.tex >/dev/null 2>&1 && tectonic -X compile card_par.tex >/dev/null 2>&1)
python3 "$here/same_layout.py" "$out/card.pdf" "$out/card_par.pdf"
pdftoppm -r "$dpi" -png -singlefile "$out/card_par.pdf" "$out/card_par"
python3 "$here/collisions.py" "$out/card_par.png" "--dpi=$dpi" --gap=0 "--sheet=$out/sites.png" --max=100 | grep -v '^  col'
echo "contact sheet of the touching sites: $out/sites.png"
