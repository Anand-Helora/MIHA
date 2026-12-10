#!/usr/bin/env python3
"""T25 PA : analyse ligne à ligne des écrans YAML de rounds/T25/app/screens.

Produit une liste de propriétés : (écran, contrôle, type, parent, propriété, formule, ligne).
Lecture seule. Usage : import pa_parse ; pa_parse.charger()
"""
import os, re, json, sys

APP = "/home/claude/miha/rounds/T25/app"
SCR = os.path.join(APP, "screens")

RX_CTRL = re.compile(r'^(\s*)- ([A-Za-z0-9_]+):\s*$')
RX_SCREEN = re.compile(r'^  ([A-Za-z0-9_]+):\s*$')
RX_PROP = re.compile(r'^(\s*)([A-Za-z0-9_]+):\s*(.*)$')


def lire_ecran(chemin):
    lignes = open(chemin, encoding="utf-8").read().split("\n")
    props = []
    ecran = None
    pile = []  # (indent, nom)
    types = {}
    i = 0
    n = len(lignes)
    courant = None
    dans_props = False
    while i < n:
        l = lignes[i]
        m = RX_SCREEN.match(l)
        if m and ecran is None:
            ecran = m.group(1)
            courant = ecran
            pile = [(2, ecran)]
            i += 1
            continue
        m = RX_CTRL.match(l)
        if m:
            ind = len(m.group(1))
            while pile and pile[-1][0] >= ind:
                pile.pop()
            parent = pile[-1][1] if pile else ecran
            courant = m.group(2)
            pile.append((ind, courant))
            types[courant] = {"parent": parent, "ligne": i + 1, "type": None}
            dans_props = False
            i += 1
            continue
        m = RX_PROP.match(l)
        if m:
            ind, cle, val = len(m.group(1)), m.group(2), m.group(3)
            if cle == "Control" and courant in types:
                types[courant]["type"] = val.strip()
                i += 1
                continue
            if cle in ("Properties",):
                dans_props = True
                i += 1
                continue
            if cle in ("Children", "Variant", "Layout", "ComponentName", "IsLocked", "Group", "Screens"):
                dans_props = False if cle == "Children" else dans_props
                i += 1
                continue
            if dans_props:
                debut = i + 1
                if val.strip() in ("|-", "|", ">-", "|+"):
                    corps = []
                    j = i + 1
                    while j < n and (lignes[j].strip() == "" or len(lignes[j]) - len(lignes[j].lstrip()) > ind):
                        corps.append(lignes[j])
                        j += 1
                    # retirer l'indentation commune
                    nonvides = [c for c in corps if c.strip()]
                    k = min((len(c) - len(c.lstrip()) for c in nonvides), default=0)
                    formule = "\n".join(c[k:] for c in corps).rstrip()
                    i = j
                else:
                    formule = val
                    i += 1
                props.append({"ecran": ecran, "ctrl": courant, "prop": cle, "f": formule, "ligne": debut,
                              "fichier": os.path.basename(chemin)})
                continue
        i += 1
    return ecran, types, props


def charger():
    ecrans = {}
    toutes = []
    for f in sorted(os.listdir(SCR)):
        if f.endswith(".yaml"):
            e, types, props = lire_ecran(os.path.join(SCR, f))
            ecrans[e] = {"types": types, "props": props, "fichier": f}
            toutes.extend(props)
    return ecrans, toutes


def formules_app(nom="App.Formulas.en.pfx"):
    """Formules nommées : nom -> (ligne, texte). Une formule = du nom jusqu'au ';' de fin de niveau 0."""
    txt = open(os.path.join(APP, nom), encoding="utf-8").read()
    res = {}
    lignes = txt.split("\n")
    i = 0
    buf = []
    debut = None
    prof = 0
    dans_ch = False
    for no, l in enumerate(lignes, 1):
        if not buf and (l.startswith("//") or not l.strip()):
            continue
        if not buf:
            debut = no
        buf.append(l)
        # compter les parenthèses hors chaînes
        for c in l:
            if c == '"':
                dans_ch = not dans_ch
            elif not dans_ch:
                if c in "({[":
                    prof += 1
                elif c in ")}]":
                    prof -= 1
        if prof == 0 and not dans_ch and l.rstrip().endswith(";"):
            t = "\n".join(buf)
            m = re.match(r'\s*([A-Za-z0-9_]+)\s*(\(|:=|=)', t)
            if m:
                res[m.group(1)] = (debut, t)
            buf = []
    return res


if __name__ == "__main__":
    ecrans, toutes = charger()
    print(len(ecrans), "écrans,", len(toutes), "propriétés")
    for e, d in ecrans.items():
        print(e, len(d["types"]), "contrôles", len(d["props"]), "propriétés")
    fx = formules_app()
    print(len(fx), "formules nommées")
