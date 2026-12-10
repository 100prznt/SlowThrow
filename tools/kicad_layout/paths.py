"""Gemeinsame Pfade, relativ zum Repository. Bibliotheken über Umgebungsvariablen, sonst Standardpfade von KiCad 10 unter Linux."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
PROJECT_DIR = os.path.join(REPO, 'hardware', 'SlowThrowDecoder_PoC')
RCA_LIB = os.environ.get('RCA_LIB', '')
KICAD_FOOTPRINT_DIR = os.environ.get('KICAD10_FOOTPRINT_DIR', '/usr/share/kicad/footprints')

def footprint_lib(name):
    if name.startswith('rca_'): return os.path.join(RCA_LIB, 'footprints', f'{name}.pretty')
    if name.startswith('SlowThrow_'): return os.path.join(REPO, 'hardware', 'libs', f'{name}.pretty')
    return os.path.join(KICAD_FOOTPRINT_DIR, f'{name}.pretty')
