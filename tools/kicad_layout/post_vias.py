import pcbnew, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import vias
from placement import W, H, OX, OY
src = sys.argv[1]
b = pcbnew.LoadBoard(src); print('Raster-Vias', vias.grid_vias(b, OX, OY, W, H)); b.Save(src)
for i in range(4):
    bad = vias.drc_violating_vias(src)
    b = pcbnew.LoadBoard(src)
    k = vias.remove_at(b, bad, only_unlocked=True) if bad else 0
    pcbnew.ZONE_FILLER(b).Fill(b.Zones())
    # Raster-Vias, die beim Speichern ein fremdes Netz übernommen haben
    gx0 = gy0 = 2.5
    for t in list(b.GetTracks()):
        if t.Type() == pcbnew.PCB_VIA_T and t.GetNetname() != 'GND' and not t.IsLocked():
            x, y = pcbnew.ToMM(t.GetPosition()); fx, fy = (x - OX - gx0) / 5, (y - OY - gy0) / 5
            if abs(fx - round(fx)) < 1e-4 and abs(fy - round(fy)) < 1e-4: b.Delete(t); k += 1
    iso = vias.isolated_gnd_vias(b); iso = [t for t in iso if not t.IsLocked()]
    for t in iso: b.Delete(t)
    pcbnew.ZONE_FILLER(b).Fill(b.Zones()); b.Save(src)
    print('Runde', i, 'DRC', k, 'isoliert', len(iso))
    if not k and not iso: break
n = sum(1 for t in b.GetTracks() if t.Type() == pcbnew.PCB_VIA_T and t.GetNetname() == 'GND' and not t.IsLocked())
print('Raster-Vias übrig', n)
