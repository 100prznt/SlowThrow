"""GND-Vias nach TI SCAA082: Abblockkondensatoren direkt an die GND-Fläche, Stitching-Vias im Raster.
Kollidierende Vias werden per DRC wieder entfernt."""
import pcbnew, subprocess, re, tempfile, os

# Abblockkondensatoren (GND-Pad bekommt eigene Vias)
DECOUPLING = ['C2', 'C3', 'C4', 'C7', 'C8', 'C9', 'C10', 'C11']
VIA_D, VIA_DRILL = 0.6, 0.3

def add_via(b, x, y, tag, locked=False):
    v = pcbnew.PCB_VIA(b); v.SetPosition(pcbnew.VECTOR2I_MM(x, y))
    v.SetWidth(pcbnew.FromMM(VIA_D)); v.SetDrill(pcbnew.FromMM(VIA_DRILL))
    v.SetNet(b.FindNet('GND')); v.SetLocked(locked); b.Add(v)
    return v

def cap_vias(b):
    """Zwei Vias neben dem GND-Pad jedes Abblockkondensators, auf der vom Kondensator abgewandten Seite."""
    n = 0
    for fp in b.GetFootprints():
        pads = list(fp.Pads())
        if len(pads) != 2 or any(p.GetAttribute() != pcbnew.PAD_ATTRIB_SMD for p in pads): continue
        g = [p for p in pads if p.GetNetname() == 'GND']
        o = [p for p in pads if p.GetNetname() != 'GND']
        if not g or not o: continue
        gx, gy = pcbnew.ToMM(g[0].GetPosition()); ox, oy = pcbnew.ToMM(o[0].GetPosition())
        dx, dy = gx - ox, gy - oy; l = (dx * dx + dy * dy) ** 0.5; dx, dy = dx / l, dy / l
        sx, sy = pcbnew.ToMM(g[0].GetSize(pcbnew.F_Cu))
        along = (sx if abs(dx) > abs(dy) else sy) / 2 + 0.75
        px, py = -dy, dx
        for s in (-0.55, 0.55):
            vx, vy = gx + dx * along + px * s, gy + dy * along + py * s
            add_via(b, vx, vy, fp.GetReference(), locked=True)
            n += 1
    return n

def grid_vias(b, ox, oy, w, h, step=5.0, margin=2.5):
    """Stitching-Vias im 5-mm-Raster (Teil des 2,5-mm-Grundrasters), äußere Reihe 2,5 mm vom Umriss."""
    n = 0
    y = oy + margin
    while y < oy + h - margin + 1e-6:
        x = ox + margin
        while x < ox + w - margin + 1e-6:
            # nicht auf den Restring der Befestigungsbohrungen (Mitte 5 mm vom Rand, Ring 7 mm)
            rx, ry = x - ox, y - oy
            near = any(((rx - hx) ** 2 + (ry - hy) ** 2) ** 0.5 < 4.0 for hx in (5, w - 5) for hy in (5, h - 5))
            if not near: add_via(b, x, y, 'grid'); n += 1
            x += step
        y += step
    return n

def drc_violating_vias(path):
    """Positionen von GND-Vias, die in der DRC auffallen (Abstand, Bohrung, Pad, hängend, Courtyard)."""
    rpt = tempfile.mktemp(suffix='.rpt')
    subprocess.run(['kicad-cli', 'pcb', 'drc', '-o', rpt, path], capture_output=True)
    bad = set(); cur = None
    for line in open(rpt):
        if line.startswith('['):
            cur = line.split(']')[0][1:]
        m = re.match(r'\s+@\(([\d.]+) mm, ([\d.]+) mm\): Via \[GND\]', line)
        if m and cur not in ('unconnected_items', 'via_dangling'):
            bad.add((round(float(m.group(1)), 3), round(float(m.group(2)), 3)))
    os.remove(rpt)
    return bad

def remove_at(b, pos, only_unlocked=False):
    k = 0
    for t in list(b.GetTracks()):
        if t.Type() != pcbnew.PCB_VIA_T or t.GetNetname() != 'GND': continue
        if only_unlocked and t.IsLocked(): continue
        x, y = pcbnew.ToMM(t.GetPosition())
        if (round(x, 3), round(y, 3)) in pos:
            for tr in list(b.GetTracks()):
                if tr.Type() == pcbnew.PCB_TRACE_T and tr.GetEnd() == t.GetPosition() and tr.IsLocked(): b.Delete(tr)
            b.Delete(t); k += 1
    return k

def isolated_gnd_vias(b):
    """GND-Vias ohne Kontakt zur GND-Fläche auf beiden Lagen oder zu einer Leiterbahn."""
    out = []
    zones = [z for z in b.Zones() if z.GetNetname() == 'GND']
    for t in b.GetTracks():
        if t.Type() != pcbnew.PCB_VIA_T or t.GetNetname() != 'GND': continue
        p = t.GetPosition()
        layers = sum(1 for z in zones for L in (pcbnew.F_Cu, pcbnew.B_Cu)
                     if z.IsOnLayer(L) and z.HitTestFilledArea(L, p, 0))
        if layers < 2: out.append(t)
    return out
