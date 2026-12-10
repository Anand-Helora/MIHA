#!/usr/bin/env python3
"""Copie Python de l'UDF LargeurTexte (App.Formulas.en.pfx:233) pour vérifier les seuils proposés (COORD-1)."""
import sys
def largeur(t, taille, gras=False):
    s = 0.0
    for c in t:
        if c == ' ': f = 0.27
        elif c in "iljI'.,·:;|!": f = 0.25
        elif c in "frt()-/": f = 0.36
        elif c in "mwMW": f = 0.84
        elif c in "0123456789": f = 0.55
        elif c.upper() == c and c.lower() != c: f = 0.63
        else: f = 0.53
        s += f
    import math
    return math.ceil(taille * 1.3333 * (1.06 if gras else 1) * s)
if __name__ == '__main__':
    for t, taille, gras in [("AM · Courant vagabonds, induits, électrostatiques", 15, True),
                            ("AA · Température ambiante", 15, True), ("AF · Agents corrosifs ou polluants", 15, True),
                            ("BE · Nature des matières traitées ou entreposées", 15, True),
                            ("Présence nuisible de courants vagabonds", 11, False), ("Présence nuisible de radiations électromagnétiques", 11, False),
                            ("Absence de présence nuisible des courants vagabonds, des radiations électromagnétiques, des rayonnements ionisants ou", 11, False)]:
        print(f'{largeur(t, taille, gras):5d} px  taille {taille}  {t}')
