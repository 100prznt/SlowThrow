"""GND-Vias aus gnd_vias.json wieder setzen, falls der SES-Import sie entfernt hat; Flächen füllen."""
import pcbnew, sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vias
src, js = sys.argv[1:3]
b = pcbnew.LoadBoard(src)
have = {tuple(round(v, 2) for v in pcbnew.ToMM(t.GetPosition())) for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T}
k = 0
for x, y in json.load(open(js)):
    if (round(x, 2), round(y, 2)) not in have: vias.add_via(b, x, y, 'cap', locked=True); k += 1
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save(src); print('wieder gesetzt', k)
# TMC-GND-Brücken (vor dem Routing als Sperrfläche berücksichtigt) wieder einsetzen
b = pcbnew.LoadBoard(src)
u3 = next(f for f in b.GetFootprints() if f.GetReference() == 'U3')
ep = next(p for p in u3.Pads() if p.GetNumber() == '29' and p.GetSize(pcbnew.F_Cu).x > pcbnew.FromMM(2))
ex = ep.GetPosition().x
have = {(t.GetStart().x, t.GetStart().y) for t in b.GetTracks() if t.GetNetname() == 'GND' and type(t).__name__ == 'PCB_TRACK'}
for p in u3.Pads():
    if p.GetNumber() in ('6', '13', '17', '22') and (p.GetPosition().x, p.GetPosition().y) not in have:
        t = pcbnew.PCB_TRACK(b); t.SetStart(p.GetPosition()); t.SetEnd(pcbnew.VECTOR2I(ex, p.GetPosition().y))
        t.SetWidth(pcbnew.FromMM(0.3)); t.SetLayer(pcbnew.F_Cu); t.SetNet(b.FindNet('GND')); t.SetLocked(True); b.Add(t)
pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save(src); print('TMC-GND-Brücken gesetzt')
