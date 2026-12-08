"""Jetons de design NoraH V3 : palette, icônes (grille 24, trait 1,5), générateurs SVG.
Les mêmes chaînes servent au rendu d'aperçu (Python) et aux UDF Power Fx (App.Formulas)."""

PAL = {
    'Marque': '#044550', 'MarqueSurvol': '#06363F', 'MarqueAppui': '#022E36',
    'Accent': '#009E99', 'AccentTexte': '#007A75', 'Chaud': '#B8610F', 'Picto': '#044550',
    'Encre': '#0F2A2F', 'Encre2': '#4A6166',
    'Fond': '#F3F6F6', 'Surface': '#FFFFFF', 'Trait': '#D6E0E1', 'Selection': '#E6F4F3',
    'Succes': '#1E7B4A', 'Alerte': '#9A5B00', 'Danger': '#B3261E',
    'Inactif': '#EEF2F2', 'SurMarque': '#D6E0E1', 'Blanc': '#FFFFFF',
    'Focus': '#044550', 'Champ': '#FFFFFF', 'ChampTexte': '#0F2A2F',
}
PAL_SOMBRE = {
    'Marque': '#073A43', 'MarqueSurvol': '#0A4650', 'MarqueAppui': '#052A31',
    'Accent': '#2BB5AF', 'AccentTexte': '#5FD0CA', 'Chaud': '#E39A4B', 'Picto': '#8FD6D1',
    'Encre': '#E4EEEE', 'Encre2': '#A3B8BA',
    'Fond': '#0E1B1D', 'Surface': '#15272A', 'Trait': '#26393C', 'Selection': '#12393B',
    'Succes': '#5CC98D', 'Alerte': '#E0A84A', 'Danger': '#F2867D',
    'Inactif': '#1B2E31', 'SurMarque': '#B9CCCD', 'Blanc': '#FFFFFF',
    'Focus': '#5FD0CA', 'Champ': '#DCE6E7', 'ChampTexte': '#0F2A2F',
}
VOILES = {'clair': {'Voile': (4, 69, 80, 0.06), 'VoileAppui': (4, 69, 80, 0.12)},
          'sombre': {'Voile': (255, 255, 255, 0.06), 'VoileAppui': (255, 255, 255, 0.12)}}

ICO = {
    # actions
    'accueil': 'M4 11 12 4l8 7M6 9.5V20h12V9.5M10 20v-6h4v6',
    'retour': 'M19 12H5M11 6l-6 6 6 6',
    'suivant': 'M9 6l6 6-6 6',
    'recherche': 'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM20 20l-4.5-4.5',
    'fermer': 'M6 6l12 12M18 6 6 18',
    'annuler': 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM9 9l6 6M15 9l-6 6',
    'valider': 'M5 12.5l4.5 4.5L19 7',
    'enregistrer': 'M5 4h11l3 3v13H5zM8 4v5h7V4M8 20v-6h8v6',
    'modifier': 'M4 20h4L19 9l-4-4L4 16zM13.5 6.5l4 4',
    'ajouter': 'M12 5v14M5 12h14',
    'supprimer': 'M4 7h16M10 11v6M14 11v6M6 7l1 13h10l1-13M9 7V4h6v3',
    'mail': 'M4 6h16v12H4zM4 7l8 6 8-6',
    'exporter': 'M12 15V4M8 8l4-4 4 4M5 14v6h14v-6',
    'telecharger': 'M12 4v11M8 11l4 4 4-4M5 14v6h14v-6',
    'lien': 'M14 4h6v6M20 4l-9 9M18 14v6H4V6h6',
    'alerte': 'M12 4 3 20h18zM12 10v4M12 17v.5',
    'info': 'M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 11v5M12 8v.5',
    'effacer': 'M15 4l5 5-9 9H6l-2-2zM9 8l7 7M8 20h12',
    'actualiser': 'M20 12a8 8 0 1 1-2.3-5.7M20 4v5h-5',
    'pdf': 'M6 3h8l4 4v14H6zM14 3v4h4M9 13h6M9 17h6',
    'quitter': 'M10 4H5v16h5M14 8l4 4-4 4M18 12H9',
    'proprietes': 'M10 6h10M10 12h10M10 18h10M4 6l1 1 2-2M4 12l1 1 2-2M4 18l1 1 2-2',
    'animation': 'M15,12a3,3,0,1,0,6,0a3,3,0,1,0-6,0M3,9h9M6,12h6M3,15h9',
    'theme': 'M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z',
    'soleil': 'M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4',
    'agrandir': 'M4 10V4h6M20 14v6h-6M4 4l6 6M20 20l-6-6',
    # modules
    'locaux': 'M4 4h16v16H4zM12 4v7M12 15v5M12 11a4 4 0 0 1 4 4M12 15h4',
    'demande': 'M7 7h13l-3-3M17 17H4l3 3',
    'import': 'M3 5h12v14H3zM3 10h12M3 15h12M9 5v14M19 7v10M16 14l3 3 3-3',
    'bim': 'M4,21h16M6,21V4h12v17M6,9h12M6,14h12M10,21v-3h4v3',
    'elements': 'M12 3l8 4.5v9L12 21l-8-4.5v-9zM12 12l8-4.5M12 12v9M12 12 4 7.5',
    'typeselements': 'M9 4l6 3.4v6.8L9 17.6 3 14.2V7.4zM9 10.8l6-3.4M9 10.8v6.8M9 10.8 3 7.4M15.5 18h6M18.5 15v6',
    'typesdocs': 'M8 3h11v14H8zM5 6v15h11M11 8h5M11 12h5',
    'phases': 'M4,4v16M8,7h6M11,12h6M14,17h6',
    'disciplines': 'M4 4v16h16zM8 12.5V16h3.5z',
    'prisme': 'M12 3 3 19h18zM12 3v16M3 19l9-4 9 4',
    'entretien': 'M5,11h11l-1.5,9h-8zM4.5,11h12M14,15l6-11',
    'biotech': 'M3 12h4l2-5 3 10 2-5h7',
    'incendie': 'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM9 12l2 2 4-4',
    'extincteur': 'M9 9a3 3 0 0 1 6 0v12H9zM12 6V4h4l2 3M10 4h2M9 13h6',
    'evacuation': 'M13,8V4H4v16h9v-4M8,4v5H4M10,12h11M18,9l3,3-3,3',
    'constats': 'M8 3.5h8V7H8zM7 5H5v16h14V5h-2M12 10v5M12 18v.5',
    'encodage': 'M5 3h9l4 4v4M5 3v18h6M8 9h6M8 13h3M14 20v-2l5-5 2 2-5 5z',
    'constatentretien': 'M8 3.5h8V7H8zM7 5H5v16h14V5h-2M9 14l2 2 4-4',
    'masse': 'M4 6h10M4 11h10M4 16h6M17 13v8M13 17h8',
    'documents': 'M3 6h6l2 2h10v11H3z',
    'sites': 'M12 21s-6-6-6-11a6 6 0 0 1 12 0c0 5-6 11-6 11zM12 12a2 2 0 1 0 0-4 2 2 0 0 0 0 4z',
    'essai': 'M9 3h6M10 3v6l-5 10h14L14 9V3M7.5 15h9',
    'referentiels': 'M12 3c4.4 0 8 1.3 8 3s-3.6 3-8 3-8-1.3-8-3 3.6-3 8-3zM4 6v12c0 1.7 3.6 3 8 3s8-1.3 8-3V6M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3',
    'pilotage': 'M4 20h16M7 16v-5M12 16V8M17 16V6',
    'facturation': 'M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6',
    'maintenance': 'M14.5 4.5a4.5 4.5 0 0 0-5.3 5.8L4 15.5 6.5 18l5.2-5.2a4.5 4.5 0 0 0 5.8-5.3l-2.8 2.8-2.5-.5-.5-2.5z',
    'environnement': 'M12 3c3 4 6 7 6 11a6 6 0 0 1-12 0c0-4 3-7 6-11zM9 15a3 3 0 0 0 3 3',
    'centraux': 'M6 16v-5a6 6 0 0 1 12 0v5l2 2H4zM10 21h4',
    'hydrants': 'M6,21h12M8,21V11h8v10M7,11h10M9,11V9a3,3,0,0,1,6,0v2M12,6V4.5M8,14H5.5v3H8M16,14h2.5v3H16',
    'rapports': 'M5 4h14v16H5zM8 9h8M8 13h8M8 17h5',
}

# Correspondance Icon.X (classique) -> icône NoraH
CLASSIC = {
    'Home': 'accueil', 'ChevronRight': 'suivant', 'Mail': 'mail', 'CancelBadge': 'annuler', 'Save': 'enregistrer',
    'Erase': 'effacer', 'Edit': 'modifier', 'Check': 'valider', 'BackArrow': 'retour', 'Add': 'ajouter',
    'Information': 'info', 'Export': 'exporter', 'DocumentPDF': 'pdf', 'ClearDrawing': 'effacer', 'Trash': 'supprimer',
    'Reload': 'actualiser', 'Printing3D': 'suivant', 'Leave': 'quitter', 'Download': 'telecharger',
    'DockCheckProperties': 'proprietes', 'Cancel': 'fermer', 'Search': 'recherche',
}
CLASSIC_LABEL = {
    'accueil': 'Accueil', 'suivant': 'Ouvrir', 'mail': 'Envoyer par mail', 'annuler': 'Annuler', 'enregistrer': 'Enregistrer',
    'effacer': 'Effacer les filtres', 'modifier': 'Modifier', 'valider': 'Valider', 'retour': 'Retour', 'ajouter': 'Ajouter',
    'info': 'Informations', 'exporter': 'Exporter', 'pdf': 'Ouvrir le document PDF', 'supprimer': 'Supprimer',
    'actualiser': 'Actualiser', 'quitter': 'Quitter', 'telecharger': 'Télécharger', 'proprietes': 'Propriétés',
    'fermer': 'Fermer', 'recherche': 'Rechercher',
}


def ico_svg(nom, coul, anim=True):
    st = ("<style>path{stroke-dasharray:1;stroke-dashoffset:1;animation:d .32s cubic-bezier(.2,0,0,1) forwards}"
          "@keyframes d{to{stroke-dashoffset:0}}@media (prefers-reduced-motion:reduce){path{animation:none;stroke-dashoffset:0}}</style>") if anim else ''
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='{coul}' stroke-width='1.5' "
            f"stroke-linecap='round' stroke-linejoin='round'>{st}<path pathLength='1' d='{ICO[nom]}'/></svg>")


def tuile_svg(nom, rang, clic, anim, pret=True, P=PAL, l=320):
    ci, cc, cg = P['Picto'], P['Chaud'], P['Encre2']
    d = rang * 40
    e = l - 24
    head = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {l} 144' fill='none' stroke-linecap='round' stroke-linejoin='round'>"
    if not pret:
        return (head + f"<g transform='translate(24 20) scale(1.5)' stroke='{cg}' stroke-width='1.5'><path d='{ICO[nom]}'/></g>"
                f"<path d='M24 128H{e}' stroke='{cc}' stroke-opacity='.6' stroke-width='1.5' stroke-dasharray='2 6'/></svg>")
    if clic:
        st = ("<style>.k{stroke-dasharray:30;stroke-dashoffset:30;animation:d .12s .04s ease-out forwards}"
              f".c{{stroke-dasharray:{e};stroke-dashoffset:{e};animation:d .14s ease-out forwards}}@keyframes d{{to{{stroke-dashoffset:0}}}}"
              "@media (prefers-reduced-motion:reduce){.k,.c{animation:none;stroke-dashoffset:0}}</style>") if anim else ''
        cote = (f"<path class='c' d='M24 128H{e - 24}' stroke='{cc}' stroke-width='2.5'/><path d='M20 132l8-8' stroke='{cc}' stroke-width='1.5'/>"
                f"<path class='k' d='M{e - 18} 128l6 6 12-13' stroke='{cc}' stroke-width='2.5'/>")
        ip = f"<path d='{ICO[nom]}'/>"
    else:
        st = (f"<style>.i path{{stroke-dasharray:1;stroke-dashoffset:1;animation:d .28s {d}ms cubic-bezier(.2,0,0,1) forwards}}"
              f".c{{stroke-dasharray:{e};stroke-dashoffset:{e};animation:d .24s {d + 40}ms cubic-bezier(.2,0,0,1) forwards,p .3s {d + 600}ms forwards}}"
              f".t{{animation:f .12s {d + 240}ms both,p .3s {d + 600}ms forwards}}@keyframes f{{from{{opacity:0}}}}@keyframes d{{to{{stroke-dashoffset:0}}}}"
              "@keyframes p{to{stroke-opacity:.35}}"
              "@media (prefers-reduced-motion:reduce){.i path,.c,.t{animation:none;stroke-dashoffset:0;stroke-opacity:.35}}</style>") if anim else ''
        op = '' if anim else " stroke-opacity='.35'"
        cote = (f"<path class='c' d='M24 128H{e}' stroke='{cc}' stroke-width='1.5'{op}/>"
                f"<path class='t' d='M20 132l8-8M{e - 4} 132l8-8' stroke='{cc}' stroke-width='1.5'{op}/>")
        ip = f"<path pathLength='1' d='{ICO[nom]}'/>"
    return (head + st + f"<g class='i' transform='translate(24 20) scale(1.5)' stroke='{ci}' stroke-width='1.5'>{ip}</g>" + cote + "</svg>")


def rail_svg(nom, actif, anim, P=PAL):
    c = P['AccentTexte'] if actif else P['Encre2']
    st = ("<style>.v{stroke-dasharray:28;stroke-dashoffset:28;animation:d .22s cubic-bezier(.2,0,0,1) forwards}"
          "@keyframes d{to{stroke-dashoffset:0}}@media (prefers-reduced-motion:reduce){.v{animation:none;stroke-dashoffset:0}}</style>") if (anim and actif) else ''
    v = (f"<path class='v' d='M10 8v28' stroke='{P['Chaud']}' stroke-width='2'/><path d='M6 12l8-8M6 40l8-8' stroke='{P['Chaud']}' stroke-width='1.5'/>"
         if actif else '')
    return (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 232 44' fill='none' stroke-linecap='round' stroke-linejoin='round'>{st}{v}"
            f"<g transform='translate(22 10)' stroke='{c}' stroke-width='1.5'><path d='{ICO[nom]}'/></g></svg>")
