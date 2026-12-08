"""Conversion Power Fx invariant (en-US) -> locale FR de la barre de formule.

Hors chaînes et hors identifiants entre apostrophes :
  ','  -> ';'   (séparateur d'arguments / d'enregistrements)
  ';'  -> ';;'  (chaînage)
  '.' entre deux chiffres -> ','  (décimale)
Les commentaires // et /* */ sont laissés tels quels.
"""
import re, sys


def to_fr(src: str) -> str:
    out = []
    i, n = 0, len(src)
    while i < n:
        c = src[i]
        # chaîne "..." avec "" échappé
        if c == '"':
            j = i + 1
            while j < n:
                if src[j] == '"':
                    if j + 1 < n and src[j + 1] == '"':
                        j += 2
                        continue
                    break
                j += 1
            out.append(src[i:j + 1]); i = j + 1; continue
        # identifiant 'xxx' avec '' échappé
        if c == "'":
            j = i + 1
            while j < n:
                if src[j] == "'":
                    if j + 1 < n and src[j + 1] == "'":
                        j += 2
                        continue
                    break
                j += 1
            out.append(src[i:j + 1]); i = j + 1; continue
        # commentaires
        if src.startswith('//', i):
            j = src.find('\n', i)
            j = n if j < 0 else j
            out.append(src[i:j]); i = j; continue
        if src.startswith('/*', i):
            j = src.find('*/', i + 2)
            j = n if j < 0 else j + 2
            out.append(src[i:j]); i = j; continue
        if c == ',':
            out.append(';'); i += 1; continue
        if c == ';':
            out.append(';;'); i += 1; continue
        if c == '.' and i > 0 and src[i - 1].isdigit() and i + 1 < n and src[i + 1].isdigit():
            # vérifier que le nombre ne fait pas partie d'un identifiant (ex. Label1.2 n'existe pas en Fx)
            k = i - 1
            while k >= 0 and src[k].isdigit():
                k -= 1
            if k < 0 or not (src[k].isalpha() or src[k] == '_'):
                out.append(','); i += 1; continue
        out.append(c); i += 1
    return ''.join(out)


if __name__ == '__main__':
    tests = [
        ('RGBA(0, 158, 153, 0.10)', 'RGBA(0; 158; 153; 0,10)'),
        ('Set(a, 1); Set(b, "x,y;z")', 'Set(a; 1);; Set(b; "x,y;z")'),
        ("LookUp('Liste des sites', Nom = \"a\", Titre)", "LookUp('Liste des sites'; Nom = \"a\"; Titre)"),
        ('App.Theme.Colors.Primary', 'App.Theme.Colors.Primary'),
        ('f(x: Text): Text = x & ".5";', 'f(x: Text): Text = x & ".5";;'),
        ('Label1.Width * 0.5', 'Label1.Width * 0,5'),
    ]
    for a, b in tests:
        r = to_fr(a)
        assert r == b, (a, r, b)
    print('ok', len(tests))
    if len(sys.argv) > 1:
        print(to_fr(open(sys.argv[1]).read()))
