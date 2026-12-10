"""Gemeinsame Pfade. Bibliotheken über Umgebungsvariablen, sonst Standardpfade von KiCad 10 unter Linux."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
PROJECT_DIR = os.path.join(REPO, 'hardware', 'SlowThrowDecoder_PoC')
BUILD_DIR = os.path.join(HERE, 'build')
RCA_LIB = os.environ.get('RCA_LIB', '')
KICAD_SYMBOL_DIR = os.environ.get('KICAD10_SYMBOL_DIR', '/usr/share/kicad/symbols')
KICAD_FOOTPRINT_DIR = os.environ.get('KICAD10_FOOTPRINT_DIR', '/usr/share/kicad/footprints')

def symbol_lib(name):
    if name.startswith('rca_'): return os.path.join(RCA_LIB, 'symbols', f'{name}.kicad_sym')
    if name.startswith('SlowThrow_'): return os.path.join(REPO, 'hardware', 'libs', f'{name}.kicad_sym')
    return os.path.join(KICAD_SYMBOL_DIR, f'{name}.kicad_sym')

def footprint_lib(name):
    if name.startswith('rca_'): return os.path.join(RCA_LIB, 'footprints', f'{name}.pretty')
    if name.startswith('SlowThrow_'): return os.path.join(REPO, 'hardware', 'libs', f'{name}.pretty')
    return os.path.join(KICAD_FOOTPRINT_DIR, f'{name}.pretty')
