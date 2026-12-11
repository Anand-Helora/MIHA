# TR5 · Constats du parcours dans l'aperçu Studio (nuit du 11 au 12/12, 23 h 45 à 23 h 55)
Relevés en faisant le parcours qui a produit les captures ; à verser aux tables rondes de N6 avec les avis des personas.

1. Retour au tableau de bord lent : chaque retour relit toutes les listes (OnVisible de Scr_EnvTdb : LIRE sans condition) ;
   voile gris d'environ 20 à 25 s dans l'aperçu, deux fois sur trois retours. Les autres écrans relisent seulement si
   gEnvEtat <> "pret". Piste : relire si gEnvEtat <> "pret" ou si la lecture date de plus de n minutes (gEnv.Le).
2. Texte coupé dans le volet de la coupe (capture 03) : « Information · un point de dépôt de cette BU reçoit du B2 et
   d'autres flux : contenants séparés à vérifier sur place (AGW art. 3 et 4). » est tronqué en bas.
3. Fiche BU (capture 04) : « Classe B2 : oui (Déchets cytotoxiques et » coupé ; « Contrôle non applicable à … (rattachés »
   coupé. Colonne Circuit de la fiche BU pas cliquable (décision TR4 : inchangée), alors qu'elle l'est dans la fiche du flux
   et les points.
4. Retours incohérents : Points, Propositions et Qualité disent « Retour au tableau de bord » ; les autres écrans disent
   « Retour à l'écran précédent » (Back()).
5. Fil d'Ariane figé : la fiche BU affiche « Tableau de bord › Coupe · CHJ › A/N04 » même quand on vient de la qualité ;
   l'étage aussi (« Coupe · CHJ › A/N04 »).
6. Qualité (capture 08) : la colonne « BU (un clic ouvre la fiche) » n'a pas l'aspect d'un lien (blanc gras, pas souligné),
   alors que les BU des autres écrans sont soulignées en couleur d'accent.
7. Types (capture 10) : « Code LER : colonne pas encore créée dans Melina-Type (décision TR-B, à faire par le propriétaire de
   Melina). » : « TR-B » est un repère interne du projet, sans sens pour un utilisateur.
8. Types : colonne « Circuits » à 0 pour 11 types alors que leurs affectations sont rattachées au circuit PMC (la colonne compte
   les circuits du type, pas les circuits utilisés) ; peut tromper.
9. Circuits (capture 11) : les détails du contrôle (3 lignes) sont coupés à droite (« (ID ») ; le texte entier est en info-bulle.
10. Étage (capture 09) : « 34 locaux existants » et la liste dit « Locaux · 1 sur 34 » avec le filtre Points de dépôt ; le local
    « Existe = Non » gardé (N04/057) est compté dans les 34 ? À vérifier (libellé à préciser).
11. Lien de départ du trajet (circuits) : ouvre l'étage sans présélection du local (décision TR4) ; le local de départ
    (CHJ/A/N02/004) n'est pas un point de dépôt et n'apparaît pas avec le filtre par défaut « Points de dépôt ».
12. Bogue d'affichage de la puce de classe (env_fiches.puce_classe, utilisée par la fiche BU, les points, l'étage, la qualité,
    les types et les circuits) : DisplayMode Disabled posé sans DisabledColor ni DisabledFill, donc la puce « B2 » s'affiche
    en gris sans fond orange (captures 04, 06, 08, 10, 11), alors que le code prévoit fond Chaud et texte foncé. Le volet de la
    coupe (sa propre puce) est correct. Correction : DisabledColor = Self.Color, DisabledFill = Self.Fill,
    DisabledBorderColor = Self.BorderColor dans puce_classe (aucun contrôle ajouté).
13. Thème clair vérifié sur l'écran Circuits (aperçu, 23 h 58) : lisible ; même défaut de puce B2.
