# T25 — constats du coordinateur (à intégrer au tour 2)

## [COORD-1] Influences externes : titre et valeurs du panneau de droite coupés — majeur (noté par Anand le 10/12 08 h 32)
Preuve : capture `rounds/A_FAIRE/2026-12-10_influences_panneau_coupe.png` (CHJ/D/N01/037, thème sombre, famille AM) ;
code `rounds/T25/app/screens/Scr_Influences.yaml` :
- inf_lblFeuilleT (l. 450-467) : Size 15, Height 48, Y 152, padding haut et bas par défaut (classique : 5) ; le titre de AM
  (« AM · Courant vagabonds, induits, électrostatiques ») tient sur deux lignes et la seconde passe sous inf_lblFeuilleS (Y 202).
- inf_galVal (l. 514-605) : TemplateSize 34 fixe ; inf_lblVLib (Width 216, Height 34, Size 11, padding par défaut) : les
  libellés de 2 ou 3 lignes débordent en haut et en bas (AM1 sur 3 lignes, AM2 à AM6 sur 2 lignes collées).
Piste d'Anand : titre en hauteur automatique (ou deux lignes prévues) ; lignes de la galerie à hauteur variable ou plus hautes,
texte en retour à la ligne avec padding. Contraintes : ne pas changer le rendu des titres et valeurs qui tiennent sur une
ligne ; place disponible dans le panneau : 144 à 752 (conditions inf_lblCond Y 515+…, exemples inf_lblEx).
Question aux experts PA et AP : galerie à hauteur variable (Variant de Gallery@2.15.0 accepté au collage YAML ?) avec
AutoHeight, ou hauteur fixe plus grande calculée sur le libellé le plus long de la famille ? Générateur source : à repérer
(grep inf_galVal dans tools/).
Générateur source : `rounds/T13/A/a_t13.py` (scr_influences(), appelé par tools/miha_t13.py l. 42), retouché par
`rounds/T14/F/optim.py` ; puis repris tel quel par la chaîne jusqu'à v10.
