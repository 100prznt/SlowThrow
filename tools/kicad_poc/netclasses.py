import json, sys
p = sys.argv[1]
j = json.load(open(p))
ns = j['net_settings']
base = dict(ns['classes'][0])
def cls(name, tw, cl, vd, vdr, prio):
    c = dict(base); c.update(name=name, track_width=tw, clearance=cl, via_diameter=vd, via_drill=vdr, priority=prio); return c
ns['classes'] = [cls('Default', 0.25, 0.15, 0.6, 0.3, 2147483647),
                 cls('Power', 0.4, 0.15, 0.8, 0.4, 0),
                 cls('Motor', 0.4, 0.15, 0.8, 0.4, 1)]
ns['netclass_patterns'] = [{'netclass': 'Power', 'pattern': p} for p in ('VS', 'GND', '/TRACK_A', '/TRACK_B')] + \
                          [{'netclass': 'Motor', 'pattern': p} for p in ('/MOT_*', '/SENSE_*')]
r = j['board']['design_settings']['rules']; r['min_clearance'] = 0.15; r['min_resolved_spokes'] = 1
json.dump(j, open(p, 'w'), indent=2)
