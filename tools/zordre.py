"""Ordre d'empilement : un contrôle cliquable (OnSelect) doit être AU-DESSUS (plus loin dans la liste des enfants)
des étiquettes / images / rectangles décoratifs qu'il recouvre, sinon ceux-ci prennent le clic (Studio, contrôles classiques).
Analyse (et correction avec --corrige) des écrans YAML."""
import sys, re, yaml, glob

def num(v):
    if v is None: return None
    s = str(v).strip()
    if s.startswith('='): s = s[1:]
    if re.fullmatch(r'[-+*/(). 0-9]+', s):
        try: return float(eval(s))
        except Exception: return None
    return None

def bbox(p):
    x, y, w, h = (num(p.get(k)) for k in ('X', 'Y', 'Width', 'Height'))
    if None in (x, y, w, h): return None
    return (x, y, x + w, y + h)

def clic(p):
    o = p.get('OnSelect')
    return o is not None and str(o).strip() not in ('=false', 'false', '=')

def dedans(a, b, m=2):  # a contenu dans b (marge m)
    return a[0] >= b[0] - m and a[1] >= b[1] - m and a[2] <= b[2] + m and a[3] <= b[3] + m

def traite(enfants, chemin, rapport, corrige):
    # récursion d'abord
    for c in enfants:
        for n, v in c.items():
            if 'Children' in v:
                traite(v['Children'], chemin + [n], rapport, corrige)
    noms = [list(c.keys())[0] for c in enfants]
    props = [list(c.values())[0].get('Properties', {}) for c in enfants]
    ctl = [list(c.values())[0].get('Control', '') for c in enfants]
    i = 0
    while i < len(enfants):
        p = props[i]
        if clic(p) and not ctl[i].startswith('Gallery'):
            b = bbox(p)
            gene = []
            for j in range(i + 1, len(enfants)):
                q = props[j]
                if clic(q) or 'OnSelect' in q or ctl[j].startswith(('Gallery', 'Group')): continue
                bq = bbox(q)
                if b is None or bq is None:
                    continue
                if dedans(bq, b):
                    gene.append(j)
            if gene:
                rapport.append(('/'.join(chemin), noms[i], [noms[j] for j in gene]))
                if corrige:
                    k = max(gene)
                    e = enfants.pop(i); enfants.insert(k, e)
                    noms.insert(k, noms.pop(i)); props.insert(k, props.pop(i)); ctl.insert(k, ctl.pop(i))
                    continue  # l'élément suivant est maintenant à l'indice i
        i += 1

if __name__ == '__main__':
    corrige = '--corrige' in sys.argv
    fichiers = [a for a in sys.argv[1:] if not a.startswith('--')]
    tot = 0
    for f in fichiers:
        d = yaml.safe_load(open(f, encoding='utf-8'))
        rapport = []
        for nom, e in d['Screens'].items():
            traite(e.get('Children', []), [nom], rapport, corrige)
        tot += len(rapport)
        print(f.split('/')[-1], len(rapport))
        for r in rapport[:200]: print('   ', r[0].split('/')[-1], r[1], '<-', ', '.join(r[2])[:150])
    print('total', tot)
