"""T23 phase 1 (arbitre, 10/12 07 h) : intégration sans l'entrée « Tableau de bord » dans le rail commun.
Retire la ligne tdblocaux de MenuMetiers (App.Formulas FR et EN) : les 14 écrans à rail restent inchangés
(collage limité), l'accès au tableau de bord se fait par la tuile de Scr_Pole. Sorties : rounds/T23/F1/."""
import os, re, shutil
S = '/home/claude/norah/rounds/T23/C/sortie'; D = '/home/claude/norah/rounds/T23/F1'
os.makedirs(D + '/screens', exist_ok=True)
for f in ['App.Formulas.fr.pfx', 'App.Formulas.en.pfx']:
    t = open(f'{S}/{f}', encoding='utf-8').read()
    n = len(re.findall(r'\n  \{Cle: "tdblocaux";[^\n]*\n', t)) + len(re.findall(r'\n  \{Cle: "tdblocaux",[^\n]*\n', t))
    t2 = re.sub(r'\n  \{Cle: "tdblocaux"[^\n]*\n', '\n', t)
    assert n == 1 and 'tdblocaux' not in t2.split('MenuMetiers')[1].split('\n);')[0], f
    open(f'{D}/{f}', 'w', encoding='utf-8').write(t2)
for s in ['Scr_Pole', 'Scr_Coupe']:
    shutil.copy(f'{S}/screens/{s}.yaml', f'{D}/screens/{s}.yaml')

# Correctif Studio (10/12, collage T23) : un enregistrement auquel AddColumns a ajouté des colonnes n'est pas accepté
# par un paramètre TLoc (« Type d'argument non valide ») ; le simulateur l'acceptait. Dans les deux galeries concernées,
# la ligne garde sa copie TLoc exacte dans la colonne Loc (ThisRecord de la source), passée aux fonctions à la place de ThisItem.
def galerie_loc(L, nom):
    (i,) = [k for k, l in enumerate(L) if l.strip() == f'- {nom}:']
    ind = len(L[i]) - len(L[i].lstrip())
    j = i + 1
    while j < len(L) and (L[j].strip() == '' or len(L[j]) - len(L[j].lstrip()) > ind):
        j += 1
    bloc = '\n'.join(L[i:j])
    n_items = len(re.findall(r'AddColumns\(', bloc))
    assert n_items == 1, (nom, n_items)
    bloc, n_add = re.subn(r'(=AddColumns\(Switch\(LtbNiveau\(\).*?), Am, ', r'\1, Loc, ThisRecord, Am, ', bloc, count=1) if nom == 'ltb_galLieux' \
        else re.subn(r'AddColumns\(t, Mx, Max\(m, 1\)\)', 'AddColumns(t, Mx, Max(m, 1), Loc, ThisRecord)', bloc, count=1)
    assert n_add == 1, nom
    bloc, n_appels = re.subn(r'\b(Loc\w+)\(ThisItem\)', r'\1(ThisItem.Loc)', bloc)
    assert n_appels > 0 and '(ThisItem)' not in bloc, nom
    return L[:i] + bloc.split('\n') + L[j:], n_appels

L = open(f'{S}/screens/Scr_LocauxTB.yaml', encoding='utf-8').read().split('\n')
L, a = galerie_loc(L, 'ltb_galLieux')
L, b = galerie_loc(L, 'ltb_galCor')
open(f'{D}/screens/Scr_LocauxTB.yaml', 'w', encoding='utf-8').write('\n'.join(L))
print('ok', 'appels passés par Loc :', a, b)
