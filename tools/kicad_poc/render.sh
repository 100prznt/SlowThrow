#!/bin/bash
# Rendert Lagen einer Platine als PNG, auf den Platinenumriss zugeschnitten.
# render.sh <board.kicad_pcb> <Lagen> <out.png> [dpi] [--mirror]
set -e
TMP=$(mktemp -d)
kicad-cli pcb export pdf $5 --layers "$2" --mode-single --scale 0 --bg-color '#ffffff' -o "$TMP/r.pdf" "$1" >/dev/null
pdftoppm -r "${4:-110}" -png -singlefile "$TMP/r.pdf" "$TMP/r"
python3 - "$TMP/r.png" "$3" <<'PY'
import sys
from PIL import Image, ImageChops
im = Image.open(sys.argv[1]).convert('RGB')
bb = ImageChops.difference(im, Image.new('RGB', im.size, (255, 255, 255))).getbbox()
im.crop((bb[0] - 10, bb[1] - 10, bb[2] + 10, bb[3] + 10)).save(sys.argv[2])
PY
rm -rf "$TMP"
