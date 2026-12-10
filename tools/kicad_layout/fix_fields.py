"""Felder der Footprints an den Schaltplan angleichen (Parität), Logos/Löcher als board-only."""
import pcbnew, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from netlist import load
def fix(b, comps):
    logo = 0
    for fp in b.GetFootprints():
        r = fp.GetReference()
        if r in comps:
            c = comps[r]
            for ft, val in ((pcbnew.FIELD_T_DATASHEET, c['ds']), (pcbnew.FIELD_T_DESCRIPTION, c['desc'])):
                fp.GetField(ft).SetText(val)
            fp.SetSheetname('SlowThrowDecoder_PoC'); fp.SetSheetfile('SlowThrowDecoder_PoC.kicad_sch')
        else:
            fp.SetBoardOnly(True)
            if not r:
                logo += 1; fp.SetReference(f'LOGO{logo}'); fp.Reference().SetVisible(False)
if __name__ == '__main__':
    b = pcbnew.LoadBoard(sys.argv[2]); fix(b, load(sys.argv[1])[0]); b.Save(sys.argv[2])
