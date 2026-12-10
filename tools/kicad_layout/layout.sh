#!/bin/bash
# layout.sh [install]
# Baut die Platine der PoC-Testplatine neu: Platzierung, GND-Vias, Routing mit Freerouting, Stitching.
# Ergebnis in build/best.kicad_pcb. Mit "install" wird es ins Projekt übernommen (überschreibt die Platine!).
set -eu
HERE=$(cd "$(dirname "$0")" && pwd); REPO=$(cd "$HERE/../.." && pwd)
PRJ=$REPO/hardware/SlowThrowDecoder_PoC; NAME=SlowThrowDecoder_PoC; B=$HERE/build
: "${RCA_LIB:?RCA_LIB auf den Klon von Rca.KiCadLibs setzen}"
export JAR="${FREEROUTING_JAR:-$B/freerouting-2.1.0.jar}"
MPS="${ROUTING_PASSES:-30 45 60 100}"
q() { grep -vi 'leak\|debug' || true; }
mkdir -p "$B"; rm -rf "$B"/run_*
[ -f "$JAR" ] || curl -sSL -o "$JAR" https://github.com/freerouting/freerouting/releases/download/v2.1.0/freerouting-2.1.0.jar

echo "== Netzliste und Platzierung"
kicad-cli sch export netlist -o "$B/net.net" "$PRJ/$NAME.kicad_sch" > /dev/null
cp "$PRJ/$NAME.kicad_pcb" "$B/base.kicad_pcb"           # Einstellungen und Schriftfeld
cp "$PRJ/$NAME.kicad_pro" "$B/out.kicad_pro"
python3 "$HERE/build_pcb.py" "$B/net.net" "$B/base.kicad_pcb" "$B/out.kicad_pcb" 2>&1 | q
python3 "$HERE/netclasses.py" "$B/out.kicad_pro"

echo "== GND-Vias an den Kondensatoren, TMC-GND-Brücken"
python3 "$HERE/pre_vias.py" "$B/out.kicad_pcb" 2>&1 | q
python3 "$HERE/netclasses.py" "$B/out.kicad_pro"         # Speichern der Platine setzt die Klassen zurück

echo "== DSN-Export (GND nur über Flächen, Sperrflächen, Netzklassen)"
(cd "$B" && python3 -c "import pcbnew; b = pcbnew.LoadBoard('out.kicad_pcb'); pcbnew.ExportSpecctraDSN(b, 'out.dsn')" > /dev/null 2>&1)
python3 "$HERE/strip_gnd.py" "$B/out.dsn" "$B/gnd_vias.json" 2>&1 | q

echo "== Routing ($MPS)"
for mp in $MPS; do "$HERE/route.sh" "$B" "$mp" & done; wait

best=""; bestn=999999
for mp in $MPS; do
    r=$B/run_$mp/drc.rpt; [ -f "$r" ] || continue
    n=$(( $(grep -c '^\[unconnected_items\]' "$r") * 1000 + $(grep '^\[' "$r" | grep -vc 'unconnected_items\|lib_footprint') ))
    if [ "$n" -lt "$bestn" ]; then bestn=$n; best=$mp; fi
done
[ -n "$best" ] || { echo "kein Routing-Ergebnis"; exit 1; }
echo "bester Lauf: mp $best"
if [ "$bestn" -ne 0 ]; then echo "WARNUNG: auch der beste Lauf hat noch Fehler, siehe $B/run_$best/drc.rpt"; fi

echo "== Stitching-Vias"
cp "$B/run_$best/routed.kicad_pcb" "$B/best.kicad_pcb"; cp "$B/run_$best/routed.kicad_pro" "$B/best.kicad_pro"
python3 "$HERE/netclasses.py" "$B/best.kicad_pro"
python3 "$HERE/post_vias.py" "$B/best.kicad_pcb" 2>&1 | q

if [ "${1:-}" = install ]; then
    echo "== Übernahme ins Projekt"
    python3 "$HERE/install.py" "$B/best.kicad_pcb" "$PRJ/$NAME.kicad_pcb" 2>&1 | q
    python3 "$HERE/netclasses.py" "$PRJ/$NAME.kicad_pro"
    kicad-cli pcb drc --schematic-parity -o "$B/project_drc.rpt" "$PRJ/$NAME.kicad_pcb" > /dev/null
    grep '^\*\* Found' "$B/project_drc.rpt"
fi
