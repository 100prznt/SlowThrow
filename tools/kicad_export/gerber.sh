#!/bin/bash
# Erzeugt die Produktionsdaten (Gerber X2, Excellon-Bohrdaten, Gerber-Jobdatei) eines KiCad-Projekts.
# gerber.sh <Projektordner> [Version]   z. B. gerber.sh hardware/SlowThrowDecoder_PoC v1.0
# Vorher läuft der DRC mit Abgleich gegen den Schaltplan; bei Fehlern bricht das Skript ab.
# Benötigt: kicad-cli (KiCad 10), zip.
set -e
PROJ=$(cd "${1:?Projektordner angeben}" && pwd)
VER="${2:-v1.0}"
NAME=$(basename "$(ls "$PROJ"/*.kicad_pro | head -1)" .kicad_pro)
PCB="$PROJ/$NAME.kicad_pcb"
OUT="$PROJ/${NAME}_Gerber"

RPT=$(mktemp)
trap 'rm -f "$RPT"' EXIT
if ! kicad-cli pcb drc --schematic-parity --severity-error --exit-code-violations -o "$RPT" "$PCB" >/dev/null; then
    grep -E '^\*\* Found' "$RPT" >&2
    echo "DRC mit Fehlern – keine Produktionsdaten erzeugt (Bericht: kicad-cli pcb drc)." >&2
    exit 1
fi

# Alte Exporte entfernen, damit keine Lagen früherer Stände liegen bleiben
mkdir -p "$OUT"
rm -f "$OUT"/*.gbr "$OUT"/*.drl "$OUT"/*.gbrjob "$OUT"/*.zip

kicad-cli pcb export gerbers --board-plot-params -o "$OUT/" "$PCB" >/dev/null
kicad-cli pcb export drill --format excellon --excellon-separate-th --excellon-units mm -o "$OUT/" "$PCB" >/dev/null

(cd "$OUT" && zip -q "${NAME}_${VER}.zip" *.gbr *.drl *.gbrjob)
echo "Erzeugt: ${NAME}_Gerber/ mit $(ls "$OUT" | grep -vc '\.zip$') Dateien und ${NAME}_${VER}.zip"
