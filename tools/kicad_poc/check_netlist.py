"""Vergleicht die exportierte Netzliste mit den vom Generator erwarteten Pin-Netzen."""
import json, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from netlist import load
expect = json.load(open(sys.argv[1]))
comps, nets = load(sys.argv[2])
bad = []
for key, net in expect.items():
    ref, pin = key.split(':')
    got = comps.get(ref, {}).get('pins', {}).get(pin, '').lstrip('/')
    if got != net: bad.append((key, net, got))
single = [n for n, nodes in nets.items() if len(nodes) == 1]
print(f'{len(expect)} Verbindungen geprüft, {len(bad)} Abweichungen; Netze mit nur einem Pin: {single}')
for b in bad: print('  ', b)
sys.exit(1 if bad else 0)
