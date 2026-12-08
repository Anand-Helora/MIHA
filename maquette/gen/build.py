import sys, json
sys.path.insert(0, '/home/claude/norah/maquette/gen')
from commun import entete, cartouche
from coupe import silhouette
P = '/home/claude/norah/maquette/project/'
def build(name, repl):
    t = open(f'/home/claude/norah/maquette/gen/tpl/{name}.html').read()
    for k, v in repl.items(): t = t.replace(k, v)
    assert '%%' not in t, [l for l in t.split('\n') if '%%' in l][:3]
    open(P + name + '.dc.html', 'w').write(t); print(name, len(t))
if __name__ == '__main__':
    which = sys.argv[1:]
    if 'R_Accueil' in which:
        build('R_Accueil', {'%%ENTETE%%': entete(), '%%SIL%%': silhouette(W=760, H=150)})
    if 'R_Inventaire' in which:
        build('R_Inventaire', {'%%ENTETE%%': entete(repere='CHJ/A/N00'),
            '%%CARTOUCHE%%': cartouche('Jolimont · Bloc A · N00', '201 locaux · lus à 10 h 42',
                [('Jolimont', 'R_Accueil.dc.html'), ('Bloc A', 'R_Inventaire.dc.html'), ('N00', 'R_Inventaire.dc.html')],
                actions='<a class="sub" href="R_Extincteurs.dc.html" style="height: 32px; padding: 0 12px; display: flex; align-items: center; gap: 8px; border-radius: 4px; color: #0F2A2F; font-size: 13px; text-decoration: none"><svg width="10" height="10" aria-hidden="true"><rect width="10" height="10" fill="#B3261E"/></svg>Extincteurs de l\'étage · 4 en défaut</a><a class="sub" href="R_Accueil.dc.html" style="height: 32px; padding: 0 12px; display: flex; align-items: center; border: 1px solid #4A6166; border-radius: 4px; color: #0F2A2F; font-size: 13px; text-decoration: none">Changer de lieu</a>')})
    if 'R_Extincteurs' in which:
        build('R_Extincteurs', {'%%ENTETE%%': entete(repere='CHJ/A/N00'),
            '%%CARTOUCHE%%': cartouche('Extincteurs · Bloc A · N00', '4 extincteurs · 4 en défaut · 2 expirés · lus à 10 h 42',
                [('Jolimont', 'R_Accueil.dc.html'), ('Bloc A', 'R_Inventaire.dc.html'), ('N00', 'R_Inventaire.dc.html'), ('Extincteurs', 'R_Extincteurs.dc.html')],
                actions='<a class="sub" href="R_Inventaire.dc.html" style="height: 32px; padding: 0 12px; display: flex; align-items: center; border: 1px solid #4A6166; border-radius: 4px; color: #0F2A2F; font-size: 13px; text-decoration: none">Locaux de l\'étage</a>')})
    if 'R_Relecture' in which:
        build('R_Relecture', {'%%ENTETE%%': entete(repere='CHJ/A/N00/004'),
            '%%CARTOUCHE%%': cartouche('Local 004 · sas ascenseur', 'Modification en cours · rien n\'est écrit avant la relecture',
                [('Jolimont', 'R_Accueil.dc.html'), ('Bloc A', 'R_Inventaire.dc.html'), ('N00', 'R_Inventaire.dc.html'), ('004', 'R_Inventaire.dc.html')])})
    if 'R_Recherche' in which:
        build('R_Recherche', {'%%ENTETE%%': entete(repere='CHJ/A/N00'),
            '%%CARTOUCHE%%': cartouche('Recherche « CHJ/A/N00 »', 'Lu comme l\'étage N00 du bloc A, Jolimont · 3 familles',
                [('Jolimont', 'R_Accueil.dc.html'), ('Recherche', 'R_Recherche.dc.html')],
                actions='<a class="sub" href="R_Inventaire.dc.html" style="height: 32px; padding: 0 12px; display: flex; align-items: center; border: 1px solid #4A6166; border-radius: 4px; color: #0F2A2F; font-size: 13px; text-decoration: none">Ouvrir l\'étage</a>')})
    if 'R_InventaireSombre' in which:
        SOMBRE = [('#F3F6F6', '#0E1B1D'), ('#FFFFFF', '#15272A'), ('#D6E0E1', '#26393C'), ('#E6EDEE', '#1E3134'), ('#E6F4F3', '#173A3C'),
                  ('#EEF4F4', '#1B2F32'), ('#0F2A2F', '#E4EEEE'), ('#4A6166', '#A3B8BA'), ('#B8610F', '#E39A4B'), ('#B3261E', '#F2867D'),
                  ('#044550', '#5FD0CA'), ('#007A75', '#5FD0CA'), ('#06363F', '#0B2F35')]
        t = open('/home/claude/norah/maquette/gen/tpl/R_Inventaire.html').read()
        for a, b in SOMBRE: t = t.replace(a, b)
        t = t.replace('<title>NoraH · Inventaire', '<title>NoraH · Inventaire (sombre)')
        open('/home/claude/norah/maquette/gen/tpl/R_InventaireSombre.html', 'w').write(t)
        build('R_InventaireSombre', {'%%ENTETE%%': entete(repere='CHJ/A/N00', sombre=True, retour='R_Inventaire.dc.html'),
            '%%CARTOUCHE%%': cartouche('Jolimont · Bloc A · N00', '201 locaux · lus à 10 h 42',
                [('Jolimont', 'R_Accueil.dc.html'), ('Bloc A', 'R_InventaireSombre.dc.html'), ('N00', 'R_InventaireSombre.dc.html')], sombre=True,
                actions='<a class="sub" href="R_Extincteurs.dc.html" style="height: 32px; padding: 0 12px; display: flex; align-items: center; gap: 8px; border-radius: 4px; color: #E4EEEE; font-size: 13px; text-decoration: none"><svg width="10" height="10" aria-hidden="true"><rect width="10" height="10" fill="#F2867D"/></svg>Extincteurs de l\'étage · 4 en défaut</a>')})
    if 'R_Ordre' in which:
        build('R_Ordre', {})
