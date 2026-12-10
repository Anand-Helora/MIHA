#!/usr/bin/env python3
"""T25 PA, tour 2 : pour chaque localisation relevée par le vérificateur de Studio (avertissements de formules),
liste les requêtes SharePoint de la formule et les appels d'UDF qui en contiennent, avec la nature des valeurs
comparées dans le prédicat : globale (g…), littéral, variable With/As (scalaire) ou champ d'un enregistrement (x.Champ).
Usage : python3 pa_deleg2.py"""
import re, sys
sys.path.insert(0, "/home/claude/miha/rounds/T25/PA")
import pa_parse, pa_deleg as D

ecrans, toutes = pa_parse.charger()
fx = pa_parse.formules_app()
LIEUX = ["rel_btnEcrire.OnSelect", "uti_btnGo.OnSelect", "Scr_Etage.OnVisible", "eta_btnCharger.OnSelect",
         "eta_btnVoir.OnSelect", "prm_btnEnregistrer.OnSelect", "pmj_btnEnregistrer.OnSelect", "pmj_btnRejouer.OnSelect",
         "Scr_Projets.OnVisible", "prj_btnLiLigne.OnSelect", "prj_btnVuPrec.OnSelect", "prj_btnVuSuiv.OnSelect"]
# témoins sans avertissement d'après le relevé (mêmes motifs ailleurs)
TEMOINS = ["Scr_Local.OnVisible", "cou_txtAller.OnChange", "prm_btnCharger.OnSelect", "Scr_Coupe.OnVisible"]
UDF_SRC = {n: [o for o in D.occurrences(t) if o[1] not in ("Patch", "Remove", "Defaults", "DataSourceInfo", "Choices")]
           for n, (l, t) in fx.items()}
UDF_SRC = {n: v for n, v in UDF_SRC.items() if v}


def nature_valeurs(pred):
    s = re.sub(r'"(?:[^"]|"")*"', '"…"', pred)
    out = []
    for m in re.finditer(r"(=|StartsWith\([^,]+,)\s*([A-Za-z_][\w.']*(?:\([^()]*\))?)", s):
        v = m.group(2)
        if v.startswith(("g", "Left(g", "Trim(g")) and re.match(r"g[A-Z]", v):
            out.append(f"{v} : globale")
        elif "." in v and not v.startswith("'"):
            out.append(f"{v} : champ d'enregistrement")
        elif re.fullmatch(r"[a-z]\w*", v):
            out.append(f"{v} : variable With/As/paramètre")
        else:
            out.append(f"{v} : expression")
    return out


def montrer(lieu):
    for p in toutes:
        cp = p["ctrl"] + "." + p["prop"]
        if cp != lieu:
            continue
        print(f"\n## {p['ecran']}/{cp} ({p['fichier']}:{p['ligne']})")
        for src, f, ext in D.occurrences(p["f"]):
            if f in ("Patch", "Remove", "Defaults", "DataSourceInfo", "Choices", "Collect"):
                continue
            print(f"   requête {f} sur « {src} » ({D.SOURCES[src]} él.) : {ext[:170]}")
            for nv in nature_valeurs(ext):
                print("       valeur comparée :", nv)
        for n in UDF_SRC:
            for m in re.finditer(r"\b" + n + r"\(([^()]*(?:\([^()]*\))?[^()]*)\)", p["f"]):
                print(f"   appel UDF {n}({m.group(1)[:60]}) → requêtes : " + " ; ".join(e[:90] for _, _, e in UDF_SRC[n]))


for l in LIEUX:
    montrer(l)
print("\n\n==== Témoins (aucun avertissement d'après le relevé) ====")
for l in TEMOINS:
    montrer(l)
print("\n==== UDF d'App.Formulas qui lisent une source ====")
for n, v in UDF_SRC.items():
    for src, f, ext in v:
        print(f"   {n} : {f} « {src} » ({D.SOURCES[src]}) : {ext[:150]}")
        for nv in nature_valeurs(ext):
            print("       valeur comparée :", nv)
