"""Baut SlowThrowDecoder_PoC.kicad_pcb: Footprints aus der Netzliste, Platzierung, Umriss, Texte, Zonen."""
import pcbnew, sys, json
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from netlist import load
from placement import PLACE, W, H, OX, OY
from paths import footprint_lib as libpath
NET, PCB_IN, PCB_OUT = sys.argv[1:4]
comps, nets = load(NET)
mm = pcbnew.VECTOR2I_MM
def P(x, y): return mm(OX + x, OY + y)

b = pcbnew.LoadBoard(PCB_IN)
# bestehenden Inhalt entfernen (Einstellungen und Schriftfeld bleiben)
for item in list(b.GetFootprints()) + list(b.GetDrawings()) + list(b.GetTracks()) + list(b.Zones()):
    b.Delete(item)

netinfo = {}
for name in nets:
    ni = pcbnew.NETINFO_ITEM(b, name); b.Add(ni); netinfo[name] = ni

def add_fp(lib, name, ref, value, x, y, rot=0, back=False):
    fp = pcbnew.FootprintLoad(libpath(lib), name)
    fp.SetFPID(pcbnew.LIB_ID(lib, name))
    fp.SetReference(ref); fp.SetValue(value)
    b.Add(fp)
    fp.SetPosition(P(x, y)); fp.SetOrientationDegrees(rot)
    if back: fp.Flip(P(x, y), pcbnew.FLIP_DIRECTION_LEFT_RIGHT)
    return fp

missing = [r for r in comps if r not in PLACE]
if missing: raise SystemExit(f'ohne Platz: {missing}')
for ref, c in comps.items():
    x, y, rot = PLACE[ref][:3]
    lib, name = c['fp'].split(':')
    fp = add_fp(lib, name, ref, c['value'], x, y, rot)
    fp.SetPath(pcbnew.KIID_PATH('/' + c['uuid']))
    for pad in fp.Pads():
        n = c['pins'].get(pad.GetNumber())
        if n: pad.SetNet(netinfo[n])
    # Referenz klein, Wert nur auf Fab
    fp.Reference().SetTextSize(mm(1.0, 1.0)); fp.Reference().SetTextThickness(pcbnew.FromMM(0.15))
    fp.Value().SetLayer(pcbnew.F_Fab)
    if len(PLACE[ref]) > 3:   # Referenz-Position relativ
        dx, dy, rr = PLACE[ref][3]
        fp.Reference().SetPosition(P(x + dx, y + dy)); fp.Reference().SetTextAngleDegrees(rr)

# Umriss mit abgerundeten Ecken
def seg(x1, y1, x2, y2, layer=pcbnew.Edge_Cuts, w=0.1):
    s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_SEGMENT)
    s.SetStart(P(x1, y1)); s.SetEnd(P(x2, y2)); s.SetLayer(layer); s.SetWidth(pcbnew.FromMM(w)); b.Add(s)
def arc(cx, cy, sx, sy, ang):
    s = pcbnew.PCB_SHAPE(b); s.SetShape(pcbnew.SHAPE_T_ARC)
    s.SetCenter(P(cx, cy)); s.SetStart(P(sx, sy)); s.SetArcAngleAndEnd(pcbnew.EDA_ANGLE(ang, pcbnew.DEGREES_T), True)
    s.SetLayer(pcbnew.Edge_Cuts); s.SetWidth(pcbnew.FromMM(0.1)); b.Add(s)
r = 2
seg(r, 0, W - r, 0); seg(W, r, W, H - r); seg(W - r, H, r, H); seg(0, H - r, 0, r)
arc(r, r, 0, r, 90); arc(W - r, r, W - r, 0, 90); arc(W - r, H - r, W, H - r, 90); arc(r, H - r, r, H, 90)

# Befestigungslöcher M3
for i, (x, y) in enumerate([(3.5, 3.5), (W - 3.5, 3.5), (3.5, H - 3.5), (W - 3.5, H - 3.5)]):
    add_fp('MountingHole', 'MountingHole_3.2mm_M3', f'H{i+1}', 'M3', x, y).Reference().SetVisible(False)

# Texte
def text(t, x, y, size=1.0, layer='F', rot=0, just=None, bold=False):
    layer = pcbnew.F_SilkS if layer == 'F' else pcbnew.B_SilkS
    tx = pcbnew.PCB_TEXT(b); tx.SetText(t); tx.SetPosition(P(x, y)); tx.SetLayer(layer)
    tx.SetTextSize(mm(size, size)); tx.SetTextThickness(pcbnew.FromMM(size * (0.2 if bold else 0.15)))
    tx.SetTextAngleDegrees(rot)
    if layer in (pcbnew.B_SilkS, pcbnew.B_Cu): tx.SetMirrored(True)
    if just == 'left': tx.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
    if just == 'right': tx.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_RIGHT)
    b.Add(tx)
from placement import TEXTS, LOGOS
for t in TEXTS: text(*t[:3], **t[3] if len(t) > 3 else {})
for lib, name, x, y, back in LOGOS:
    fp = add_fp(lib, name, '', '', x, y, 0, back)
    fp.Reference().SetVisible(False); fp.Value().SetVisible(False)

import silk; silk.place_refs(b, P, W, H)
import fix_fields; fix_fields.fix(b, comps)
b.Save(PCB_OUT)
print('ok', len(comps))
