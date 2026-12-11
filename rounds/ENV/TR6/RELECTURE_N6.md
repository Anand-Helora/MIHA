# Relecture N6 · corrections TR6-A et TR6-B codées (commits 6b04984 et 02a9ba1) · 12/12/2026
Relecture indépendante, sans rien modifier dans le code. Lu : B_SYNTHESE (B1-B20), A_SYNTHESE (A1-A18), `git diff 659c245 02a9ba1 -- rounds/ENV/CODE/*.py`
(10 fichiers), YAML de rounds/T25/app_genere/screens/Scr_Env*.yaml, colonnes_sources.txt (Melina), capture TR5 03.
Contrôles faits :
- `t25_assemble.py --copie /tmp/rel_ass --sans-essais` : Résultat OK ; les 12 YAML régénérés (11 Scr_Env + Scr_Pole) sont identiques octet pour octet à app_genere.
- Barrière controle_complet : 0 bloquant ; R06 × 10 = `LaunchTarget` seul (énumération valide, inconnue du contrôleur ; env_lblMelina remplace env_btnMelina).
- yaml.safe_load des 12 fichiers ; parenthèses, crochets et accolades équilibrés dans les 17 252 formules des 11 écrans ; aucun `{{` ni `}}` resté dans le YAML.
- Aucun emoji (code et YAML) ; colonnes interdites (ActorDisplayName, ActorIdentifier, DecidedByName, DecidedByEmail, PropComment, InterSiteApprovedBy, Team,
  Constraints, OpsNotes, BeforeSnapshot, AfterSnapshot) : citées seulement dans les docstrings « jamais lues », lues nulle part.
- Comptes de 1er niveau = A_SYNTHESE : TdB 112, fiche BU 97, fiche flux 91, Circuits 90, Points 77, Props 83, Qualité 72 ; Coupe 77, Étage 81, Types 84, Histo 83.

## 1. Erreurs sûres (bloquantes) : aucune trouvée
Points vérifiés un par un (formule, type, champ, portée) :
- colEnvFlux (env_tdb FLUX) : CircId et Autre définis dans les 51 copies de LIRE, toutes identiques (même schéma partout). ThisItem.Autre / ThisItem.CircId ne sont lus
  que dans des galeries dont Items = Filter(colEnvFlux, …) : evb_galAff, evf_galBus, evc_galFlux, eve_galF, evp_galF. evq_galEc lit colEnvQualL, qui recopie
  PointId, CircId, Rang (0, 0, 1 pour « classe » et « etage » : types Nombre cohérents). Pas de conflit de portée : Autre, CircId, Rang existent aussi dans
  colEnvCircAff et colEnvEt, mais jamais dans un Filter imbriqué sans préfixe.
- Règle Autre par ID : 'Type de déchet' est un Lookup dans Melina-Routing et dans Melina-Flow (colonnes_sources l. 470 et 495), donc .Id existe ; ci vide → false.
- Variables : gEnvLocVoulu = Blank() (CHOIX, 3 copies) puis ThisItem.LocId (Switch de 3 Id HEL-ISE), ThisItem.PointId (× 2), gEnvPoint (Id de colEnvPts) :
  tous des nombres → type Nombre, `in colEnvLoc.Id` valide. gEnvLocCle : Blank() + texte. gEnvCirc : nombres seulement. gEnvCircFiltre : texte ou Blank().
  gEnvBu : il ne reste que des LookUp(colEnvCoupe, …) (le Set à Blank() est parti) → même type d'enregistrement.
- env_props LISTE : `SortByColumns(…, "CapturedOn", If(…, SortOrder.Ascending, SortOrder.Descending))` est la forme de l'appli modèle de Studio : valide.
- With imbriqués : accolades doublées dans les seules f-strings (fiche BU « Flux », eve_lblSous, evq_lblEc, evc_lblStCirc, evp_lblLocal), simples dans les chaînes
  ordinaires (env_types l. 95) ; le YAML produit est juste.
- Bandeau « relire » : sur les 11 écrans, {p}_lblBandeau.OnSelect est identique, caractère pour caractère, à {p}_btnReessayer.OnSelect (vérifié dans le YAML) :
  LIRE puis PREP (env_fiches.ecran) ou OUVRIR (env_coupe.scr). Étage : LIRE remet gEnvLocCle à vide → CHOIX relit HEL-ISE ; Qualité : PTNON, LIGNES, COMPTE refaits.
- env_qualite : REG et COMPTE (champ Ou), ligne(), L trié par Rang, `ouvrir` à 3 branches, evq_lblLNote (repli = `ouvrir[1:]`, sans « = »), evq_lblH0 (`="" & If(…) & ""`).
- COUPE (B8), CHOIX de l'étage (B11), ETG et evp_lblLocal (B13), TRAJET.LocId (B11), HorsSans (B10), CircDepart et CircEnl (B17) : texte de la spécification à la lettre.
- Ordre d'affichage : btnAff (600 px), btnL (578 px) et btnBu (176 px) ne couvrent plus les libellés cliquables ; au-dessus du bandeau, il n'y a que des calques
  conditionnels (recherche, rail, voile).

## 2. Erreurs probables : aucune
Hauteurs des textes (A4, A5, A9) calées sur la capture 03 : dans 244 px, « Information · … (AGW art. 3 et 4). » tient sur 3 lignes (≈ 44 px), donc H 60 suffit.
Seul point limite : evt_lblDetUsage (362 px, H 40) remplit à peu près 2 lignes avec CIR-CHJ-PMC-001 ; s'il y a un 2e circuit, il passe à 3 lignes et la 3e est coupée (à voir dans l'aperçu).

## 3. Écarts à la spécification (aucun ne bloque)
E1 · AccessibleLabel sur des Label : B2 (env_tdb.py l. 139), A3 (env_tdb.py l. 150), A2 (env_coupe.py l. 115), B4 (env_tdb.py l. 280-282, posé l. 288) sont
   retirés à l'écriture par miha._nettoie (NON_PRISES 'Label@' : AccessibleLabel, refus de Studio PA2108), donc absents du YAML. Le lecteur d'écran lit le Text
   (« … relire › », « Ouvrir Melina », code d'étage) et l'info-bulle reste. On ne peut pas corriger cela sur un Label. Pour éviter un faux « fait », retirer les arguments
   morts (`AccessibleLabel=…` en env_tdb l. 139 et 150, `AccessibleLabel=bulle` en env_coupe l. 115) et noter dans B_SYNTHESE que B2, A2 et A3 passent par Text et Tooltip.
E2 · B2 : le Select({p}_btnReessayer) demandé a été remplacé tout de suite par le repli (formule recopiée, env_tdb.py l. 124-129, env_fiches.py l. 75, env_coupe.py l. 238).
   C'est conforme au repli prévu, sans erreur, mais LIRE passe de 31 à 51 copies (OnSelect du bandeau : de 4,7 à 14,1 ko selon l'écran). Rien à corriger avant de coller ;
   EnvLire() (reporté) ramènerait le tout à une seule copie.
E3 · A14 dit « autres inchangés », mais les Det de sanscirc, sanspoint, classe et inactif (env_qualite.py l. 52, 53, 58, 59) ont perdu « dans Melina-Flow » ou
   « dans Melina-Type ». evq_lblEcDet nomme encore la liste par Ou ; evq_lblRegD (liste de gauche) ne la nomme plus. Pour appliquer A14 à la lettre :
   'Affectation active sans circuit logistique dans Melina-Flow.' ; 'Affectation active sans point de dépôt dans Melina-Flow.' ;
   'Type actif sans « Classe réglementaire » dans Melina-Type : affiché « n.c. », sans classe par défaut.' ; 'Affectation active sur un type de déchet désactivé dans Melina-Type.'
   Sinon, garder la version actuelle : elle évite « … dans Melina-Flow. À vérifier dans Melina-Flow … » (décision de l'arbitre).
E4 · B13 : TabIndex vaut `If(IsBlank(e.Id), -1, 0)` au lieu de 0 (env_points.py l. 107) : c'est plus juste (lien inactif sans étage), à garder.
E5 · A2 : l'info-bulle dit « aucune affectation » quand le nombre vaut 0 (la spécification ne donnait que le pluriel) : à garder.

## 4. Cohérence et français (hors spécification, à trancher)
C1 · B3 (« une seule règle, par ID ») : evb_lblCtrlCirc.Visible compare encore les noms (env_fiches.py l. 146 : `TypeNom = gEnv.CircType`). Le résultat est le même sur
   les données de test. Correction : `Visible=f'{vis} && (gEnv.NbCirc = 0 || !IsEmpty(Filter({FXB}, CircuitCode = gEnv.CircCode && !Autre && !IsBlank(CircuitType))))'`
   (règle de evf_lblV5, env_fiches.py l. 243).
C2 · B15, accord : quand le type n'a qu'une affectation on lit « 1 affectation · … ; rattachées à … ». env_types.py l. 95 : `" ; rattachées à " & ` →
   `" ; " & If(CountRows(c) > 1, "rattachées", "rattachée") & " à " & `.
C3 · Code Python seulement : env_fiches.py l. 17 `import env_coupe as EC` ne sert plus (ecran() n'appelle plus EC.renomme) ; env_coupe.py l. 91, la docstring de coupe()
   dit encore « chiffre = nombre de flux » (périmé depuis A2) → « code d'étage ; affectations au survol et dans le volet ».
C4 · Dépôt : rounds/T25/rapport_genere.txt est modifié sans être commité (mtime 23:35, « Appli lue : /tmp/env_ass »). La modification date d'avant cette relecture,
   qui ne l'a pas touché : à commiter ou à remettre (`git checkout -- rounds/T25/rapport_genere.txt`).

## 5. Conformité, point par point
B1 à B20 : tous codés comme écrit (B2 : E1 et E2 ; B3 : C1). A1 à A18 : tous codés (A2 et A3 : E1 ; A14 : E3). Textes en français correct et sans emoji,
à C2 près. Avant de coller, il ne reste que les points « à vérifier dans l'aperçu » des deux synthèses.
