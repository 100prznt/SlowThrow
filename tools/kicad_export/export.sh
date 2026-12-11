#!/bin/bash
# Erzeugt das Schaltplan-PDF eines KiCad-Projekts, auf Wunsch auch Bilder der Platine (Ober- und Unterseite).
# export.sh <Projektordner> [Version] [--images] [--renderings]   z. B. export.sh hardware/SlowThrowDecoder_PoC v1.0 --renderings
#   --images      Lagenbilder <Projekt>_top.png / _bottom.png (2D, auf den Umriss zugeschnitten)
#   --renderings  3D-Renderings <Projekt>_rendering_top.png / _bottom.png
# Benötigt: kicad-cli (KiCad 10); für --images zusätzlich pdftoppm (poppler-utils) und Python mit Pillow.
# Für --renderings die KiCad-3D-Modelle; ein abweichender Ordner wird über KICAD10_3DMODEL_DIR übergeben.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
IMAGES=0
RENDERINGS=0
ARGS=()
for a in "$@"; do
    case "$a" in
        --images) IMAGES=1 ;;
        --renderings) RENDERINGS=1 ;;
        -*) echo "Unbekannte Option: $a" >&2; exit 1 ;;
        *) ARGS+=("$a") ;;
    esac
done
PROJ=$(cd "${ARGS[0]:?Projektordner angeben}" && pwd)
VER="${ARGS[1]:-v1.0}"
NAME=$(basename "$(ls "$PROJ"/*.kicad_pro | head -1)" .kicad_pro)

kicad-cli sch export pdf -o "$PROJ/${NAME}_${VER}_schematics.pdf" "$PROJ/$NAME.kicad_sch" >/dev/null
DONE="${NAME}_${VER}_schematics.pdf"
if [ "$IMAGES" = 1 ]; then
    "$HERE/render.sh" "$PROJ/$NAME.kicad_pcb" F.Cu,F.SilkS,F.Mask,Edge.Cuts "$PROJ/${NAME}_top.png" 160
    "$HERE/render.sh" "$PROJ/$NAME.kicad_pcb" B.Cu,B.SilkS,B.Mask,Edge.Cuts "$PROJ/${NAME}_bottom.png" 160 --mirror
    DONE="$DONE, ${NAME}_top.png, ${NAME}_bottom.png"
fi
if [ "$RENDERINGS" = 1 ]; then
    DEF=()
    [ -n "$KICAD10_3DMODEL_DIR" ] && DEF=(-D "KICAD10_3DMODEL_DIR=$KICAD10_3DMODEL_DIR")
    for SIDE in top bottom; do
        kicad-cli pcb render "${DEF[@]}" --side $SIDE --perspective --background opaque -w 1616 -h 1050 \
            -o "$PROJ/${NAME}_rendering_$SIDE.png" "$PROJ/$NAME.kicad_pcb" >/dev/null
    done
    DONE="$DONE, ${NAME}_rendering_top.png, ${NAME}_rendering_bottom.png"
fi
echo "Erzeugt: $DONE"
