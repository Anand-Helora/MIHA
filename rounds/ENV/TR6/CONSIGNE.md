# ENV — TR6 « Suites des tests personas » (nuit du 11 au 12/12/2026, plan accepté par Anand, étape N6)

Deux tables rondes en parallèle, chacune en deux tours, sur les remarques des 4 personas (rounds/ENV/TR5/P_*.md) et les constats
du parcours (rounds/ENV/TR5/OBS_testeur.md) :
- TR6-A « Lisibilité et navigation » : textes, jargon, liens, fil d'Ariane, retours, ce qu'on comprend sans formation.
- TR6-B « Données, chargement et cohérence » : exactitude des chiffres et des libellés, temps de chargement (retour au tableau
  de bord), cohérence entre écrans, maintenance (nombre de contrôles, formules).

Règles (inchangées, d'Anand) : français, sans emoji ; rien d'inventé (citer persona, capture, contrôle, ligne de code) ;
aucune écriture dans Melina, HEL-ISE, Helora - Business Units ; rien dans les Excel ; graphisme et rendu inchangés sauf
correction ciblée justifiée ; aucun nom de personne affiché ; écrans ≤ 90 contrôles de premier niveau, sauf Scr_EnvTdb ≤ 114
(aucun contrôle ajouté au tableau de bord) ; pas de publication. Carte blanche d'Anand pour trancher.
Matériel : rounds/ENV/TR5/ (consigne, captures, avis des personas, constats), rounds/ENV/CODE/env_*.py, rounds/ENV/DONNEES.md,
rounds/ENV/TR4/SYNTHESE.md, rounds/ENV/TR3/DECISIONS_TR3.md.

Tour 1 : un fichier par membre `rounds/ENV/TR6/<A|B>_T1_<membre>.md` (≤ 70 lignes) : les remarques retenues, rejetées
(avec la raison), et pour chaque correction retenue : écran, contrôle (nom evX_…), texte ou formule actuelle → nouvelle,
nombre de contrôles ajoutés (0 de préférence).
Tour 2 : `rounds/ENV/TR6/<A|B>_SYNTHESE.md` (≤ 110 lignes) : liste unique et numérotée des corrections à coder cette nuit,
chacune prête à coder (fichier, contrôle, avant → après), classées par priorité ; puis ce qui est reporté, et pourquoi.
