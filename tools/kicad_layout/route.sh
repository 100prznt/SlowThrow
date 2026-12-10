#!/bin/bash
# route.sh <build-Ordner> <mp>: ein Freerouting-Lauf in eigenem Ordner, danach Import, GND-Vias, DRC
set -u
HERE=$(cd "$(dirname "$0")" && pwd); B=$1; MP=$2; D=$B/run_$MP
rm -rf "$D"; mkdir -p "$D"
cp "$B"/out.dsn "$B"/gnd_vias.json "$B"/out.kicad_pcb "$B"/out.kicad_pro "$D"/
cd "$D"
timeout 900 java -jar "$JAR" -de out.dsn -do out.ses -mp "$MP" -mt 1 --gui.enabled=false --api_server.enabled=false > fr.log 2>&1
cp out.kicad_pro routed.kicad_pro
python3 "$HERE/finish_pcb.py" out.kicad_pcb out.ses routed.kicad_pcb 2>&1 | grep -vi 'leak\|debug' > fin.log
python3 "$HERE/add_back.py" routed.kicad_pcb gnd_vias.json 2>&1 | grep -vi 'leak\|debug' >> fin.log
kicad-cli pcb drc -o drc.rpt routed.kicad_pcb > /dev/null
echo "mp $MP: $(grep -c '^\[unconnected_items\]' drc.rpt) offen, $(grep '^\[' drc.rpt | grep -vc 'unconnected_items\|lib_footprint') sonstige"
