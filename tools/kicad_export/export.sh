#!/bin/bash
# Erzeugt Schaltplan-PDF und Bilder der Platine (Ober- und Unterseite) eines KiCad-Projekts.
# export.sh <Projektordner> [Version]   z. B. export.sh hardware/SlowThrowDecoder_PoC v1.0
# Benötigt: kicad-cli (KiCad 10), pdftoppm (poppler-utils), Python mit Pillow.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
PROJ=$(cd "${1:?Projektordner angeben}" && pwd)
VER="${2:-v1.0}"
NAME=$(basename "$(ls "$PROJ"/*.kicad_pro | head -1)" .kicad_pro)

kicad-cli sch export pdf -o "$PROJ/${NAME}_${VER}_schematics.pdf" "$PROJ/$NAME.kicad_sch" >/dev/null
"$HERE/render.sh" "$PROJ/$NAME.kicad_pcb" F.Cu,F.SilkS,F.Mask,Edge.Cuts "$PROJ/${NAME}_top.png" 160
"$HERE/render.sh" "$PROJ/$NAME.kicad_pcb" B.Cu,B.SilkS,B.Mask,Edge.Cuts "$PROJ/${NAME}_bottom.png" 160 --mirror
echo "Erzeugt: ${NAME}_${VER}_schematics.pdf, ${NAME}_top.png, ${NAME}_bottom.png"
