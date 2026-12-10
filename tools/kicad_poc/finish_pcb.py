import pcbnew, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
src, ses, dst = sys.argv[1:4]
b = pcbnew.LoadBoard(src)
from placement import W, H, OX, OY
mm = pcbnew.VECTOR2I_MM
def P(x, y): return mm(OX + x, OY + y)
if ses != '-': print('ses', pcbnew.ImportSpecctraSES(b, ses))
# doppelte Segmente entfernen
seen = set()
for t in list(b.GetTracks()):
    if t.Type() != pcbnew.PCB_TRACE_T: continue
    a, c = (t.GetStart().x, t.GetStart().y), (t.GetEnd().x, t.GetEnd().y)
    k = (t.GetNetCode(), t.GetLayer(), min(a, c), max(a, c))
    if k in seen or a == c: b.Delete(t)
    else: seen.add(k)
# hängende Leiterbahnenden entfernen (KiCad-Konnektivität)
while True:
    b.BuildConnectivity(); c = b.GetConnectivity()
    dead = [t for t in b.GetTracks() if t.Type() == pcbnew.PCB_TRACE_T and c.TestTrackEndpointDangling(t, False)]
    if not dead: break
    for t in dead: b.Delete(t)
    print('entfernt', len(dead))
gnd = b.FindNet('GND')
for layer in (pcbnew.F_Cu, pcbnew.B_Cu):
    z = pcbnew.ZONE(b); z.SetLayer(layer); z.SetNet(gnd)
    o = z.Outline(); o.NewOutline()
    for x, y in [(0.3, 0.3), (W - 0.3, 0.3), (W - 0.3, H - 0.3), (0.3, H - 0.3)]: o.Append(P(x, y))
    z.SetLocalClearance(pcbnew.FromMM(0.3)); z.SetMinThickness(pcbnew.FromMM(0.25))
    z.SetPadConnection(pcbnew.ZONE_CONNECTION_THERMAL)
    z.SetThermalReliefGap(pcbnew.FromMM(0.3)); z.SetThermalReliefSpokeWidth(pcbnew.FromMM(0.5))
    z.SetIslandRemovalMode(pcbnew.ISLAND_REMOVAL_MODE_ALWAYS)
    b.Add(z)
tb = b.GetTitleBlock()
tb.SetTitle('SlowThrow PoC – ATtiny1614 + TMC2226'); tb.SetDate('2026-12-10'); tb.SetRevision('v1.0')
tb.SetCompany('RC-Art Solutions'); tb.SetComment(0, 'Testplatine Proof of Concept')
pcbnew.ZONE_FILLER(b).Fill(b.Zones())
b.Save(dst)
