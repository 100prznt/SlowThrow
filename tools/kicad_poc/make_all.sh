#!/bin/bash
# Erzeugt Schaltplan und Platine der PoC-Testplatine.
#   ./make_all.sh           Schaltplan, Netzliste, Platine und Routing im Ordner build/
#   ./make_all.sh install   wie oben, danach Übernahme ins KiCad-Projekt, PDF und Bilder
#   ./make_all.sh render    nur Bilder aus dem bestehenden Projekt
# Benötigt: KiCad 10 (kicad-cli, Python-Modul pcbnew), Java 21, pdftoppm, Pillow.
# Umgebung: RCA_LIB (Rca.KiCadLibs), RCA_TEMPLATES (Rca.KiCadTemplates), optional FREEROUTING_JAR.
set -e
HERE=$(cd "$(dirname "$0")" && pwd)
PROJ="$HERE/../../hardware/SlowThrowDecoder_PoC"
NAME=SlowThrowDecoder_PoC
BUILD="$HERE/build"
mkdir -p "$BUILD"

render() {
  "$HERE/render.sh" "$PROJ/$NAME.kicad_pcb" F.Cu,F.SilkS,F.Mask,Edge.Cuts "$PROJ/${NAME}_top.png" 160
  "$HERE/render.sh" "$PROJ/$NAME.kicad_pcb" B.Cu,B.SilkS,B.Mask,Edge.Cuts "$PROJ/${NAME}_bottom.png" 160 --mirror
}
if [ "$1" = render ]; then render; exit 0; fi

: "${RCA_LIB:?RCA_LIB auf Rca.KiCadLibs setzen}"
: "${RCA_TEMPLATES:?RCA_TEMPLATES auf Rca.KiCadTemplates setzen}"
JAR="${FREEROUTING_JAR:-$BUILD/freerouting-2.1.0.jar}"
[ -f "$JAR" ] || curl -sSL -o "$JAR" https://github.com/freerouting/freerouting/releases/download/v2.1.0/freerouting-2.1.0.jar
cp "$PROJ/fp-lib-table" "$PROJ/sym-lib-table" "$BUILD/"

echo "== Schaltplan"
python3 "$HERE/gen_schematic.py" "$RCA_TEMPLATES/RCA_Projektvorlage/RCA_Projektvorlage.kicad_sch" "$BUILD/$NAME.kicad_sch"
kicad-cli sch erc -o "$BUILD/erc.rpt" "$BUILD/$NAME.kicad_sch" | tail -1
kicad-cli sch export netlist -o "$BUILD/net.net" "$BUILD/$NAME.kicad_sch" >/dev/null
python3 "$HERE/check_netlist.py" "$BUILD/$NAME.kicad_sch.expect.json" "$BUILD/net.net"

echo "== Platine"
python3 "$HERE/build_pcb.py" "$BUILD/net.net" "$PROJ/$NAME.kicad_pcb" "$BUILD/out.kicad_pcb"
python3 "$HERE/netclasses.py" "$BUILD/out.kicad_pro"
(cd "$BUILD" && python3 -c "import pcbnew; b = pcbnew.LoadBoard('out.kicad_pcb'); pcbnew.ExportSpecctraDSN(b, 'out.dsn')")
cp "$BUILD/out.kicad_pro" "$BUILD/routed.kicad_pro"
# Freerouting liefert nicht jedes Mal ein vollständiges Ergebnis, deshalb mehrere Versuche
for mp in 40 60 40 80 50 40 60 30; do
  (cd "$BUILD" && timeout 300 java -jar "$JAR" -de out.dsn -do out.ses -mp $mp -mt 1 \
     --gui.enabled=false --api_server.enabled=false > freerouting.log 2>&1 || true)
  python3 "$HERE/finish_pcb.py" "$BUILD/out.kicad_pcb" "$BUILD/out.ses" "$BUILD/routed.kicad_pcb" 2>&1 | grep -v 'memory leak' || true
  kicad-cli pcb drc -o "$BUILD/drc.rpt" "$BUILD/routed.kicad_pcb" >/dev/null
  n=$(grep -c '^\[unconnected_items\]' "$BUILD/drc.rpt" || true)
  echo "Freerouting -mp $mp: $n offene Verbindungen"
  [ "$n" = 0 ] && break
done
[ "$n" = 0 ] || { echo "Routing unvollständig"; exit 1; }

if [ "$1" = install ]; then
  echo "== Übernahme ins Projekt"
  cp "$BUILD/$NAME.kicad_sch" "$BUILD/routed.kicad_pcb" "$PROJ/" && mv "$PROJ/routed.kicad_pcb" "$PROJ/$NAME.kicad_pcb"
  python3 "$HERE/netclasses.py" "$PROJ/$NAME.kicad_pro"
  (cd "$PROJ" && kicad-cli pcb drc --schematic-parity -o "$BUILD/drc_project.rpt" "$NAME.kicad_pcb" | tail -3)
  kicad-cli sch export pdf -o "$PROJ/${NAME}_v1.0_schematics.pdf" "$PROJ/$NAME.kicad_sch" >/dev/null
  render
fi
