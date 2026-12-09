"""MIHA, T20, table A (v2) : remplacements exacts à appliquer aux générateurs (tools/miha.py, tools/miha_t12.py).

Pourquoi dans les outils et pas en post-traitement : la liste des métiers (METIERS), les emblèmes (EMBLEMES), la géométrie de la
garde (garde_svg, noeuds_garde), le rail (rail, choix_metier) sont des paramètres du générateur, lus par tous les écrans (10 rails existants et les 2 nouveaux,
la garde, App.Formulas : MenuMetiers, Emblemes, GardeImg). Les changer à la source garde une seule vérité ; un post-traitement
devrait réécrire 20 galeries de rail et réimplémenter garde_svg (copie de 50 lignes, comme rounds/T17/C/garde6.py).

Contenu (décisions de rounds/T20/CONSIGNE.md §1 et §2) :
  miha.py      METIERS : Projets à l'ordre 6 (groupe 1, Site false, Pret true) ; Documents et BIM 7, Éléments 8.
  miha_t12.py  EMBLEMES : grue (tracé de la table A de T17) ; garde : 6 nœuds de -75 à +75 degrés par pas de 30, points chauds des
               liens [.58, .38, .30, .30, .46, .50] (rendu de référence rounds/T17/C/garde_6_noeuds_pas30.svg, identique octet pour
               octet : l'essai le vérifie) ; bouton Projets de la garde (gGardeProjets, gNav intact) et avance automatique vers
               Scr_Projets si Projets a été choisi (2 endroits) ; rail : séparateur avant l'ordre 7,
               galeries de 384 px (8 x 48) ; choix_metier : Projets va directement au module, sans dialogue et sans toucher gNav.

v2 (tour 2) : gNav n'est plus touché pour entrer dans Projets (position de la table B, reprise) ; la garde retient le choix Projets
dans gGardeProjets (le dernier nœud cliqué gagne). 9 remplacements (miha.py 1, miha_t12.py 8), même effet que ceux de la table B.

Usage :
  applique(nom_fichier, texte) -> texte       (assert sur chaque remplacement : nombre d'occurrences exact)
  installe()                                  charge miha et miha_t12 patchés EN MÉMOIRE dans sys.modules (avant tout import)
  python3 -B patch_tools.py --ecrire          (pour l'arbitre seulement) réécrit tools/miha.py et tools/miha_t12.py
Sans argument, le script vérifie seulement que les remplacements s'appliquent et n'écrit rien.
"""
import os
import sys
import types

sys.dont_write_bytecode = True
TOOLS = '/home/claude/norah/tools'

# ---------------------------------------------------------------------------------------------------- tools/miha.py
METIERS_AV = "    ('environnement', 'Environnement', 'environnement', 'Consommations et relevés de compteurs. En préparation.', True, False, 1),\n"
METIERS_AP = METIERS_AV + (
    "    # T20 : module Projets, ouvert directement (sans pôle ni site), avant les pages directes ; l'icône de repli n'est pas\n"
    "    # utilisée (IcoMetier lit d'abord Emblemes, qui a la grue)\n"
    "    ('projets', 'Projets', 'pilotage', 'Projets du groupe : paramètres du module ; pilotage, atlas, planning et file de travail au lot 2.',\n"
    "     False, True, 1),\n")

# ---------------------------------------------------------------------------------------------------- tools/miha_t12.py
EMB_AV = "    ('environnement', 'Environnement', 'M5 19C5 10 10 5 19 5c0 9-5 14-14 14z', 'M5 19l9-9'),\n]\n"
EMB_AP = ("    ('environnement', 'Environnement', 'M5 19C5 10 10 5 19 5c0 9-5 14-14 14z', 'M5 19l9-9'),\n"
          "    # T20 (décision T17 §1) : Projets = grue (mât, flèche, tirants, socle, câble) ; détail chaud : la charge\n"
          "    ('projets', 'Projets', 'M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5', 'M15 11.5h4V15h-4z'),\n]\n")
ANGLE_AV = 'th = math.radians(-60 + i * 30)'
ANGLE_AP = 'th = math.radians(-75 + i * 30)  # T20 : 6 nœuds de -75 à +75 degrés'
PD_AV = 'pd = [.58, .38, .30, .46, .62][i]'
PD_AP = 'pd = [.58, .38, .30, .30, .46, .50][i]  # T20 : 6 liens (rendu de référence T17 C, pas de 30)'
# garde : le bouton Projets mène au module sans toucher gNav (v2, repris de la table B) ; un clic pendant le chargement est retenu par
# gGardeProjets (le dernier nœud cliqué gagne) et l'avance automatique du premier lancement le suit
ENTREE = 'If(gGardeProjets, Navigate(Scr_Projets, ScreenTransition.Fade), Navigate(Scr_Pole, ScreenTransition.Fade))'
NAV_AUTO_AV = "Set(gGardeAuto, true); Navigate(Scr_Pole, ScreenTransition.Fade))"
NAV_AUTO_AP = "Set(gGardeAuto, true); " + ENTREE + ")"
BTN_GARDE_AV = (
    "    for k, t, nx, ny in noeuds_garde():\n"
    "        ch.append({f'{P}_btnM_{k}': bouton(nx - 44, ny - 40, 88, 112,\n"
    "                                           f'=Set(gNav, Patch(gNav, {{Metier: \"{k}\"}})); If(({n}) = 3, Navigate(Scr_Pole, ScreenTransition.Fade))',\n"
    "                                           f'=\"{t} : ouvrir MIHA sur ce métier\"', ")
BTN_GARDE_AP = (
    "    for k, t, nx, ny in noeuds_garde():\n"
    "        # T20 : Projets ouvre le module directement (pas de choix du pôle) et ne touche pas gNav ; les autres nœuds effacent le choix\n"
    "        sel = (f'=Set(gGardeProjets, true); If(({n}) = 3, Set(gGardeAuto, true); Navigate(Scr_Projets, ScreenTransition.Fade))' if k == 'projets' else\n"
    "               f'=Set(gGardeProjets, false); Set(gNav, Patch(gNav, {{Metier: \"{k}\"}})); If(({n}) = 3, Navigate(Scr_Pole, ScreenTransition.Fade))')\n"
    "        quoi = 'ouvrir le module Projets' if k == 'projets' else 'ouvrir MIHA sur ce métier'\n"
    "        ch.append({f'{P}_btnM_{k}': bouton(nx - 44, ny - 40, 88, 112, sel,\n"
    "                                           f'=\"{t} : {quoi}\"', ")
SEP_AV = "Visible='=ThisItem.Ordre = 6')"
SEP_AP = "Visible='=ThisItem.Ordre = 7')"
HAUT_AV = "'Height': '=336'"
HAUT_AP = "'Height': '=384'"
CHOIX_AV = ("    return ('=Set(gRail, false); If(ThisItem.Cle = gNav.Metier, false, '\n"
            "            '!ThisItem.Site, ")
CHOIX_AP = ("    # T20 : Projets va directement au module, sans dialogue et sans toucher gNav (le métier et le site restent)\n"
            "    return ('=Set(gRail, false); If(ThisItem.Cle = gNav.Metier, false, '\n"
            "            'ThisItem.Cle = \"projets\", Set(gMsg, \"\"); Navigate(Scr_Projets, ScreenTransition.None), '\n"
            "            '!ThisItem.Site, ")

# v2 : pas de remise à zéro de gGardeProjets dans garde.OnVisible (v1) : l'avance automatique n'a lieu qu'une fois par session
# (gGardeAuto n'est jamais remis à faux) et tout clic sur la garde réécrit gGardeProjets ; la valeur ne peut donc pas servir périmée.
# Un remplacement de moins dans les outils, et le même patch de garde que la table B.

REMPLACEMENTS = {
    'miha.py': [(METIERS_AV, METIERS_AP, 1)],
    'miha_t12.py': [(EMB_AV, EMB_AP, 1), (ANGLE_AV, ANGLE_AP, 2), (PD_AV, PD_AP, 1), (BTN_GARDE_AV, BTN_GARDE_AP, 1),
                    (NAV_AUTO_AV, NAV_AUTO_AP, 2), (SEP_AV, SEP_AP, 2), (HAUT_AV, HAUT_AP, 1), (CHOIX_AV, CHOIX_AP, 1)],
}


def applique(nom, texte):
    for av, ap, n in REMPLACEMENTS[nom]:
        c = texte.count(av)
        assert c == n, f'{nom} : {c} occurrence(s) au lieu de {n} : {av[:80]!r}'
        texte = texte.replace(av, ap)
    for av, ap, n in REMPLACEMENTS[nom]:          # rien n'est appliqué deux fois
        assert texte.count(ap) >= 1, (nom, ap[:60])
    return texte


def source(nom):
    return applique(nom, open(os.path.join(TOOLS, nom), encoding='utf-8').read())


def installe():
    """Charge miha puis miha_t12 patchés dans sys.modules (les imports suivants les trouvent). À appeler avant tout import du
    générateur, dans un processus neuf (l'essai lance la génération T20 dans un sous-processus)."""
    if getattr(sys.modules.get('miha_t12'), 'T20_PATCH', False):
        return sys.modules['miha'], sys.modules['miha_t12']          # déjà installé dans ce processus
    for nom in ('miha', 'miha_t12'):
        assert nom not in sys.modules, f'{nom} déjà importé : installe() doit précéder tout import du générateur'
    if TOOLS not in sys.path:
        sys.path.insert(0, TOOLS)
    for nom in ('miha', 'miha_t12'):
        chemin = os.path.join(TOOLS, nom + '.py')
        mod = types.ModuleType(nom)
        mod.__file__ = chemin
        sys.modules[nom] = mod
        exec(compile(source(nom + '.py'), chemin, 'exec'), mod.__dict__)
        mod.T20_PATCH = True
    return sys.modules['miha'], sys.modules['miha_t12']


if __name__ == '__main__':
    for f in REMPLACEMENTS:
        t0 = open(os.path.join(TOOLS, f), encoding='utf-8').read()
        t1 = applique(f, t0)
        compile(t1, f, 'exec')
        print(f, ':', len(REMPLACEMENTS[f]), 'remplacements,', len(t0), '->', len(t1), 'caractères')
        if '--ecrire' in sys.argv:
            open(os.path.join(TOOLS, f), 'w', encoding='utf-8').write(t1)
            print('  écrit :', os.path.join(TOOLS, f))
