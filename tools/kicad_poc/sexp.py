# Minimaler S-Expression-Parser/-Schreiber für KiCad-Dateien
import re
TOK = re.compile(r'\s*(?:(\()|(\))|("(?:[^"\\]|\\.)*")|([^\s()"]+))')
class Sym(str): pass
def parse(text):
    pos = 0; stack = [[]]
    while True:
        m = TOK.match(text, pos)
        if not m or m.end() == pos: break
        pos = m.end()
        if m.group(1): stack.append([])
        elif m.group(2): t = stack.pop(); stack[-1].append(t)
        elif m.group(3): stack[-1].append(m.group(3)[1:-1].replace('\\"','"').replace('\\\\','\\'))
        elif m.group(4): stack[-1].append(Sym(m.group(4)))
    return stack[0][0]
def q(s): return '"' + s.replace('\\','\\\\').replace('"','\\"') + '"'
def dump(e, ind=0):
    if isinstance(e, list):
        head = [x for x in e if not isinstance(x, list)]
        subs = [x for x in e if isinstance(x, list)]
        s = '\t'*ind + '(' + ' '.join(dump(x) for x in head)
        if subs:
            # Reihenfolge beibehalten
            s = '\t'*ind + '('
            parts = []; first = True
            for x in e:
                if isinstance(x, list): parts.append('\n' + dump(x, ind+1))
                else: parts.append(('' if first else ' ') + dump(x))
                first = False
            s += ''.join(parts) + '\n' + '\t'*ind + ')'
            return s
        return s + ')'
    if isinstance(e, Sym): return str(e)
    if isinstance(e, (int,)): return str(e)
    if isinstance(e, float): return ('%.4f' % e).rstrip('0').rstrip('.') if e != int(e) else str(int(e))
    return q(e)
def find(e, key): return [x for x in e if isinstance(x, list) and x and x[0] == key]
def first(e, key):
    r = find(e, key); return r[0] if r else None
