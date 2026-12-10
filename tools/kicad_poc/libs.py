import os, copy, sys
sys.path.insert(0, os.path.dirname(__file__))
from sexp import *
from paths import symbol_lib
_cache = {}
def lib(name):
    if name not in _cache: _cache[name] = parse(open(symbol_lib(name)).read())
    return _cache[name]
def raw(libname, symname):
    for s in find(lib(libname), 'symbol'):
        if s[1] == symname: return s
    raise KeyError(f'{libname}:{symname}')
def flat(lib_id):
    """Symbol als eingebettete Definition (extends aufgelöst, Name mit Bibliothek)."""
    libname, symname = lib_id.split(':')
    s = copy.deepcopy(raw(libname, symname))
    ext = first(s, 'extends')
    if ext:
        parent = flat(f'{libname}:{ext[1]}')
        pname = ext[1]
        out = [Sym('symbol'), lib_id]
        props = {p[1]: p for p in find(s, 'property')}
        for item in parent[2:]:
            if isinstance(item, list) and item[0] == 'property' and item[1] in props:
                out.append(props.pop(item[1]))
            elif isinstance(item, list) and item[0] == 'symbol':
                sub = copy.deepcopy(item); sub[1] = sub[1].replace(pname, symname, 1); out.append(sub)
            else: out.append(item)
        # zusätzliche Properties des Kindes vor die Unter-Symbole
        idx = max(i for i, x in enumerate(out) if isinstance(x, list) and x[0] == 'property') + 1
        for p in props.values(): out.insert(idx, p); idx += 1
        return out
    s[1] = lib_id
    return s
def pins(lib_id):
    """Liste (nummer, name, x, y, winkel, typ) aller Pins (Einheit 1 / alle)."""
    s = flat(lib_id); res = []
    for sub in find(s, 'symbol'):
        for p in find(sub, 'pin'):
            at = first(p, 'at'); nm = first(p, 'name'); no = first(p, 'number')
            hide = any(isinstance(x, list) and x[0]=='hide' for x in p) or 'hide' in p
            res.append((no[1], nm[1], float(at[1]), float(at[2]), float(at[3]) if len(at) > 3 else 0.0, str(p[1]), hide))
    return res
