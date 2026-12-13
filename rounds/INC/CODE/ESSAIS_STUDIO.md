# INC-1 — Collage dans Studio et essais en aperçu (13/12/2026, 01 h 05 à 02 h 30)

## Collage (Claude, Chrome d'Anand)
1. Source `Helora - Extincteurs` ajoutée (Données, SharePoint, site masterplan) ; seule cette liste ajoutée (vérifié).
2. App.Formulas remplacé (Formulas, Ctrl+A, Ctrl+V) par `rounds/T25/app_genere/App.Formulas.fr.pfx` (sha256 9c69a02fa8dcdae7, vérifié dans le
   navigateur). Transfert : fichier brut ouvert depuis GitHub dans un onglet, copié par le navigateur (empreinte vérifiée avant chaque copie).
3. Écrans collés : Scr_IncAccueil, Scr_IncCoupe, Scr_IncEtage, Scr_IncTournee (nouveaux) ; Scr_Pole et Scr_Site (supprimés puis collés).
4. Rail : « Rechercher, Remplacer » de Studio, ancrage `!ThisItem.Site; Set(gMsg; ThisItem.Titre`, 56 formules des 28 écrans existants
   (6 occurrences des écrans du module décochées : 62 trouvées, 56 remplacées), branche « Sécurité incendie » vers Scr_IncAccueil.
5. Vérificateur, premier passage : 12 erreurs. 10 sur Scr_IncCoupe (Size « ==If » sur icp_lblNiv et icp_lblBloc, inc_a.py l.594 et 598) ;
   2 sur Scr_IncTournee.OnVisible (IfError : branche réussie Table, branche erreur Boolean, inc_b.py l.869). Corrigé à la source,
   réassemblé (barrière, verif_studio, 7 essais OK), les deux écrans recollés. Second passage : **0 erreur**, 2 avertissements
   (délégation, Scr_IncTournee.OnVisible : HEL-ISE par StartsWith dans ForAll, attendu), Performances 13 (10 avant).
6. **Enregistré à 02 h 18:32.** Pas de publication.

## Essais en aperçu (données réelles)
- Accueil : extincteurs lus à 02 h 11 ; 296 fiches à CHJ ; ? 22 dont 1 d'essai ; X 150 ; V 124 ; tuiles Plans « lot suivant », Hydrants
  « aucune donnée réelle », Détection « section à venir » ; bande Locaux (totaux de la nuit du 13/12 à 00 h, 67 RF, constat des fiches de test).
  Icônes tracées puis un tour. Défaut : « 150 en défaut » coupé dans la tuile.
- Choix du pôle : 8 pôles, sites et blocs lus (97 sites aujourd'hui) ; « 1 site sur 97 » ; « État inconnu » sur 7 pôles. Défaut : les deux
  étiquettes d'une ligne d'état sont placées par une largeur estimée et se décalent ; chevauchement sur le Pôle 1.
- Choix du site : 8 tuiles, silhouettes, locaux comptés ; CHJ ? 22 X 150 V 124 sur 296 ; 7 sites « État inconnu · aucune fiche lue ».
  Défaut : ligne de HDN coupée.
- **Coupe de CHJ : totaux justes (172 à vérifier, 11 blocs sur 23, filtres), mais cases mal placées** (une quinzaine, mauvaises
  colonnes) : capture `STUDIO/coupe_cases_decalees.png`. Renvoyé à la table A.
- Case A/N08 : panneau juste (1 disparu, 1 en défaut dont 1 expiré, 1 Ok ; 3 fiches ; tournées 2, 35, 68).
- Étage A/N08 : 86 locaux existants (HEL-ISE), local 009 couloir, EXTIN03 * disparu, EXTIN02 expiré, EXTIN01 Ok ; ouverture en
  15 s environ (voile gris pendant la lecture).
- Feuille : étage N08 (2 lignes, TOUR-CHJ-A-N08-VERIF-20261213-0221, page 1 sur 1) ; bloc A à vérifier : 35 sur 68, page 1 sur 5, 4 disparus
  dont 1 d'essai, 31 en défaut, en 5 s. « Imprimer » non essayé (la fenêtre d'impression bloquerait le navigateur).
