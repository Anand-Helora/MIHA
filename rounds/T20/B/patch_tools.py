"""MIHA, T20, table B : remplacements exacts à appliquer à tools/miha.py et tools/miha_t12.py (module Projets, lot 1).

Ce que le lot exige des outils (les données et fonctions qui produisent la garde, le menu et le rail) :
  miha.py      METIERS : ligne Projets à l'ordre 6 (groupe 1, Site false, Pret true) ; Documents et BIM 7, Éléments 8.
  miha_t12.py  EMBLEMES : grue (tracé de A, T17) ; garde_svg / noeuds_garde : 6 nœuds de -75° à +75° par pas de 30°,
               points chauds des liens comme le rendu de référence rounds/T17/C/garde_6_noeuds_pas30.svg ;
               rail : séparateur avant l'ordre 7, galeries de 8 x 48 = 384 ;
               choix_metier : Projets va directement au module (ni dialogue, ni gNav touché) ;
               scr_garde : nœud Projets vers Scr_Projets, et le dernier nœud cliqué pendant le chargement est respecté
               (gGardeProjets), au lieu de partir sur Scr_Pole.
Rien n'est écrit sur le disque : `applique()` rend les sources modifiées, `installe()` les charge en mémoire (sys.modules)
avant que la chaîne miha_t13 -> miha_t16 ne les importe. L'arbitre applique les mêmes remplacements aux fichiers :
    python3 -B rounds/T20/B/patch_tools.py --ecrire      (non utilisé par les tables : écrit dans tools/)
Chaque remplacement vérifie son nombre d'occurrences (assert) : une source qui a bougé arrête tout."""
import os
import sys
import types

TOOLS = '/home/claude/norah/tools'

# (texte exact actuel, texte nouveau, nombre d'occurrences attendu)
MIHA = [
    ("    ('environnement', 'Environnement', 'environnement', 'Consommations et relevés de compteurs. En préparation.', True, False, 1),\n"
     "    ('documents',",
     "    ('environnement', 'Environnement', 'environnement', 'Consommations et relevés de compteurs. En préparation.', True, False, 1),\n"
     "    # T20 : module Projets, ordre 6, sans choix de pôle ni de site ; ouvre Scr_Projets (lot 1 : paramètres du module)\n"
     "    ('projets', 'Projets', 'projets', 'Projets du patrimoine : paramètres du module ; pilotage, atlas, planning et file de travail "
     "en préparation.', False, True, 1),\n"
     "    ('documents',", 1),
]

MIHA_T12 = [
    # emblème Projets : grue de la table A (T17, décision 1) ; détail chaud = la charge
    ("    ('environnement', 'Environnement', 'M5 19C5 10 10 5 19 5c0 9-5 14-14 14z', 'M5 19l9-9'),\n]\n",
     "    ('environnement', 'Environnement', 'M5 19C5 10 10 5 19 5c0 9-5 14-14 14z', 'M5 19l9-9'),\n"
     "    ('projets', 'Projets', 'M8 21V4M4 7h16M8 4l12 3M8 4 4 7M5 21h6M17 7v4.5', 'M15 11.5h4V15h-4z'),\n]\n"
     "# T20 : orbite de la garde, un nœud par emblème de -75° à +75° par pas de 30° (Projets en dernier, en 943, 658)\n"
     "A0, PAS = -75, 30\n", 1),
    ("        th = math.radians(-60 + i * 30)\n", "        th = math.radians(A0 + i * PAS)\n", 2),
    # points chauds des liens : 6 valeurs, celles du rendu de référence (rounds/T17/C/confrontation_rendus.py)
    ("        pd = [.58, .38, .30, .46, .62][i]\n", "        pd = [.58, .38, .30, .30, .46, .50][i]\n", 1),
    # rail : séparateur avant Documents et BIM (ordre 7) ; 8 entrées
    ("Visible='=ThisItem.Ordre = 6')", "Visible='=ThisItem.Ordre = 7')", 2),
    ("'Height': '=336', 'TemplateSize': '=48'", "'Height': '=384', 'TemplateSize': '=48'", 1),
    # choix d'une entrée du rail : Projets ouvre le module, sans dialogue et sans toucher gNav
    ("    return ('=Set(gRail, false); If(ThisItem.Cle = gNav.Metier, false, '\n",
     "    return ('=Set(gRail, false); If(ThisItem.Cle = \"projets\", Set(gMsg, \"\"); Navigate(Scr_Projets, ScreenTransition.None), "
     "ThisItem.Cle = gNav.Metier, false, '\n", 1),
    # garde : départ automatique (premier lancement) vers le dernier nœud cliqué pendant le chargement
    ("Set(gGardeAuto, true); Navigate(Scr_Pole, ScreenTransition.Fade))'",
     "Set(gGardeAuto, true); If(gGardeProjets, Navigate(Scr_Projets, ScreenTransition.Fade), Navigate(Scr_Pole, ScreenTransition.Fade)))'", 2),
    # garde : nœud Projets vers le module ; les autres nœuds effacent le choix Projets (le dernier clic gagne)
    ("        ch.append({f'{P}_btnM_{k}': bouton(nx - 44, ny - 40, 88, 112,\n"
     "                                           f'=Set(gNav, Patch(gNav, {{Metier: \"{k}\"}})); If(({n}) = 3, Navigate(Scr_Pole, ScreenTransition.Fade))',\n"
     "                                           f'=\"{t} : ouvrir MIHA sur ce métier\"',",
     "        sel = (f'=Set(gGardeProjets, true); If(({n}) = 3, Set(gGardeAuto, true); Navigate(Scr_Projets, ScreenTransition.Fade))'\n"
     "               if k == 'projets' else\n"
     "               f'=Set(gGardeProjets, false); Set(gNav, Patch(gNav, {{Metier: \"{k}\"}})); If(({n}) = 3, Navigate(Scr_Pole, ScreenTransition.Fade))')\n"
     "        ch.append({f'{P}_btnM_{k}': bouton(nx - 44, ny - 40, 88, 112, sel,\n"
     "                                           f'=\"{t} : ouvrir le module\"' if k == 'projets' else f'=\"{t} : ouvrir MIHA sur ce métier\"',", 1),
]

FICHIERS = {'miha': (f'{TOOLS}/miha.py', MIHA), 'miha_t12': (f'{TOOLS}/miha_t12.py', MIHA_T12)}


def applique(nom):
    """Source de tools/<nom>.py avec les remplacements, chacun vérifié (nombre d'occurrences exact)."""
    chemin, regles = FICHIERS[nom]
    src = open(chemin, encoding='utf-8').read()
    for a, b, n in regles:
        assert src.count(a) == n, f'{nom} : {src.count(a)} occurrence(s) au lieu de {n} pour {a[:70]!r}'
        src = src.replace(a, b)
    return src


def installe():
    """Charge miha et miha_t12 modifiés dans sys.modules (avant tout import de la chaîne). Rend les deux modules."""
    for nom in FICHIERS:
        assert nom not in sys.modules, f'{nom} déjà importé : installe() doit précéder la chaîne'
    if TOOLS not in sys.path:
        sys.path.insert(0, TOOLS)
    out = []
    for nom in ('miha', 'miha_t12'):                       # miha_t12 importe miha
        chemin = FICHIERS[nom][0]
        m = types.ModuleType(nom)
        m.__file__ = chemin
        sys.modules[nom] = m
        exec(compile(applique(nom), chemin, 'exec'), m.__dict__)
        out.append(m)
    return out


if __name__ == '__main__':
    if '--ecrire' in sys.argv:
        for nom, (chemin, _) in FICHIERS.items():
            nouveau = applique(nom)
            open(chemin, 'w', encoding='utf-8').write(nouveau)
            print('écrit', chemin)
    else:
        for nom in FICHIERS:
            applique(nom)
        print('patch_tools : tous les remplacements trouvés (rien écrit ; --ecrire pour l\'arbitre)')
