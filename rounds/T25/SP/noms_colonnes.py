# -*- coding: utf-8 -*-
"""Contrôle des noms : chaque identifiant entre apostrophes et chaque champ lu après un point (x.Champ)
est-il un nom de colonne relevé (affiché ou interne) ou un nom défini par l'appli (clé d'enregistrement, AddColumns,
With, Type, formule nommée, variable, collection, contrôle) ? Sortie : SP/noms_colonnes.txt"""
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fx

PROPRIETES_CONTROLES = set('''Text Selected SelectedItems AllItems Value X Y Width Height Visible DisplayMode Items Default
Fill Color Size Image IsSelected Selected Checked HoverFill Tooltip SelectedText Index AllItemsCount TemplateHeight
TemplateWidth Valid Message Status SelectedDate Hour Minute Updates Error Errors LastSubmit Unsaved Pressed Hovered
Focused SearchText DisplayName AbsoluteUri Email Id ContentBytes Name Duration Clicked Reset'''.split())


def main():
    fs = fx.charger()
    cols = fx.colonnes()
    connus = set()
    par_nom = defaultdict(set)
    for liste, d in cols.items():
        for c in d['cols']:
            for n in (c['affiche'], c['interne']):
                connus.add(n)
                par_nom[n].add(liste)
    # noms définis par l'appli : clés d'enregistrements {k: …}, noms de With, AddColumns, As, paramètres d'UDF, Type
    definis = set()
    for f in fs:
        tk = f.tk
        for k in range(len(tk) - 1):
            if tk[k].t in ('id', 'qid') and tk[k + 1].t == 'op' and tk[k + 1].v == ':':
                definis.add(tk[k].v)
            if tk[k].t == 'id' and tk[k].v == 'As' and tk[k + 1].t in ('id', 'qid'):
                definis.add(tk[k + 1].v)
        for a in fx.appels(tk):
            if a.f in ('AddColumns', 'RenameColumns', 'DropColumns', 'ShowColumns', 'GroupBy', 'Ungroup', 'SortByColumns'):
                for arg in a.args[1:]:
                    if len(arg) == 1 and arg[0].t in ('id', 'qid', 'str'):
                        definis.add(arg[0].v)
    inconnus = defaultdict(list)
    for f in fs:
        tk = f.tk
        for k, t in enumerate(tk):
            if t.t == 'qid':
                n = t.v
                ctx = 'qid'
            elif t.t == 'id' and k > 0 and tk[k - 1].t == 'op' and tk[k - 1].v == '.':
                n = t.v
                ctx = 'champ'
            else:
                continue
            if n in connus or n in definis or n in PROPRIETES_CONTROLES:
                continue
            # Font.'Segoe UI' et autres énumérations
            if k > 1 and tk[k - 1].v == '.' and tk[k - 2].t == 'id' and tk[k - 2].v in (
                    'Font', 'Color', 'DisplayMode', 'ScreenTransition', 'TimeUnit', 'SortOrder', 'FontWeight', 'Align',
                    'VerticalAlign', 'ImagePosition', 'TextRole', 'MatchOptions', 'DataSourceInfo', 'Transition',
                    'LayoutMode', 'Live', 'ErrorKind', 'DateTimeFormat', 'BorderStyle', 'Direction', 'TextMode',
                    'TextFormat', 'Overflow', 'LayoutDirection', 'LayoutAlignItems', 'LayoutJustifyContent',
                    'TextPosition', 'Icon', 'StartOfWeek', 'JSONFormat', 'PDFPaperSize', 'NotificationType', 'Zoom',
                    'Theme', 'ButtonAppearance', 'Appearance'):
                continue
            inconnus[(ctx, n)].append(f'{f.fichier}:{t.l} {f.ou}')
    chemin = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'noms_colonnes.txt')
    with open(chemin, 'w', encoding='utf-8') as w:
        w.write('# Noms lus dans l\'appli, absents du relevé des colonnes et non définis par l\'appli\n')
        for (ctx, n), ou in sorted(inconnus.items(), key=lambda x: -len(x[1])):
            w.write(f'{ctx} {n!r} : {len(ou)} fois, ex. {ou[0]}\n')
        w.write('\n# Noms affichés présents dans plusieurs listes (attention au contexte)\n')
        for n, ls in sorted(par_nom.items()):
            if len(ls) > 1 and n not in ('ID', 'Title', 'Titre', 'ContentType', 'Type de contenu', 'Modified', 'Modifié',
                                         'Created', 'Créé', 'Author', 'Créé par', 'Editor', 'Modifié par',
                                         'Attachments', 'Pièces jointes'):
                w.write(f'{n!r} : {sorted(ls)}\n')
        w.write('\n# Doublons de nom affiché à l\'intérieur d\'une même liste\n')
        for liste, d in cols.items():
            vus = defaultdict(list)
            for c in d['cols']:
                vus[c['affiche'].lower()].append(c['interne'])
            for n, l in vus.items():
                if len(l) > 1:
                    w.write(f'{liste} : {n!r} -> {l}\n')
    print(open(chemin, encoding='utf-8').read())


if __name__ == '__main__':
    main()
