"""DSN für Freerouting: Netz GND entfernen (Anbindung nur über die Flächen),
GND-Vias als Sperrflächen auf beiden Lagen eintragen. Gibt die Via-Positionen als JSON aus."""
import re, sys, json
p, out_json = sys.argv[1], sys.argv[2]
s = open(p).read()
s, n1 = re.subn(r'\n\s*\(net GND\n\s*\(pins[^)]*\)\n\s*\)', '', s)
s, n2 = re.subn(r'\n\s*\(class GND GND\n(?:.*\n)*?\s*\)\n\s*\)\n\s*\)', '', s)
vias = [(int(x), int(y)) for x, y in re.findall(r'\(via "[^"]+"\s+(-?\d+) (-?\d+) \(net GND\)\(type fix\)\)', s)]
s = re.sub(r'\n\s*\(via "[^"]+"\s+-?\d+ -?\d+ \(net GND\)\(type fix\)\)', '', s)
wires = re.findall(r'\(wire\s*\(path (\S+) \d+\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\s+(-?\d+)\)\s*\(net GND\)[^\n]*', s)
s = re.sub(r'\n\s*\(wire\s*\(path \S+ \d+\s+-?\d+\s+-?\d+\s+-?\d+\s+-?\d+\)\s*\(net GND\)[^\n]*', '', s)
import os, pcbnew
_b = pcbnew.LoadBoard(os.path.join(os.path.dirname(os.path.abspath(p)), 'out.kicad_pcb'))
_u3 = next(f for f in _b.GetFootprints() if f.GetReference() == 'U3')
_pads = [q for q in _u3.Pads() if q.GetNumber() != '29']
_ex = _u3.GetPosition().x
_l = max(q.GetBoundingBox().GetRight() for q in _pads if q.GetPosition().x < _ex)
_r = min(q.GetBoundingBox().GetLeft() for q in _pads if q.GetPosition().x > _ex)
_t = min(q.GetBoundingBox().GetTop() for q in _pads); _bt = max(q.GetBoundingBox().GetBottom() for q in _pads)
_um = lambda v: int(round(pcbnew.ToMM(v) * 1000))
kw = f'\n    (keepout "" (polygon F.Cu 0 {_um(_l)} {-_um(_t)} {_um(_r)} {-_um(_t)} {_um(_r)} {-_um(_bt)} {_um(_l)} {-_um(_bt)}))'
print('Sperrfläche unter U3', pcbnew.ToMM(_l), pcbnew.ToMM(_r), pcbnew.ToMM(_t), pcbnew.ToMM(_bt))
ko = kw + ''.join(f'\n    (keepout "" (circle F.Cu 1000 {x} {y}))\n    (keepout "" (circle B.Cu 1000 {x} {y}))' for x, y in vias)
_m = re.search(r'\n    \(via "', s); assert _m, 'Einfuegepunkt fehlt'; s = s[:_m.start()] + ko + s[_m.start():]
open(p, 'w').write(s)
json.dump([(x / 1000, -y / 1000) for x, y in vias], open(out_json, 'w'))
print('GND-Leiterbahnen -> Sperrflächen', len(wires)); print('GND-Netz', n1, 'Klasse', n2, 'Vias -> Sperrflächen', len(vias))

# Netzklassen: KiCad exportiert nur kicad_default, daher Power/Motor hier nachtragen (Breite 0,35 mm)
import fnmatch
s = open(p).read()
m = re.search(r'\(class kicad_default((?:\s+(?:"[^"]*"|[^\s()]+))+)\s*\(circuit', s)
nets = re.findall(r'"[^"]*"|[^\s"]+', m.group(1))
all_nets = re.findall(r'\n\s*\(net ("[^"]*"|[^\s()]+)\n\s*\(pins', s)
CLS = {'Power': ['VS', '+5V', '/TRACK_A', '/TRACK_B'],
       'Motor': ['/MOT_*', 'Net-(U3-BR*', 'Net-(JP2-*', 'Net-(JP3-*']}
blocks = ''; moved = set()
for name, pats in CLS.items():
    sel = [n for n in all_nets if any(fnmatch.fnmatchcase(n.strip('"'), q) for q in pats) and n not in moved]
    moved |= set(sel)
    blocks += f'\n    (class {name} {" ".join(sel)}\n      (circuit\n        (use_via "Via[0-1]_600:300_um")\n      )\n      (rule\n        (width 350)\n        (clearance 200)\n      )\n    )'
    print('Klasse', name, len(sel), ' '.join(sel))
rest = [n for n in nets if n not in moved]
s = s[:m.start()] + '(class kicad_default ' + ' '.join(rest) + '\n      (circuit' + s[m.end():]
i = s.index('(class kicad_default'); j = s.index('\n    )', s.index('(rule', i)) + 6
s = s[:j] + blocks + s[j:]
open(p, 'w').write(s)
