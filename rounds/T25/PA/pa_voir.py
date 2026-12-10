#!/usr/bin/env python3
"""Affiche les propriétés logiques d'un écran (hors rail, en-tête commun, recherche)."""
import sys, re
sys.path.insert(0, "/home/claude/miha/rounds/T25/PA")
import pa_parse
e, t = pa_parse.charger()
ecran = sys.argv[1]
props = set(sys.argv[2].split(",")) if len(sys.argv) > 2 else {"OnSelect", "OnChange", "Items", "Visible", "DisplayMode", "Default", "OnVisible", "OnTimerEnd", "Text"}
lim = int(sys.argv[3]) if len(sys.argv) > 3 else 700
commun = re.compile(r"_(btnRail|galRail|btnRailO|galRailOuvert|rectRail|lblRail|imgRail|dlg|txtAller|btnRes|galRes|lblRes|rectRes|imgRes|btnMarque|btnTheme|lblTheme|imgTheme|imgCharge|tmrCharge|lblApp|imgSigle|lblIndice|rectIndice|rectMsg|lblMsg|lblFil|btnFil|imgFil|rectEntete|imgMetier|lblMetierE|imgLoupe|btnProjRes|galProjRes)")
for p in t:
    if p["ecran"] == ecran and p["prop"] in props and not commun.search(p["ctrl"]):
        print(f'{p["ctrl"]}.{p["prop"]}:{p["ligne"]} | {p["f"][:lim]}'.replace("\n", " "))
