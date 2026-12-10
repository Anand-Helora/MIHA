"""Diff ligne à ligne -> opérations JSON (c: copier lignes base [a,b), i: insérer texte), gzip + base64."""
import sys, json, gzip, base64, difflib, hashlib
def ops(base, new):
    a = base.split('\n'); b = new.split('\n')
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': out.append([i1, i2])
        else:
            if j2 > j1: out.append('\n'.join(b[j1:j2]))
    return out
def apply(base, o):
    a = base.split('\n'); r = []
    for x in o:
        if isinstance(x, list): r.extend(a[x[0]:x[1]])
        else: r.extend(x.split('\n'))
    return '\n'.join(r)
if __name__ == '__main__':
    base = open(sys.argv[1], encoding='utf-8').read(); new = open(sys.argv[2], encoding='utf-8').read()
    o = ops(base, new); assert apply(base, o) == new
    blob = base64.b64encode(gzip.compress(json.dumps(o, ensure_ascii=False).encode(), 9)).decode()
    open(sys.argv[3], 'w').write(blob)
    print(len(blob), hashlib.sha256(new.encode()).hexdigest()[:12])
