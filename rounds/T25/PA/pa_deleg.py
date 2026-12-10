#!/usr/bin/env python3
"""T25 PA : appels aux sources SharePoint dans les formules, avec la fonction englobante et le prédicat.

But : retrouver les 65 avertissements de délégation de Studio et les classer (vrai risque / bruit).
Pour chaque occurrence : écran/contrôle.propriété:ligne, source, fonction appelante, extrait.
"""
import re, sys
from collections import defaultdict, Counter
sys.path.insert(0, "/home/claude/miha/rounds/T25/PA")
import pa_parse

SOURCES = {
    "BIM-DataSheet": 2, "BIM-Entretien": 2, "BIM-Garanties": 2, "Exports MIHA": 4, "HEL-Element": 128,
    "HEL-ELEMENT-FILES": 130, "HEL-Element-Type": 70, "HEL-ISE": 57626, "HEL-ISE_Influences_Externes": 34,
    "Heloise - Room Change Request": 25, "Heloise - Room Change Request Details": 14, "Helora - Business Units": 402,
    "Journal des exports": 0, "Journal des modifications des projets": 2, "Liste des pôles": 8,
    "Liste des projets": 276, "Liste des sites": 108, "MIHA - Index de recherche": 6051,
    "MIHA - Journal des locaux": 0, "MIHA - Paramètres": 10, "PRISME": 312,
    "REF_Influences_Externes_RGIE_COMPLETE": 68,
}

ecrans, toutes = pa_parse.charger()
fx = pa_parse.formules_app()


def appelant(s, i):
    """Nom de la fonction dont l'appel contient la position i (niveau immédiatement englobant)."""
    prof = 0
    j = i - 1
    while j >= 0:
        c = s[j]
        if c == ")":
            prof += 1
        elif c == "(":
            if prof == 0:
                m = re.search(r"([A-Za-z_][A-Za-z0-9_]*)\s*$", s[:j])
                return (m.group(1) if m else "?"), j
            prof -= 1
        j -= 1
    return "", -1


def fin_appel(s, j):
    prof = 0
    k = j
    while k < len(s):
        if s[k] == "(":
            prof += 1
        elif s[k] == ")":
            prof -= 1
            if prof == 0:
                return k
        k += 1
    return len(s)


def occurrences(texte):
    out = []
    for src in SOURCES:
        motif = re.escape(src)
        if re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", src):
            rx = re.compile(r"(?<![A-Za-z0-9_.'\"])" + motif + r"(?![A-Za-z0-9_'])")
        else:
            rx = re.compile(r"'" + motif.replace("'", "''") + r"'")
        for m in rx.finditer(texte):
            # ignorer les occurrences dans une chaîne
            avant = texte[:m.start()]
            if avant.count('"') % 2 == 1:
                continue
            f, j = appelant(texte, m.start())
            k = fin_appel(texte, j) if j >= 0 else m.end()
            out.append((src, f, texte[j - len(f):k + 1] if j >= 0 else texte[m.start():m.end()]))
    return out


lignes = []
for p in toutes:
    for src, f, ext in occurrences(p["f"]):
        lignes.append((f'{p["ecran"]}/{p["ctrl"]}.{p["prop"]}:{p["ligne"]}', p["ecran"], src, f, ext))
for n, (l, t) in fx.items():
    for src, f, ext in occurrences(t):
        lignes.append((f'App.Formulas:{n}:{l}', "App", src, f, ext))

if __name__ == "__main__":
    print(len(lignes), "occurrences de sources")
    print(Counter(x[3] for x in lignes))
    vus = set()
    for ou, ecran, src, f, ext in sorted(lignes, key=lambda x: (x[1], x[2], x[0])):
        cle = (ecran, src, f, ext[:300])
        rep = cle in vus
        vus.add(cle)
        print(f"{ou} | {src} ({SOURCES[src]}) | {f} | {'(idem) ' if rep else ''}{ext[:400]}")


# ------------------------------------------------------------------ classement (doc Microsoft, connecteur SharePoint)
# Doc : learn.microsoft.com/power-apps/maker/canvas-apps/connections/connection-sharepoint-online, tableau « délégable »
# (=, Filter, LookUp, StartsWith sur Texte ; types complexes : selon le sous-champ ; Sort non délégable sur types complexes ;
# ID : seul « = » ; IsBlank et Not non délégables) ; ForAll n'est pas une fonction délégable.
LIMITE = 2000


def famille(src, f, ext):
    e = ext
    if f in ("Patch", "Remove", "Defaults") or (f == "Collect" and not e.startswith("Collect(col")):
        return "écriture", "pas de délégation (écriture)", "bruit"
    if f in ("DataSourceInfo", "Choices"):
        return "métadonnées", "pas de lecture de lignes", "bruit"
    if f == "ForAll":
        return "ForAll sur la source", "NON délégable (ForAll) : lignes au-delà de la limite ignorées", \
            "vrai risque au-delà de %d lignes (aujourd'hui %d)" % (LIMITE, SOURCES[src])
    if f in ("ClearCollect", "Collect") and re.match(r"(Clear)?Collect\(\w+,\s*'[^']+'\)$", e.strip()):
        return "lecture entière", "pas un filtre : collection plafonnée à la limite de lignes", \
            ("vrai risque au-delà de %d lignes (aujourd'hui %d)" % (LIMITE, SOURCES[src]))
    if re.search(r"\.Id\s*=", e):
        return "Lookup .Id =", "délégable d'après la doc (sous-champ Id, « = ») ; avertissement possible dans Studio", \
            "à vérifier (si non délégué : journal ou justificatifs incomplets au-delà de %d lignes)" % LIMITE
    if re.search(r"'?[\w ]+'?\.Value\s*=", e):
        return "Choix .Value =", "délégable d'après la doc (sous-champ texte, « = »)", "bruit"
    if "User()" in e:
        return "User().Email", "délégable (constante évaluée une fois)", "bruit"
    if "StartsWith(" in e:
        return "StartsWith(Texte)", "délégable", "bruit"
    if re.search(r"\bID\s*=", e):
        return "ID =", "délégable (seul « = » sur ID)", "bruit"
    if f == "Sort":
        return "Sort par ID", "délégable", "bruit"
    return "comparaison « = » Texte/Nombre", "délégable", "bruit"


def classer():
    from collections import OrderedDict
    fam = OrderedDict()
    for ou, ecran, src, f, ext in lignes:
        k = famille(src, f, ext)
        fam.setdefault(k, []).append((ou, src, ext))
    return fam


if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "--classer":
    fam = classer()
    for (nom, deleg, verdict), l in fam.items():
        print(f"\n### {nom} — {deleg} — verdict : {verdict} — {len(l)} appels")
        vus = set()
        for ou, src, ext in l:
            k = (ou.split(":")[0], src, ext[:90])
            if k in vus:
                continue
            vus.add(k)
            print(f"   {ou} | {src} ({SOURCES[src]} él.) | {ext[:150]}")

if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "--croiser":
    # sys.argv[2] : fichier relevé dans Studio, une ligne « contrôle.Propriété » (ou « App.Formulas ») par avertissement
    fam = classer()
    index = {}
    for (nom, deleg, verdict), l in fam.items():
        for ou, src, ext in l:
            cp = ou.split("/")[-1].split(":")[0] if "/" in ou else "App.Formulas"
            index.setdefault(cp, []).append((nom, verdict, src, ext[:120]))
    for ligne in open(sys.argv[2], encoding="utf-8"):
        cle = ligne.strip()
        if not cle:
            continue
        print(cle, "->", index.get(cle, "aucun appel de source trouvé : avertissement à lire dans Studio"))
