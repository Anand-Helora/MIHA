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
for s in ['Scr_Pole']:
    shutil.copy(f'{S}/screens/{s}.yaml', f'{D}/screens/{s}.yaml')

# Retour au tableau de bord sur la coupe (Anand, 10/12 08 h 30 : « Oui, sur la coupe ») : même cadre que « Carte d'identité »,
# à sa gauche ; visible si l'on vient du tableau (gLtbDepuisTB, posé par le tableau avant Navigate(Scr_Coupe)) et pour le même site.
RETOUR = '''      - cou_fondTdb:
          Control: Rectangle@2.3.0
          Properties:
            X: =660
            Y: =78
            Width: =170
            Height: =40
            Fill: =gPal.Transparent
            BorderColor: =gPal.Bouton
            BorderThickness: =1
            Visible: =gLtbDepuisTB && gNav.Site = gLocNav.Site
      - cou_imgTdb:
          Control: Image@2.2.3
          Properties:
            Image: |-
              =IcoSvg("retour", gPal.HxEncre, false)
            X: =674
            Y: =88
            Width: =20
            Height: =20
            ImagePosition: =ImagePosition.Fit
            Visible: =gLtbDepuisTB && gNav.Site = gLocNav.Site
      - cou_lblTdb:
          Control: Label@2.5.1
          Properties:
            Text: |-
              ="Tableau de bord"
            X: =702
            Y: =78
            Width: =124
            Height: =40
            Font: |-
              =Font.'Segoe UI'
            Size: =11
            Color: =gPal.Encre
            PaddingLeft: =0
            Visible: =gLtbDepuisTB && gNav.Site = gLocNav.Site
      - cou_btnTdb:
          Control: Rectangle@2.3.0
          Properties:
            X: =660
            Y: =78
            Width: =170
            Height: =40
            Fill: =gPal.Transparent
            HoverFill: =If(gSombre, RGBA(255, 255, 255, 0.06), RGBA(0, 40, 40, 0.06))
            PressedFill: =If(gSombre, RGBA(255, 255, 255, 0.12), RGBA(0, 40, 40, 0.12))
            FocusedBorderColor: =gPal.Focus
            FocusedBorderThickness: =2
            OnSelect: |-
              =Set(gLtbDepuisTB, false); Set(gMsg, ""); Navigate(Scr_LocauxTB, ScreenTransition.None)
            AccessibleLabel: |-
              ="Retour au tableau de bord des locaux, à la même place"
            TabIndex: =0
            BorderThickness: =0
            Visible: =gLtbDepuisTB && gNav.Site = gLocNav.Site
'''
cou = open(f'{S}/screens/Scr_Coupe.yaml', encoding='utf-8').read()
ancre = '      - cou_rectAside:\n'
assert cou.count(ancre) == 1 and 'cou_btnTdb' not in cou
cou = cou.replace(ancre, RETOUR + ancre)
open(f'{D}/screens/Scr_Coupe.yaml', 'w', encoding='utf-8').write(cou)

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

# T25 (CODE-A4) : MenuMetiers n'a plus « tdblocaux » (8 entrées) : rail de 8 x 48 = 384 sur les écrans pris dans T23/C/sortie,
# où rounds/T23/B/t23_b.py l'avait porté à 432 pour 9 entrées. Seule la hauteur propre des deux galeries change.
def rail_384(nom, pre):
    p = f'{D}/screens/{nom}.yaml'
    t = open(p, encoding='utf-8').read()
    for g in (f'{pre}_galRail', f'{pre}_galRailOuvert'):
        i = t.index(f'      - {g}:\n')
        k = t.index('Children:', i)
        assert t.count('Height: =432', i, k) == 1, (nom, g)
        t = t[:i] + t[i:k].replace('Height: =432', 'Height: =384') + t[k:]
    open(p, 'w', encoding='utf-8').write(t)
for nom, pre in (('Scr_Pole', 'pol'), ('Scr_Coupe', 'cou'), ('Scr_LocauxTB', 'ltb')):
    rail_384(nom, pre)
print('rail ramené à 384 sur Scr_Pole, Scr_Coupe, Scr_LocauxTB')
