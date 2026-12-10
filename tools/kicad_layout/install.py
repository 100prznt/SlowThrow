"""Geroutete Platine ins Projekt übernehmen: Sim.Pins der LEDs ergänzen (Schaltplan-Abgleich), speichern.
Aufruf: install.py <routed.kicad_pcb> <Projekt.kicad_pcb>"""
import pcbnew, sys
src, dst = sys.argv[1:3]
b = pcbnew.LoadBoard(src)
for f in b.GetFootprints():
    if f.GetReference() in ('D3', 'D4', 'D5'):
        f.SetField('Sim.Pins', '1=K 2=A'); fl = f.GetField('Sim.Pins'); fl.SetVisible(False); fl.SetLayer(pcbnew.F_Fab)
b.Save(dst); print('übernommen nach', dst)
