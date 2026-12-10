"""Referenzen im Bestückungsdruck kollisionsfrei setzen (gieriges Verfahren über Rechtecke)."""
import pcbnew
def bb(o, infl=0.0):
    r = o.GetBoundingBox(); return (pcbnew.ToMM(r.GetLeft()) - infl, pcbnew.ToMM(r.GetTop()) - infl,
                                    pcbnew.ToMM(r.GetRight()) + infl, pcbnew.ToMM(r.GetBottom()) + infl)
def hit(a, c): return not (a[2] <= c[0] or c[2] <= a[0] or a[3] <= c[1] or c[3] <= a[1])
def place_refs(b, P, W, H):
    obst = []
    for fp in b.GetFootprints():
        for pad in fp.Pads():
            if pad.IsOnLayer(pcbnew.F_Cu) or pad.GetAttribute() == pcbnew.PAD_ATTRIB_PTH or pad.GetAttribute() == pcbnew.PAD_ATTRIB_NPTH:
                obst.append(bb(pad, 0.25))
        for g in fp.GraphicalItems():
            if g.GetLayer() == pcbnew.F_SilkS and g.Type() != pcbnew.PCB_TEXT_T: obst.append(bb(g, 0.15))
    for d in b.GetDrawings():
        if d.GetLayer() == pcbnew.F_SilkS: obst.append(bb(d, 0.15))
    ox, oy = pcbnew.ToMM(P(0, 0))
    inside = lambda r: r[0] > ox + 0.5 and r[1] > oy + 0.5 and r[2] < ox + W - 0.5 and r[3] < oy + H - 0.5
    fps = sorted(b.GetFootprints(), key=lambda f: -pcbnew.ToMM(f.GetBoundingBox(False).GetArea()))
    for fp in fps:
        ref = fp.Reference()
        if not ref.IsVisible() or not fp.GetReference(): continue
        box = fp.GetBoundingBox(False, False); l, t, r, bt = [pcbnew.ToMM(v) for v in (box.GetLeft(), box.GetTop(), box.GetRight(), box.GetBottom())]
        cx, cy = (l + r) / 2, (t + bt) / 2
        cands = []
        for d in (0.9, 1.6, 2.4):
            cands += [(cx, t - d, 0), (cx, bt + d, 0), (l - d, cy, 90), (r + d, cy, 90), (l - d - 1, cy, 0), (r + d + 1, cy, 0)]
        ok = False
        for x, y, rot in cands:
            ref.SetTextAngleDegrees(rot); ref.SetPosition(pcbnew.VECTOR2I_MM(x, y))
            rb = bb(ref, 0.1)
            if inside(rb) and not any(hit(rb, o) for o in obst):
                obst.append(rb); ok = True; break
        if not ok:
            ref.SetVisible(False); print('Referenz ausgeblendet:', fp.GetReference())
