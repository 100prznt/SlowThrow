import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sexp import parse, find, first
def load(path):
    n = parse(open(path).read())
    comps = {}
    for c in find(first(n, 'components'), 'comp'):
        ref = first(c, 'ref')[1]
        ds = first(c, 'datasheet'); de = first(c, 'description')
        comps[ref] = dict(ds=ds[1] if ds else '', desc=de[1] if de else '', value=first(c, 'value')[1], fp=first(c, 'footprint')[1], uuid=first(c, 'tstamps')[1], pins={})
    nets = {}
    for net in find(first(n, 'nets'), 'net'):
        name = first(net, 'name')[1]
        for nd in find(net, 'node'):
            r, p = first(nd, 'ref')[1], first(nd, 'pin')[1]
            comps[r]['pins'][p] = name
            nets.setdefault(name, []).append((r, p))
    return comps, nets
