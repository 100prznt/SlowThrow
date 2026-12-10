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
r = 5  # Eckradius = Abstand der Befestigungsbohrungen zum Rand
seg(r, 0, W - r, 0); seg(W, r, W, H - r); seg(W - r, H, r, H); seg(0, H - r, 0, r)
arc(r, r, 0, r, 90); arc(W - r, r, W - r, 0, 90); arc(W - r, H - r, W, H - r, 90); arc(r, H - r, r, H, 90)

# Befestigungsbohrungen M3 aus hardware/libs/SlowThrow_Mechanical.pretty:
# Bohrung 3,2 mm durchkontaktiert, Restring 7 mm, 8 Vias im Ring, an GND
HM = 5  # Randabstand der Bohrungen
for i, (x, y) in enumerate([(HM, HM), (W - HM, HM), (HM, H - HM), (W - HM, H - HM)]):
    fp = add_fp('SlowThrow_Mechanical', 'MountingHole_3.2mm_M3_Pad7mm_8Via', f'H{i+1}', 'M3', x, y)
    fp.Reference().SetVisible(False); fp.Value().SetLayer(pcbnew.F_Fab)
    for pd in fp.Pads(): pd.SetNet(netinfo['GND'])

# Texte
def text(t, x, y, size=1.0, layer='F', rot=0, just=None, bold=False):
    layer = {'F': pcbnew.F_SilkS, 'B': pcbnew.B_SilkS, 'BCu': pcbnew.B_Cu}[layer]
    tx = pcbnew.PCB_TEXT(b); tx.SetText(t); tx.SetPosition(P(x, y)); tx.SetLayer(layer)
    tx.SetTextSize(mm(size, size)); tx.SetTextThickness(pcbnew.FromMM(size * (0.2 if bold else 0.15)))
    tx.SetTextAngleDegrees(rot)
    if layer in (pcbnew.B_SilkS, pcbnew.B_Cu): tx.SetMirrored(True)
    if just == 'left': tx.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_LEFT)
    if just == 'right': tx.SetHorizJustify(pcbnew.GR_TEXT_H_ALIGN_RIGHT)
    b.Add(tx)
from placement import TEXTS, LOGOS
for t in TEXTS: text(*t[:3], **t[3] if len(t) > 3 else {})
# Tabellen auf der Rückseite mit Linien, Text linksbündig (von hinten gelesen)
from placement import TABLES
RH, PAD = 2.2, 0.5
for tb in TABLES:
    x0, y0, cols, rows = tb['x'], tb['y'], tb['cols'], tb['rows']
    wsum = sum(cols); hsum = RH * len(rows)
    if tb.get('rot') == 90:
        for k in range(len(rows) + 1):
            seg(x0 + k * RH, y0, x0 + k * RH, y0 + wsum, pcbnew.B_SilkS, 0.12 if k not in (0, 1, len(rows)) else 0.2)
        u = 0
        for k in range(len(cols) + 1):
            seg(x0, y0 + u, x0 + hsum, y0 + u, pcbnew.B_SilkS, 0.2 if k in (0, len(cols)) else 0.12)
            if k < len(cols): u += cols[k]
        for r, row in enumerate(rows):
            u = 0
            for c, cell in enumerate(row):
                text(cell, x0 + r * RH + RH / 2, y0 + u + PAD, size=1.0, layer='B', rot=90, just='left', bold=(r == 0))
                u += cols[c]
        continue
    for k in range(len(rows) + 1):
        seg(x0, y0 + k * RH, x0 - wsum, y0 + k * RH, pcbnew.B_SilkS, 0.12 if k not in (0, 1, len(rows)) else 0.2)
    u = 0
    for k in range(len(cols) + 1):
        seg(x0 - u, y0, x0 - u, y0 + hsum, pcbnew.B_SilkS, 0.2 if k in (0, len(cols)) else 0.12)
        if k < len(cols): u += cols[k]
    for r, row in enumerate(rows):
        u = 0
        for c, cell in enumerate(row):
            text(cell, x0 - u - PAD, y0 + r * RH + RH / 2, size=1.0, layer='B', just='left', bold=(r == 0))
            u += cols[c]
for lib, name, x, y, back, rot in LOGOS:
    fp = add_fp(lib, name, '', '', x, y, rot, back)
    fp.Reference().SetVisible(False); fp.Value().SetVisible(False)

import silk; silk.place_refs(b, P, W, H)
import fix_fields; fix_fields.fix(b, comps)
b.Save(PCB_OUT)
print('ok', len(comps))
