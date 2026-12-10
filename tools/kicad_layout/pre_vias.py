import pcbnew, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vias
src = sys.argv[1]
b = pcbnew.LoadBoard(src)
u3 = next(f for f in b.GetFootprints() if f.GetReference() == 'U3')
ep = next(p for p in u3.Pads() if p.GetNumber() == '29' and p.GetSize(pcbnew.F_Cu).x > pcbnew.FromMM(2))
ex = ep.GetPosition().x
for p in u3.Pads():
    if p.GetNumber() in ('6', '13', '17', '22'):
        t = pcbnew.PCB_TRACK(b); t.SetStart(p.GetPosition()); t.SetEnd(pcbnew.VECTOR2I(ex, p.GetPosition().y))
        t.SetWidth(pcbnew.FromMM(0.3)); t.SetLayer(pcbnew.F_Cu); t.SetNet(b.FindNet('GND')); t.SetLocked(True); b.Add(t)
b.Save(src); print('TMC-GND-Brücken gesetzt')
b = pcbnew.LoadBoard(src); print('Kondensator-Vias', vias.cap_vias(b)); b.Save(src)
for i in range(3):
    bad = vias.drc_violating_vias(src)
    if not bad: break
    b = pcbnew.LoadBoard(src); print('entfernt', vias.remove_at(b, bad)); b.Save(src)
# Vias, die beim Speichern das Netz eines überlappenden Pads übernommen haben, entfernen
b = pcbnew.LoadBoard(src); k = 0
for t in list(b.GetTracks()):
    if t.Type() == pcbnew.PCB_VIA_T and t.GetNetname() != 'GND': b.Delete(t); k += 1
b.Save(src); print('fremde Vias entfernt', k)
